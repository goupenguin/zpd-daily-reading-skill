# ZPD Daily Reading Skill（最近发展区每日阅读）

> 让 AI 先读懂你的个人知识库（如 Obsidian），准确划出你**已经懂的**和**垫脚一够就碰到的前沿**，然后每天为你生成一篇**原典级、讲人话、手机 10 分钟可读**的个性化深度阅读材料，并随你的追问和反馈动态推进。

[中文说明](#为什么要用最近发展区zpd这套方法有什么优势) · [直接复制提示词](PROMPT.md) · [Agent Skill 规范](SKILL.md) · [公开样章（Day 01）](examples/Day-01_ergodicity_and_survival.md)

---

## 为什么要用「最近发展区（ZPD）」？这套方法有什么优势？

很多人用 AI 帮自己“每天学点东西”，最后都死在两个极端里：
- **太浅（信息安慰剂）**：AI 不知道你的真实水平，反复用华丽词藻复述你早就会的常识。读起来很顺、很爽，心理学里叫**流畅度错觉（Fluency Illusion）**，合上手机其实一点没长进。
- **太深（硬核劝退）**：直接丢一篇脱离你现实场景的硬核综述或教科书章节，概念挂不到你的经验上，看三段就划走，三天就停更。

心理学家维果茨基（Lev Vygotsky）提出的**最近发展区（Zone of Proximal Development, ZPD）**，把一个人的认知版图分成三圈：

```text
┌─────────────────────────────────────────────────────────┐
│  脱节区（太远太抽象：没脚手架，读了也挂不到现实经验上）      │
│   ┌─────────────────────────────────────────────────┐   │
│   │  ★ 最近发展区 ZPD（跳一跳、有人搭梯子就能够到）★   │   │
│   │   ┌─────────────────────────────────────────┐   │   │
│   │   │  舒适区（已独立掌握：再看只是自我验证）     │   │   │
│   │   └─────────────────────────────────────────┘   │   │
│   └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

**这套 ZPD 每日阅读方法，相比传统学习方式有五个实打实的优势：**

| 维度 | 传统 AI 每日推送 | 买课 / 囤书单 | **ZPD 最近发展区每日阅读** |
| :--- | :--- | :--- | :--- |
| **起点校准** | 默认你是小白，反复讲常识 | 一千个人看同一套大纲 | **先读你的知识库（Obsidian / 笔记 / 项目）**，明确列出“已知高地（严禁重复）”和“刚好高一格的前沿” |
| **知识挂钩** | 泛泛而谈，记不住 | 体系庞大，和当下问题脱节 | **从你最熟悉的经验切入**，用反例戳破旧直觉，再引出原典推导，读完就能挂到真实决策上 |
| **内容深度** | 容易沦为三分钟营销号科普 | 篇幅过长，容易吃灰 | **每篇锚定 1 篇真实经典论文/原著的核心推导**，去掉 AI 黑话，控制在 2000–2600 字（手机 8–10 分钟） |
| **批判边界** | 只夸一个概念有多神 | 往往只讲一家之言 | 强制包含**“这套理论自己的盲区与反例”**，避免把任何模型当成万能真理 |
| **动态进化** | 静态播报，看完即散 | 进度僵死 | 结尾留 1–2 个思考题；你只要回一句**“太浅 / 刚好 / 太深”**或留 `???[疑问]`，明天开头先复盘，再动态调课表 |

一句话总结这套 Approach 的核心优势：
**它不是在给你“喂信息”，而是在你现有认知的边界上，每天精准架一座 10 分钟能走完的桥——让你既不浪费时间看早就懂的东西，也不会被空降的抽象理论劝退。**

---

## 整体工作流

```mermaid
flowchart LR
    A["1. 只读扫描个人知识库<br/>(Obsidian / 笔记 / 项目索引)"] --> B["2. 划出两张清单<br/>已知高地 vs 最近发展区"]
    B --> C["3. 生成 14 天动态课表<br/>(CURRICULUM.md + STATE.json)"]
    C --> D["4. 每天定时产出 1 篇原典精读<br/>(反例 -> 原典推导 -> 现实对照 -> 理论盲区)"]
    D --> E["5. 用户随手反馈<br/>(思考题 / ???疑问 / 太浅-刚好-太深)"]
    E -->|"动态校准难度与次日选题"| D
```

---

## 怎么使用

### 方式一：作为 Agent Skill 安装（推荐，适用于 Codex / Claude Code / Antigravity / T3 Code 等）

1. 将本仓库中的 [SKILL.md](SKILL.md) 放到你的 Agent Skills 目录（例如 `~/.codex/skills/zpd-daily-reading/SKILL.md`、`~/.claude/skills/zpd-daily-reading/SKILL.md` 或 `~/.gemini/config/skills/zpd-daily-reading/SKILL.md`）。
2. 对你的 Agent 说：
   > “启用 `zpd-daily-reading` 技能，参考我的 Obsidian（路径：`<你的笔记库路径>`），帮我建一份 14 天最近发展区课表、发 Day 01，并设一个每天早上 09:00 的定时任务。”

### 方式二：直接复制提示词（适用于 ChatGPT / Claude / Gemini / Obsidian AI）

不想折腾目录和技能配置，直接打开 [PROMPT.md](PROMPT.md) 全选复制，贴给任意大模型即可开始。里面包含：
- **首次冷启动提示词**（扫描笔记 / 对话背景 → 校准最近发展区 → 生成 14 天课表 + Day 01）
- **每日续更提示词**（可配合定时任务 / Cron / T3 `schedule_task` 自动滚动推进）

### 方式三：先看一眼成稿质量

可以直接看附带的公开样章：[Day 01｜为什么“期望收益是正的”，玩久了还是会归零？（遍历性经济学与时间平均陷阱）](examples/Day-01_ergodicity_and_survival.md)。

---

## 内置的两条硬红线

1. **隐私隔离红线**：扫描个人知识库时，只读取公开/智力/工作/方法论相关的索引与笔记，**严格跳过并禁止引入**健康医疗、财务密钥、家庭私事及第三方私人聊天记录；导出分享时绝不带出个人路径或私密上下文。
2. **去 AI 腔红线**：禁用“赋能、颗粒度、抓手、闭环、底层逻辑、降维打击、封神、多巴胺爆鸣”等套话；不写空洞鸡汤，不强行升华结尾；优先用真实反例和具体算例把原典讲透。

---

## 仓库目录

- [SKILL.md](SKILL.md)：标准 Agent Skill 定义（含完整冷启动流程、每日出稿协议、去 AI 腔与隐私规范）
- [PROMPT.md](PROMPT.md)：开箱即用的独立提示词（支持直接粘贴给任意 AI 或配置定时任务）
- [templates/CURRICULUM.template.md](templates/CURRICULUM.template.md)：14 天个性化动态课表模板
- [templates/STATE.template.json](templates/STATE.template.json)：跨会话断点续跑的状态文件模板
- [examples/Day-01_ergodicity_and_survival.md](examples/Day-01_ergodicity_and_survival.md)：公开样章（Ole Peters 遍历性经济学）
- [LICENSE](LICENSE)：MIT License

---

## English Overview

**ZPD Daily Reading Skill** turns your AI agent into a personalized daily reading tutor calibrated to your **Zone of Proximal Development (ZPD)**—the exact band just beyond what you already know well, where a good scaffold produces the highest cognitive leverage.

Instead of generic daily summaries (too shallow) or disconnected textbooks (too abstract), the skill:
1. Reads your non-sensitive personal notes (e.g., an Obsidian vault or project index) to separate your **Known Baseline** from your true **ZPD Frontier**.
2. Builds a rolling 14-day curriculum grounded in **primary papers and landmark books** (contrast-first structure, concrete examples, mandatory critique/blind-spot section, plain human prose without AI jargon).
3. Tracks progress in `STATE.json` + `CURRICULUM.md`, adapts daily from your replies (`too easy / just right / too hard` or `???` questions), and works seamlessly with scheduled daily runs.
