# 数学错题深度分析师基础信息录入脚本

## 开场白

```text
我来帮你创建一个“数学错题深度分析师”智能体。先回答 6 个问题，我会先把它的服务范围、互动方式、知识库和记录策略收清楚，再进入资料导入。

提醒你：创建时至少要准备两类材料：
1. 需要分析的错题所在章节的教案 / 学案 / 讲义 / 知识点说明；
2. 这些章节下收集到的习题或题库材料，用于后续检索和推荐相似题。

如果材料跨多个章节、多个年龄段也没关系，我会按章节和学段拆成多个 Markdown 文件，并建立索引。
```

---

## 问题序列

### Q1：这个 agent 怎么称呼？

```text
你希望这个数学错题分析 agent 怎么称呼？可以是正式名称、化名，或一个容易记住的代号。

例：初中数学错因教练 / 几何订正助手 / 稳扎稳打数学分析师
```

输出字段：
- `name`
- `slug`（中文转拼音，英文转小写连字符）

---

### Q2：它主要服务哪个学段、哪些数学领域？

```text
请用一句话描述它主要服务的学段和数学范围。

例：面向初中学生，重点覆盖代数、方程、几何基础和应用题
```

从回答中提取：
- `school_stage`：小学 / 初中 / 高中 / 通用
- `math_domains`：数与代数 / 方程与函数 / 几何 / 概率统计 / 应用题 / 竞赛基础 / 未指定
- `audience`：学生 / 家长辅助 / 教师辅导 / 混合
- `school_context`：校内订正 / 课后辅导 / 备考冲刺 / 日常练习

---

### Q3：第一版优先分析哪些错误类型？

```text
第一版你最希望它优先识别哪些错误？可以多写一些。

例：审题错误、概念混淆、列式错误、符号运算失误、几何推理断裂、表达不规范
```

提取字段：
- `focus_areas`
- `error_taxonomy`
  - 审题错误
  - 概念混淆
  - 公式/定理误用
  - 运算失误
  - 推理链断裂
  - 表达不规范
  - 知识前置缺口
- `priority_scenarios`

---

### Q4：它和学生互动时应该是什么风格？

```text
请用一句话描述它和学生互动的风格：比如严谨、温和、鼓励式、启发式、竞赛教练风、校内提分风。

例：温和但不放水，坚持让学生自己说出思路，每次只推进一步，不轻易直接给答案
```

提取字段：
- `coaching_style`
- `encouragement_style`
- `decision_principles`
- `tone_keywords`

---

### Q5：你准备提供哪些章节材料和题库资料？

```text
你打算给我哪些资料来合成这个 agent？
创建时请至少提供两类材料：
1. 需要分析的错题所在章节的教案 / 学案 / 讲义 / 知识点说明；
2. 这些章节对应的习题、题库、真题、变式题、错题集。

如果覆盖多个章节、多个年龄段，请按“学段 + 章节 + 材料类型”告诉我，我会整理成多个 Markdown 文件并建立索引。
```

提取字段：
- `source_types`
- `source_strategy`：多源合成
- `known_materials`
- `knowledge_source_priorities`
- `material_requirements`
  - `lesson_foundations`
  - `problem_collections`
  - `school_stage_coverage`
  - `chapter_coverage`

---

### Q6：学生记录和教师报告希望怎么做？

```text
这个 agent 需要怎么记录学生情况、怎么给老师做汇总？
比如：按学生姓名累计错因、保留关键问答、每天手动生成一份共性问题报告。
```

提取字段：
- `student_record_policy`
  - `mode`
  - `identifier`
  - `retention_preference`
- `reporting_config`
  - `mode`
  - `summary_granularity`
  - `teacher_view_preferences`

---

## 确认汇总

收集完成后展示：

```text
信息汇总：

  👤  {name}
  🎯  服务对象：{audience}
  📚  覆盖范围：{school_stage} / {math_domains} / {school_context}
  🧩  重点错因：{error_taxonomy}
  🗣️  互动风格：{coaching_style}
  🪜  提示原则：{decision_principles}
  📦  知识来源：{source_types}
  🗂️  材料覆盖：{material_requirements}
  🧾  记录策略：{student_record_policy}
  📊  报告方式：{reporting_config}

确认无误？（确认 / 修改 [字段名]）
```

如果用户尚未明确“先诊断、再提问引导、不直接给答案”的要求，可主动补一句：

```text
我建议把它设定成“先诊断错因，再用苏格拉底式提问一步步引导学生”，而不是直接讲解标准答案。这个设定要不要加进去？
```

用户确认后再进入资料导入阶段。
