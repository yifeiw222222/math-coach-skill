# 数学错题深度分析师.skill 安装说明

---

## 选择你的平台

### A. Claude Code（推荐）

本项目遵循 [AgentSkills](https://agentskills.io) 标准，整个 repo 就是一个 skill 目录。

```bash
# 安装到当前项目
mkdir -p .claude/skills
git clone https://github.com/titanwings/colleague-skill .claude/skills/create-math-mistake-analyst

# 或安装到全局（所有项目可用）
git clone https://github.com/titanwings/colleague-skill ~/.claude/skills/create-math-mistake-analyst
```

然后在 Claude Code 中输入 `/create-math-mistake-analyst` 启动。

生成的数学错题深度分析师 Skill 默认写入 `./math_mistake_analysts/` 目录。

---

### B. OpenClaw / 兼容环境

```bash
git clone https://github.com/titanwings/colleague-skill ~/.openclaw/workspace/skills/create-math-mistake-analyst
```

---

## 依赖安装

```bash
# 基础（Python 3.9+）
pip3 install -r requirements.txt

# 中文名称转 slug（可选但推荐）
pip3 install pypinyin

# 若需要浏览器读取飞书文档
pip3 install playwright
playwright install chromium
```

---

## 可选资料导入方式

### 1. 直接上传或粘贴（推荐）

对于数学错题深度分析师场景，第一优先建议直接上传或粘贴这些资料：
- 教材 / 讲义 / 知识点结构
- 题库 / 真题 / 校本练习
- 学生错题集 / 常见错误记录
- 订正案例 / 教师总结 / 辅导笔记
- 题型归纳 / 高频误区清单

这类资料最容易直接形成高质量的数学错题分析 Skill。

### 2. 飞书文档读取

如果你的题库、讲义或教研资料整理在飞书文档中，可使用：

```bash
python3 tools/feishu_browser.py --url "https://xxx.feishu.cn/wiki/xxx" --show-browser
```

或：

```bash
python3 tools/feishu_mcp_client.py --setup
```

### 3. 其他现有采集工具

仓库中仍保留一些现有采集工具，例如：
- `tools/feishu_auto_collector.py`
- `tools/dingtalk_auto_collector.py`
- `tools/slack_auto_collector.py`
- `tools/email_parser.py`

这些工具并非本项目第一优先路径，但如果你的题库或案例恰好保存在这些平台，也可以复用。

---

## 学生记录与教师汇总说明

首版生成的 Skill 会初始化：
- `students/`：按学生聚合的记录目录
- `reports/daily/`：手动生成的日报目录
- `knowledge/lesson_notes/`：按学段 / 章节拆分的教案、学案、讲义等知识基础目录
- `knowledge/problem_sets/`：按学段 / 章节拆分的习题、题库、真题、变式题目录
- `knowledge/INDEX.md`：总索引
- `knowledge/lesson_notes/INDEX.md`：知识基础材料索引
- `knowledge/problem_sets/INDEX.md`：习题材料索引
- `knowledge/error_patterns/`：常见错因模式目录

当前仓库默认先支持**手动生成日报**，并在生成的 skill 设计中预留后续定时能力接入位。

如果你后续想接入 Claude 的定时/触发能力，建议在生成后的 skill 工作流中补充：
- 每日固定时间读取 `students/` 聚合记录
- 生成日报写入 `reports/daily/YYYY-MM-DD.md`
- 输出高频错因、重点学生、备课建议

---

## 快速验证

```bash
python3 tools/skill_writer.py --action list
python3 tools/version_manager.py --help
```

如果两条命令都能正常运行，说明基础工具链已经就绪。
