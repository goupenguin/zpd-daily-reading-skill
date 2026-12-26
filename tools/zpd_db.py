#!/usr/bin/env python3
"""
ZPD Daily Reading — Silent Backend Brain (SQLite + Spaced Transfer Review + Obsidian Cards)
Zero external dependencies (Python stdlib sqlite3/json/datetime/pathlib).

Design principle:
  Keep daily reading 100% effortless and frictionless for the learner on the front end,
  while silently tracking learned primary-literature models, spaced transfer intervals
  (3d -> 10d -> 30d -> 90d), and Obsidian bi-directional wiki-link cards in the back end.
"""

import argparse
import datetime as dt
import json
import pathlib
import shutil
import sqlite3
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "zpd_brain.db"
STATE_PATH = ROOT / "STATE.json"
CARDS_DIR = ROOT / "obsidian_cards"

INTERVAL_STEPS_DAYS = [3, 10, 30, 90]

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS models (
    model_id TEXT PRIMARY KEY,
    day INTEGER NOT NULL,
    module TEXT NOT NULL,
    name TEXT NOT NULL,
    primary_source TEXT NOT NULL,
    core_mechanism TEXT NOT NULL,
    blind_spot TEXT NOT NULL,
    related_models TEXT NOT NULL DEFAULT '[]',
    learned_date TEXT NOT NULL,
    mastery_level INTEGER NOT NULL DEFAULT 1,
    review_count INTEGER NOT NULL DEFAULT 0,
    next_review_date TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS exercise_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    day INTEGER NOT NULL,
    logged_date TEXT NOT NULL,
    model_ids TEXT NOT NULL,
    user_answer TEXT,
    assessment TEXT,
    difficulty_feedback TEXT,
    blind_spot_tag TEXT
);

CREATE TABLE IF NOT EXISTS reading_meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
"""


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA_SQL)
    return conn


def today_str() -> str:
    return dt.date.today().isoformat()


def add_days(date_s: str, days: int) -> str:
    d = dt.date.fromisoformat(date_s)
    return (d + dt.timedelta(days=days)).isoformat()


def cmd_init(args):
    conn = get_conn()
    conn.execute("INSERT OR REPLACE INTO reading_meta (key, value) VALUES ('schema_version', 'v3')")
    conn.commit()
    conn.close()
    print(f"Initialized SQLite ZPD brain at {DB_PATH}")


def cmd_add_model(args):
    conn = get_conn()
    learned = args.date or today_str()
    next_rev = add_days(learned, INTERVAL_STEPS_DAYS[0])
    related = [x.strip() for x in (args.related or "").split(",") if x.strip()]
    conn.execute(
        """
        INSERT OR REPLACE INTO models
        (model_id, day, module, name, primary_source, core_mechanism, blind_spot, related_models, learned_date, mastery_level, review_count, next_review_date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1, 0, ?)
        """,
        (
            args.id,
            args.day,
            args.module,
            args.name,
            args.source,
            args.mechanism,
            args.blind_spot,
            json.dumps(related, ensure_ascii=False),
            learned,
            next_rev,
        ),
    )
    conn.commit()
    conn.close()
    print(f"Saved model '{args.id}' (next silent transfer review: {next_rev})")


def cmd_review_due(args):
    conn = get_conn()
    as_of = args.date or today_str()
    rows = conn.execute(
        "SELECT * FROM models WHERE next_review_date <= ? ORDER BY next_review_date ASC, mastery_level ASC LIMIT 3",
        (as_of,),
    ).fetchall()
    if not rows:
        print(f"No models due for silent transfer review as of {as_of}.")
    else:
        print(f"Models due for silent transfer review as of {as_of}:")
        for r in rows:
            print(f"  - [{r['model_id']}] Day {r['day']:02d} | {r['name']} | mastery={r['mastery_level']} | due={r['next_review_date']}")
    conn.close()


def cmd_mark_reviewed(args):
    conn = get_conn()
    as_of = args.date or today_str()
    row = conn.execute("SELECT * FROM models WHERE model_id = ?", (args.id,)).fetchone()
    if not row:
        print(f"Model not found: {args.id}", file=sys.stderr)
        sys.exit(1)
    if args.passed:
        new_count = row["review_count"] + 1
        new_mastery = min(4, row["mastery_level"] + 1)
        idx = min(new_count, len(INTERVAL_STEPS_DAYS) - 1)
        next_rev = add_days(as_of, INTERVAL_STEPS_DAYS[idx])
    else:
        new_count = row["review_count"]
        new_mastery = max(1, row["mastery_level"] - 1)
        next_rev = add_days(as_of, 2)
    conn.execute(
        "UPDATE models SET mastery_level = ?, review_count = ?, next_review_date = ? WHERE model_id = ?",
        (new_mastery, new_count, next_rev, args.id),
    )
    conn.commit()
    conn.close()
    print(f"Updated '{args.id}': mastery={new_mastery}, next_review={next_rev}")


def cmd_export_obsidian(args):
    out_dir = pathlib.Path(args.out) if args.out else CARDS_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    conn = get_conn()
    rows = conn.execute("SELECT * FROM models ORDER BY day ASC, model_id ASC").fetchall()
    name_by_id = {r["model_id"]: r["name"] for r in rows}

    index_lines = [
        "---",
        "title: 最近发展区原典模型索引",
        f"updated: {today_str()}",
        "tags: [zpd-reading, mental-models, index]",
        "---",
        "",
        "# 🧭 最近发展区原典模型索引",
        "",
        "自动沉淀每日阅读学过的核心原典模型卡，支持在 Obsidian 图谱中双向关联检索。",
        "",
        "| 进度 | 模块 | 模型卡片 | 下次无感迁移复考 |",
        "| :--- | :--- | :--- | :--- |",
    ]
    marker = "<!-- 这里的手写笔记不会被自动覆盖 -->"

    for r in rows:
        rel_ids = json.loads(r["related_models"])
        links = [f"[[{name_by_id.get(rid, rid)}]]" for rid in rel_ids]
        link_str = " · ".join(links) if links else "（待关联）"
        safe_name = r["name"].replace("/", "／").replace(":", "：")
        card_path = out_dir / f"{safe_name}.md"
        card_content = "\n".join(
            [
                "---",
                f"title: {r['name']}",
                f"model_id: {r['model_id']}",
                f"day: {r['day']}",
                f"module: {r['module']}",
                f"learned_date: {r['learned_date']}",
                f"next_review_date: {r['next_review_date']}",
                "tags: [zpd-reading, mental-model]",
                "---",
                "",
                f"# {r['name']}",
                "",
                f"- 📚 **核心原典**：{r['primary_source']}",
                f"- 📅 **首次学习**：Day {r['day']:02d}（{r['learned_date']}）",
                f"- 🔗 **关联模型**：{link_str}",
                "",
                "## 🔬 核心机制",
                "",
                r["core_mechanism"],
                "",
                "## 🛠️ 理论盲区与边界",
                "",
                r["blind_spot"],
                "",
                "## 💡 个人批注与 `???` 疑问",
                "",
                marker,
                "",
            ]
        )
        if card_path.exists():
            old_txt = card_path.read_text(encoding="utf-8")
            if marker in old_txt:
                tail = old_txt.split(marker, 1)[1]
                card_content = card_content.split(marker, 1)[0] + marker + tail
        card_path.write_text(card_content, encoding="utf-8")
        index_lines.append(
            f"| `Day {r['day']:02d}` | 模块 {r['module']} | [[{safe_name}]] | `{r['next_review_date']}` |"
        )

    (out_dir / "00-原典模型总索引.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    conn.close()
    print(f"Exported {len(rows)} Obsidian wiki-link cards + index to {out_dir}")


def cmd_sync_obsidian(args):
    """Sync all ZPD Daily Reading content into an isolated Obsidian subfolder safely."""
    state = json.loads(STATE_PATH.read_text(encoding="utf-8")) if STATE_PATH.exists() else {}
    target_str = args.target or state.get("obsidian_sync_path")
    if not target_str:
        print("Error: specify --target <path> or set obsidian_sync_path in STATE.json", file=sys.stderr)
        sys.exit(1)
    target = pathlib.Path(target_str)
    target.mkdir(parents=True, exist_ok=True)

    cmd_export_obsidian(argparse.Namespace(out=str(CARDS_DIR)))
    cmd_export_obsidian(argparse.Namespace(out=str(target / "原典模型卡片")))

    for fname in ["MASTER_READING_BOOK.md", "CURRICULUM.md", "README.md"]:
        src = ROOT / fname
        if src.exists():
            shutil.copy2(src, target / fname)

    readings_dst = target / "readings"
    readings_dst.mkdir(parents=True, exist_ok=True)
    synced_readings = []
    if (ROOT / "readings").exists():
        for p in sorted((ROOT / "readings").iterdir()):
            if p.is_file() and p.suffix.lower() in {".md", ".html"}:
                shutil.copy2(p, readings_dst / p.name)
                if p.suffix.lower() == ".md":
                    synced_readings.append(p.stem)

    assets_dst = target / "assets"
    assets_dst.mkdir(parents=True, exist_ok=True)
    png_count = 0
    if (ROOT / "assets").exists():
        for p in sorted((ROOT / "assets").iterdir()):
            if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".webp", ".svg"}:
                shutil.copy2(p, assets_dst / p.name)
                png_count += 1

    portal_lines = [
        "---",
        "title: 最近发展区每日阅读 · 入口",
        f"updated: {today_str()}",
        "tags: [zpd-reading, hub]",
        "---",
        "",
        "# 🎯 最近发展区每日阅读（Obsidian 同步目录）",
        "",
        f"> 🔄 最近同步：`{today_str()}` ｜ 当前进度：`Day {state.get('current_day', 0):02d}` ｜ 下次计划：`Day {state.get('next_day', 1):02d}`",
        "",
        "## 📌 快速入口",
        "",
        "- 📖 [[MASTER_READING_BOOK|单文件总讲义合订本]]",
        "- 🗺️ [[CURRICULUM|14 天个性化最近发展区课表]]",
        "- 🧠 [[原典模型卡片/00-原典模型总索引|原典模型双链总索引（图谱视图）]]",
        "- ⚙️ [[README|每日执行协议]]",
        "",
        "## 📚 已同步的分篇讲义",
        "",
    ]
    for stem in synced_readings:
        portal_lines.append(f"- [[readings/{stem}|{stem}]]")

    (target / "00-开始这里.md").write_text("\n".join(portal_lines) + "\n", encoding="utf-8")
    print(f"Synced ZPD content to Obsidian: {target} | readings={len(synced_readings)}, images={png_count}")


def cmd_status(args):
    conn = get_conn()
    as_of = today_str()
    total = conn.execute("SELECT COUNT(*) FROM models").fetchone()[0]
    due = conn.execute("SELECT COUNT(*) FROM models WHERE next_review_date <= ?", (as_of,)).fetchone()[0]
    state = json.loads(STATE_PATH.read_text(encoding="utf-8")) if STATE_PATH.exists() else {}
    print(
        json.dumps(
            {
                "today": as_of,
                "current_day": state.get("current_day"),
                "next_day": state.get("next_day"),
                "last_sent_date": state.get("last_sent_date"),
                "models_tracked": total,
                "models_due_for_transfer_review": due,
                "branch_stack": state.get("branch_stack", []),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    conn.close()


def main():
    parser = argparse.ArgumentParser(description="ZPD Daily Reading Silent Backend Brain")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    sub.add_parser("status")

    p_add = sub.add_parser("add-model")
    p_add.add_argument("--id", required=True)
    p_add.add_argument("--day", type=int, required=True)
    p_add.add_argument("--module", required=True)
    p_add.add_argument("--name", required=True)
    p_add.add_argument("--source", required=True)
    p_add.add_argument("--mechanism", required=True)
    p_add.add_argument("--blind-spot", required=True)
    p_add.add_argument("--related", default="")
    p_add.add_argument("--date", default=None)

    p_due = sub.add_parser("review-due")
    p_due.add_argument("--date", default=None)

    p_rev = sub.add_parser("mark-reviewed")
    p_rev.add_argument("--id", required=True)
    p_rev.add_argument("--passed", action="store_true")
    p_rev.add_argument("--date", default=None)

    p_exp = sub.add_parser("export-obsidian")
    p_exp.add_argument("--out", default=None)

    p_sync = sub.add_parser("sync-obsidian")
    p_sync.add_argument("--target", default=None)

    args = parser.parse_args()
    {
        "init": cmd_init,
        "status": cmd_status,
        "add-model": cmd_add_model,
        "review-due": cmd_review_due,
        "mark-reviewed": cmd_mark_reviewed,
        "export-obsidian": cmd_export_obsidian,
        "sync-obsidian": cmd_sync_obsidian,
    }[args.cmd](args)


if __name__ == "__main__":
    main()
