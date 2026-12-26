# 🎯 ZPD Daily Reading Skill（最近发展区每日阅读 · v2 深度研讨融合版）

> 让 AI 先读懂你的个人知识库（如 Obsidian），准确划出你**已经懂的**和**垫脚一够就碰到的前沿**；再结合大学原典研讨课的教研方法，每天为你生成一篇**原典级、讲人话、带交互图示、自动合订总讲义、手机 10 分钟可读**的个性化深度阅读材料，并随你的追问和反馈动态推进。

[🧠 为什么用最近发展区（ZPD）](#-一为什么要用最近发展区zpd这套方法有什么优势) · [🔗 v2 融合了哪些大学研讨课机制](#-二v2-升级从大学原典研讨课内化的-6-项核心机制) · [📋 直接复制提示词](PROMPT.md) · [🧩 Agent Skill 规范](SKILL.md) · [🎨 交互图示母版](templates/INTERACTIVE_VISUAL_PATTERNS.html) · [📖 公开样章（Day 01）](examples/Day-01_ergodicity_and_survival.md) · [🙏 致谢](CREDITS.md)

---

## 🧠 一、为什么要用「最近发展区（ZPD）」？这套方法有什么优势？

很多人用 AI 帮自己“每天学点东西”，最后都死在两个极端里：
1. 😴 **太浅（信息安慰剂）**：AI 不知道你的真实水平，反复用华丽词藻复述你早就会的常识。读起来很顺、很爽，心理学里叫**流畅度错觉（Fluency Illusion）**，合上手机其实一点没长进。
2. 🧱 **太深（硬核劝退）**：直接丢一篇脱离你现实场景的学术综述或教科书章节，概念挂不到你的经验上，看三段就划走，三天就停更。

心理学家维果茨基（Lev Vygotsky, 1978）提出的**最近发展区（Zone of Proximal Development, ZPD）**，把人的认知版图分成三圈：
- 🟢 **舒适区（已独立掌握）**：再读只是自我验证，浪费时间；
- 🟡 **最近发展区 ZPD（跳一跳、有人搭梯子就能够到）**：刚好贴在你现有经验边界外面一格——问题是你天天会碰到的，机制是你还没吃透的；
- 🔴 **脱节区（太远太抽象）**：没有脚手架，读了也挂不到现实决策上。

| 维度 | 传统 AI 每日推送 | 买课 / 囤书单 | 🏆 **ZPD 最近发展区每日阅读（v2）** |
| :--- | :--- | :--- | :--- |
| 🎯 **起点校准** | 默认你是小白，反复讲常识 | 一千个人看同一套大纲 | **先读你的知识库（Obsidian / 笔记 / 项目）**，划出“已知高地（禁讲清单）”与“刚好高一格的前沿” |
| 🔬 **推导方式** | 泛泛而谈，背概念名词 | 体系庞大，和当下问题脱节 | **对比先行 → 先讲机制后起名字 → 一手原典推导 → 诚实点明类比失效边界** |
| 🎨 **视觉呈现** | 纯文字墙或错位 ASCII 框图 | 碎片化 PPT 截断因果链 | **有形状的知识配原生交互 HTML 图示**（滑块沙盘 / 1:1 切换器 + 零重叠自检），手机端清晰可读 |
| 📖 **长期沉淀** | 聊完即散，回头翻不到 | 进度僵死，容易吃灰 | **每轮自动合订进单文件总讲义**（`MASTER_READING_BOOK.md`），跨会话零上下文断点续跑 |
| 🔄 **动态进化** | 单向静态播报 | 无法因人调序 | 回一句**“太浅 / 刚好 / 太深”**、留 `???[疑问]` 或随时喊停加开**原典支线专章（`Day-XXb`）** |

一句话总结这套 Approach 赢在哪：
**它不是在给你“喂信息”，而是在你现有认知的边界上，每天精准架一座 10 分钟能走完的桥——既不浪费时间看早就懂的东西，也不会被空降的抽象理论劝退。**

---

## 🔗 二、v2 升级：从大学原典研讨课内化的 6 项核心机制

v2 版本系统吸收并内化了姊妹项目 [`goupenguin/deep-seminar-skill`](https://github.com/goupenguin/deep-seminar-skill) 的大学研讨课教研机制，同时严格守住「每日阅读 8–10 分钟轻量坚持」的节奏：

1. 📖 **自动生长的单文件合订总讲义（`MASTER_READING_BOOK.md`）**：每次产出新一天阅读、复盘思考题或加开原典支线后，自动把进度总表、已精读原典档案卡与完整正文合订到同一份总讲义中，脱离聊天记录也能一口气通读。
2. 🎨 **图文原位穿插（空间邻近原则）+ 视觉零重叠自检**：遵循多媒体认知科学的空间邻近原则，**绝不把所有图示或交互块堆在文章最前面造成注意力分裂**！默认把 **1–2 张带图例（Legend）、分区色带与拐点标注的高清 SVG→PNG 图表**原位嵌在对应推导段落正下方（同时沉淀进单文件总讲义与 GitHub），交付前先预览检查 **0 文字压线、0 贴边**；需要拖动参数沙盘时，则采用整篇 Distill 交互长页或单独实验卡片；严禁用丑陋 ASCII 字符框图凑数。
3. 🔬 **费曼“先机制、后命名” + 诚实类比失效边界**：先用具体生活画面或小数字把运作过程推出来，再引出学术术语；每打一个生活比方，必须顺手补一句“这个比方到哪一步就不准了”，防止把类比当定律。
4. 🌿 **随时插问开原典支线栈（Live Deep-Dive Branching）**：如果某天你对正文提到的某本书/论文特别上头（如“明天先别赶进度，把这本书展开拆透”），压入 `STATE.json` 的 `branch_stack`，次日加开 `Day-XXb_<book>.md` 原典专章，读透自动弹栈回到主课表。
5. ⚖️ **充足 Token 下的四步微教研备课 & 独立客观复盘**：考据核实原典（不编造论文与数字） → 主笔去 AI 腔成稿 → 视觉零重叠自检 → 复盘用户思考题时不搞廉价吹捧，对神来之笔实名记档，对误判精准指出断在哪一环。
6. ✨ **原生真符号 + 克制 Emoji 视觉排版**：正文一律直写标准 Unicode 符号（`→`、`←`、`↔`、`⇒`、`≥`、`≤`、`≠`、`×`、`÷`、`∩`、`Δ`，严禁用 `->`、`───►` 拼凑假箭头或为单个符号套行内 `$\rightarrow$`）；配合克制贴切的 Emoji 与 `1. 2. 3. 4.` 分点建立手机端阅读呼吸感。

---

## 🔄 三、整体工作流

```mermaid
flowchart LR
    A["1. 只读扫描个人知识库<br/>(Obsidian / 笔记 / 项目索引)"] --> B["2. 划出两张清单<br/>已知高地 vs 最近发展区"]
    B --> C["3. 初始化课程骨架<br/>(CURRICULUM + STATE + MASTER_READING_BOOK)"]
    C --> D["4. 每日定时产出 1 篇原典精读<br/>(反例 → 推导 → 交互图示 → 盲区批判 → 自动合订)"]
    D --> E["5. 用户随手反馈<br/>(思考题 / ???疑问 / 太浅-刚好-太深 / 支线点书)"]
    E -->|"先客观复盘，再动态调难度或开 Day-XXb 支线"| D
```

---

## 🛠️ 四、怎么使用

### 方式一：作为 Agent Skill 安装（推荐，适用于 T3 Code / Codex / Claude Code / Antigravity / Cursor）

1. 将本仓库中的 [SKILL.md](SKILL.md) 放到你的 Agent Skills 目录（例如 `~/.codex/skills/zpd-daily-reading/SKILL.md`、`~/.claude/skills/zpd-daily-reading/SKILL.md` 或 `~/.gemini/config/skills/zpd-daily-reading/SKILL.md`）。
2. 对你的 Agent 说：
   > “启用 `zpd-daily-reading` 技能，参考我的 Obsidian（路径：`<你的笔记库路径>`），帮我建一份 14 天最近发展区课表、生成单文件总讲义并发 Day 01，再设一个每天早上 09:00 的定时任务。”

### 方式二：直接复制提示词（适用于 ChatGPT / Claude / Gemini / Obsidian AI）

打开 [PROMPT.md](PROMPT.md) 直接复制：
- **提示词 1**：首次冷启动（扫描笔记 → 校准最近发展区 → 生成 14 天课表 + 总讲义 + Day 01）
- **提示词 2**：每日定时续更（可接入 Cron / T3 `schedule_task` 自动复盘、出稿与合订总讲义）
- **提示词 3**：随时喊停开原典支线专章（`Day-XXb`）

### 方式三：先看一眼成稿与交互图示样板

- 📖 公开样章：[Day 01｜为什么“期望收益是正的”，玩久了还是会归零？](examples/Day-01_ergodicity_and_survival.md)
- 🎨 交互图示母版：[INTERACTIVE_VISUAL_PATTERNS.html](templates/INTERACTIVE_VISUAL_PATTERNS.html)（含遍历性凯利仓位滑块沙盘 + 多任务激励注意力切换器）

---

## 🛡️ 五、内置的三条硬红线

1. 🔒 **隐私隔离红线**：扫描个人知识库时，只读取公开/智力/工作/方法论相关的索引与笔记，**严格跳过并禁止引入**密码密钥、健康医疗、家庭私事及第三方私人聊天记录；导出公开分享时绝不带出个人路径或私密上下文。
2. 🗣️ **去 AI 腔红线**：禁用“赋能、颗粒度、抓手、闭环、底层逻辑、降维打击、终极密码、封神、多巴胺爆鸣”等套话；不写空洞鸡汤，不强行升华结尾。
3. ➡️ **真符号与视觉干净红线**：直写 `→`、`≠`、`×`、`Δ` 等标准 Unicode 符号，不用假箭头，不用丑陋 ASCII 框图；渲染交互 HTML 前必须先预览检查零文字重叠。

---

## 📂 仓库目录

- [SKILL.md](SKILL.md)：标准 Agent Skill 定义（v2 融合版完整规范）
- [PROMPT.md](PROMPT.md)：三段开箱即用的独立提示词（冷启动 / 每日定时续更 / 原典支线加餐）
- [CREDITS.md](CREDITS.md)：开源项目致谢与教育心理学文献清单
- [templates/CURRICULUM.template.md](templates/CURRICULUM.template.md)：14 天个性化动态课表模板
- [templates/MASTER_READING_BOOK.template.md](templates/MASTER_READING_BOOK.template.md)：自动生长的单文件总讲义合订本模板
- [templates/STATE.template.json](templates/STATE.template.json)：零上下文断点续跑与支线栈状态模板
- [templates/INTERACTIVE_VISUAL_PATTERNS.html](templates/INTERACTIVE_VISUAL_PATTERNS.html)：主题自适应交互图示母版（滑块沙盘 + 1:1 切换器）
- [examples/Day-01_ergodicity_and_survival.md](examples/Day-01_ergodicity_and_survival.md)：公开样章（Ole Peters 遍历性经济学）
- [tools/zpd_db.py](tools/zpd_db.py)：零依赖 SQLite 后台无感能力图谱 + 间隔复考（3d → 10d → 30d）+ Obsidian 双向链接原典卡导出脚本
- [LICENSE](LICENSE)：MIT License

---

## 🌍 English Overview

**ZPD Daily Reading Skill (v2)** turns your AI agent into a personalized daily reading tutor calibrated to your **Zone of Proximal Development (ZPD)**—upgraded with university-seminar pedagogy from [`deep-seminar-skill`](https://github.com/goupenguin/deep-seminar-skill).

1. Scans non-sensitive notes (e.g., an Obsidian vault) to separate your **Known Baseline (Skip List)** from your true **ZPD Frontier**.
2. Generates a rolling 14-day primary-literature curriculum with **mechanism-before-name** explanations, honest analogy limits, mandatory theory blind spots, inline **interactive HTML visuals** (with zero-overlap self-QA), and clean Unicode + Emoji mobile typography.
3. Auto-merges every reading, Q&A debrief, and optional **live deep-dive book branch (`Day-XXb`)** into a single growing `MASTER_READING_BOOK.md` backed by `STATE.json`.
