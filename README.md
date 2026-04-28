<div align="center">

# math-mistake-analyst.skill

> 为学生生成一个会深度分析数学错题的智能体。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

<br>

把教材、题库、错题集、教师讲义与学生常见错误记录，
合成为一个能真正做 **数学错题诊断、苏格拉底式引导、针对练习推荐与教师汇总** 的 Skill。

它不是题解机器人，
而是一个会先诊断、再追问、再提示、再练习、再沉淀记录的学习分析师。

[Install](#install) · [Usage](#usage) · [Project Structure](#project-structure) · [Detailed Install](INSTALL.md)

</div>

---

## What It Does

`math-mistake-analyst.skill` 是一个运行在 Claude Code / AgentSkills 体系下的 meta-skill。

你提供资料：
- **必需**：错题所在章节的教案 / 学案 / 讲义 / 知识点结构
- **必需**：这些章节对应的题库 / 真题 / 校本练习 / 变式题 / 错题集
- 学生错题集 / 常见错误记录
- 教师订正案例 / 题型归纳 / 辅导总结
- 你自己整理的“高频易错点”清单

如果资料跨多个章节、多个年龄段，skill 会按学段与章节拆成多个 Markdown 文件，并维护可查询的索引。

它会生成一个由两部分组成的数学错题深度分析师智能体：
- **Part A — Method**：错因诊断流程、苏格拉底式追问、提示阶梯、相似题推荐、学生记录与教师汇总
- **Part B — Persona**：互动姿态、表达风格、鼓励边界、何时不给答案、何时升级提示

默认行为不是“学生一发题就给完整题解”，而是：

`接住错题 → 定位错因 → 多轮追问 → 逐层提示 → 推荐练习 → 记录与汇总`

---

## Install

### Claude Code

```bash
mkdir -p .claude/skills
git clone https://github.com/titanwings/colleague-skill .claude/skills/create-math-mistake-analyst
```

或全局安装：

```bash
git clone https://github.com/titanwings/colleague-skill ~/.claude/skills/create-math-mistake-analyst
```

### Dependencies

```bash
pip3 install -r requirements.txt
```

> 飞书读取、浏览器导入和后续定时能力的安装说明见 [INSTALL.md](INSTALL.md)。

---

## Usage

在 Claude Code 中输入：

```text
/create-math-mistake-analyst
```

然后按引导输入：
- 这个 agent 怎么称呼
- 服务学段与数学范围
- 第一版重点错因
- 与学生互动的风格
- 知识库来源类型
- 学生记录与教师报告偏好

创建完成后，调用方式：

| Command | Description |
|---------|-------------|
| `/list-math-mistake-analysts` | 列出所有数学错题深度分析师 Skill |
| `/{slug}` | 调用完整 Skill（Method + Persona） |
| `/{slug}-method` | 只调用错题诊断方法 |
| `/{slug}-persona` | 只调用互动人格 |
| `/update-math-mistake-analyst {slug}` | 追加资料并更新 |
| `/math-mistake-analyst-rollback {slug} {version}` | 回滚到历史版本 |

---

## Demo

> 输入：`面向初中学生，重点识别审题错误、方程列式错误和几何推理断裂。语气温和但不直接给答案，要根据错因推荐 2~4 道练习题，并按学生姓名累计记录。`

**Scenario 1: 审题错误**

```text
学生            ❯ 这题我列了方程，但是答案不对。

错题分析师       ❯ 先别急着改式子。你先告诉我：题目最后问的是什么量？
                  你现在列的这个式子，对应的是“已知量之间的关系”，还是“题目真正要你求的那个量”？
```

**Scenario 2: 连续卡住后的提示升级**

```text
学生            ❯ 我还是不知道第二步该怎么走。

错题分析师       ❯ 好，那我先不给你完整做法，只缩小一步。
                  你先只看这两个已知条件：哪个是在告诉你“边之间的关系”，哪个是在告诉你“角之间的关系”？
                  先分清这件事，我们再决定下一步用哪个定理。
```

**Scenario 3: 教师查看日报**

```text
老师            ❯ 帮我看今天学生都卡在哪些地方。

错题分析师       ❯ 今天共有 12 名学生提交了订正。
                  高频问题集中在三个点：
                  1. 一元一次方程应用题里把“设未知数”和“列关系式”混在一起
                  2. 几何证明题中会背定理，但不会判断何时该用
                  3. 计算题里负号处理不稳定
                  建议你下节课先用 1 道应用题和 1 道几何变式题做针对讲解。
```

---

## Features

### Generated Skill Structure

每个数学错题深度分析师 Skill 由两部分组成：

| Part | Content |
|------|---------|
| **Part A — Method** | 错题 intake、错因诊断、追问路径、提示阶梯、练习推荐、学生记录、教师汇总 |
| **Part B — Persona** | 核心行为原则、身份、表达方式、判断方式、边界与红线 |

执行顺序：

`先由 Persona 判断题目和思路是否说清楚 → 再由 Method 追问与定位错因 → 输出保持分析师语气 → 收束为练习与记录`

### Core Design Principles

- **先诊断后提示**：默认先追问 2~5 轮，避免把概念问题误判成粗心
- **苏格拉底式互动**：每次只推进一个思维节点，不直接报完整答案
- **针对练习推荐**：按知识点、错因标签、难度层级组织相似题
- **按学生累计记录**：为教师提供日报和长期学习状态视图
- **持续进化**：追加题库、对话纠偏、自动版本管理

### Focus Areas

- **错因诊断**：审题、概念、公式/定理、运算、推理、表达、前置缺口
- **引导订正**：追问、提示、局部示范、理解确认、迁移练习
- **学生跟踪**：按姓名累计错题历史、高频问题、掌握状态
- **教师洞察**：高频错因、共性题型、重点学生、备课建议

---

## Project Structure

```text
create-math-mistake-analyst/
├── SKILL.md
├── prompts/
│   ├── intake.md
│   ├── work_analyzer.md
│   ├── persona_analyzer.md
│   ├── work_builder.md
│   ├── persona_builder.md
│   ├── merger.md
│   └── correction_handler.md
├── tools/
│   ├── skill_writer.py
│   ├── version_manager.py
│   ├── feishu_browser.py
│   ├── feishu_mcp_client.py
│   ├── dingtalk_auto_collector.py
│   ├── slack_auto_collector.py
│   ├── feishu_auto_collector.py
│   ├── feishu_parser.py
│   └── email_parser.py
├── math_mistake_analysts/
│   └── {slug}/
│       ├── knowledge/
│       │   ├── INDEX.md
│       │   ├── lesson_notes/
│       │   │   ├── INDEX.md
│       │   │   ├── primary/
│       │   │   ├── middle/
│       │   │   └── high/
│       │   ├── problem_sets/
│       │   │   ├── INDEX.md
│       │   │   ├── primary/
│       │   │   ├── middle/
│       │   │   └── high/
│       │   └── error_patterns/
├── docs/PRD.md
├── INSTALL.md
└── LICENSE
```

---

## Notes

- **资料质量决定 Skill 质量**：高质量题库、订正案例、错因总结，比空泛口号更有用
- 优先收集：学生错题记录 > 题型归纳 > 老师订正案例 > 零散印象
- 首版建议先把错因 taxonomy 和题目标签结构设计清楚
- 如果你发现问题，欢迎提 Issue

---

<div align="center">

MIT License © [titanwings](https://github.com/titanwings)

</div>
