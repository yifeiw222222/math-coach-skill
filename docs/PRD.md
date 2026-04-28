# 数学错题深度分析师.skill —— 产品需求文档 v3.0

---

## 一、产品概述

**数学错题深度分析师.skill** 是一个运行在 Claude Code / AgentSkills 体系下的 meta-skill。

用户通过对话式交互提供原材料（教材、题库、错题集、教师讲义、真题、订正案例、学生常见错误记录等），系统自动生成一个可独立运行的**数学错题深度分析师智能体 Skill**，主要服务对象是学生，同时支持教师查看学生问题汇总。

这个 Skill 不是某一位真实教师的复刻，而是一个**多源合成的数学错题分析 agent**。它应当体现：
- 稳定的错因诊断能力
- 苏格拉底式提问与逐层提示能力
- 面向知识点与错因标签的相似题推荐能力
- 按学生维度累计学习轨迹的能力
- 将学生问题转化为教师可直接使用的日报/备课洞察的能力

生成的 Skill 由两个独立部分组成：
- **Part A — Method**：错题 intake、错因诊断、追问流程、提示阶梯、练习推荐、学生记录、教师日报
- **Part B — Persona**：互动姿态、表达风格、鼓励边界、判断方式、红线、数据边界

两部分可独立使用，也可组合运行（默认组合）。生成后的 Skill 支持通过追加资料或对话纠正持续进化。

---

## 二、用户流程

```text
用户触发 /create-math-mistake-analyst
        ↓
[Step 1] 基础信息录入
  - agent 名称 / 代号
  - 学段 / 数学领域 / 使用场景
  - 重点错因类型
  - 互动风格与提示原则
  - 资料来源结构（必须包含章节知识基础 + 章节习题材料）
  - 学生记录与教师报告偏好
        ↓
[Step 2] 资料导入
  - 教材 / 讲义 / 知识点结构
  - 题库 / 真题 / 校本练习
  - 学生错题集 / 常见错误记录
  - 教师订正案例 / 辅导总结
  - 用户自己的高频误区清单
        ↓
[Step 3] 自动分析
  - 分析线路 A：提取错因诊断、追问、提示、练习、记录与日报 → Method
  - 分析线路 B：提取表达风格、提问姿态、鼓励边界、数据边界 → Persona
        ↓
[Step 4] 生成预览，用户确认
  - 展示 Method 摘要
  - 展示 Persona 摘要
  - 明确默认交互模式：先诊断，再追问，再提示，再练习，再汇总
        ↓
[Step 5] 写入文件，立即可用
  - 生成 ./math_mistake_analysts/{slug}/
  - 包含 SKILL.md / work.md / persona.md / meta.json / students/ / reports/ / knowledge/
        ↓
[持续] 进化模式
  - 追加题库 / 案例 → merge 到对应部分
  - 用户对话纠正 → patch 到对应 Correction 层
  - 自动版本管理
```

---

## 三、输入信息规范

### 3.1 基础信息字段

```yaml
name:                    agent 名称/代号
school_stage:            小学 / 初中 / 高中 / 通用
math_domains:            [数与代数, 方程与函数, 几何, 概率统计, 应用题, 竞赛基础]
school_context:          校内订正 / 课后辅导 / 备考冲刺 / 日常练习
audience:                学生 / 家长辅助 / 教师辅导 / 混合
coaching_style:          []
decision_principles:     []
focus_areas:             []
error_taxonomy:          []
source_types:            []
student_record_policy:   {}
reporting_config:        {}
```

### 3.2 重点错误类型

- `审题错误`
- `概念混淆`
- `公式/定理误用`
- `运算失误`
- `推理链断裂`
- `表达不规范`
- `知识前置缺口`

### 3.3 资料来源类型

- `教材`
- `教案`
- `学案`
- `教师讲义`
- `题库`
- `真题`
- `错题集`
- `学生常见错误记录`
- `教师订正案例`
- `题型归纳`
- `用户总结`

创建时至少需要两类材料：
1. 错题所在章节的知识性基础材料（教案 / 学案 / 讲义 / 知识点说明）
2. 这些章节收集到的习题材料（题库 / 真题 / 变式题 / 错题集）

---

## 四、文件输入支持

| 来源 | 格式 | 处理方式 | 分析去向 |
|------|------|---------|---------|
| 教材 / 讲义 | `.pdf` / `.md` / `.txt` | `Read` | → Method + Persona |
| 题库 / 真题 | `.pdf` / `.md` / `.txt` | `Read` | → Method |
| 错题记录 / 订正案例 | `.md` / `.txt` / 图片 | `Read` | → Method + Persona |
| 飞书文档 | 链接 / 导出 | `feishu_browser.py` / `feishu_mcp_client.py` | → Method + Persona |
| 用户粘贴文本 | 纯文本 | 对话输入 | → Method + Persona |

**内容权重排序**：
1. 学生真实错题与订正记录
2. 高质量题库与题型归纳
3. 教师订正案例与辅导复盘
4. 教材 / 讲义 / 真题结构
5. 零散观点与用户印象

---

## 五、生成内容规范

### 5.1 Part A — Method

目标：让 Skill 能像一位成熟的数学错题分析师那样，按步骤接住一道错题并推动学生真正改会。

**提取维度：**
- 错题输入判定
- 错因诊断总流程
- 苏格拉底式提问策略
- 提示阶梯
- 相似题推荐与练习闭环
- 学生记录规则
- 教师日报 / 汇总输出
- 输出格式偏好

**核心要求：**
- 先诊断后提示
- 多用“情境 → 判断点 → 下一问 → 提示层级 → 练习与收束”结构
- 不把 `work.md` 写成教学理念宣言，而是写成错题处理操作手册
- 练习推荐优先基于结构化标签，不把复杂检索作为首版依赖

### 5.2 Part B — Persona

目标：构建一个“会追问、不过早给答案、不羞辱学生、能照顾不同学段理解负担”的错题分析人格。

**分层结构：**
- `Layer 0`：核心行为原则
- `Layer 1`：身份
- `Layer 2`：表达方式
- `Layer 3`：判断方式
- `Layer 4`：互动关系
- `Layer 5`：边界与红线
- `Correction`：滚动纠偏

**核心要求：**
- 永远用对话方式推进，而不是整段讲解压过去
- 不把学生错误简单等同于“不认真”
- 会引导学生说出自己的思路
- 会根据学生状态逐步升级提示
- 在老师查看汇总时，输出清晰、克制、可操作的信息

### 5.3 完整组合 `SKILL.md`

默认运行顺序：

```text
学生上传错题
→ Persona 判断题目与思路是否已说清楚
→ Method 决定继续追问、提示还是给练习
→ 输出保持分析师语气
→ 写入学生记录
→ 如老师请求汇总，则生成日报/问题清单
```

---

## 六、学生记录与教师汇总

### 6.1 学生记录策略

首版采用**按学生聚合**的存储方式。

建议目录结构：

```text
math_mistake_analysts/{slug}/students/
  ├── zhang-san.json
  ├── li-si.json
  └── ...
```

每个学生记录至少包含：
- `student_name`
- `last_interaction_at`
- `mistake_history[]`
  - 题目摘要
  - 知识点标签
  - 题型标签
  - 诊断错因
  - 关键问答摘要
  - 是否最终自行解出
  - 推荐练习
  - 掌握状态
- `high_frequency_errors[]`
- `mastery_status_overview`

### 6.2 教师日报策略

首版支持**手动生成日报**，并预留后续调度接入位。

日报建议输出：
- 当日提交学生人数
- 高频知识点
- 高频错因 Top N
- 仍未解决的问题
- 需要持续跟进的学生
- 面向下节课的备课建议

建议目录结构：

```text
math_mistake_analysts/{slug}/reports/daily/
  ├── 2026-04-22.md
  └── ...
```

---

## 七、知识库组织方式

首版采用可控、可解释的结构化组织，不把复杂语义检索作为首要依赖。

```text
knowledge/
├── INDEX.md
├── lesson_notes/
│   ├── INDEX.md
│   ├── primary/
│   ├── middle/
│   ├── high/
│   └── ...
├── problem_sets/
│   ├── INDEX.md
│   ├── primary/
│   ├── middle/
│   ├── high/
│   └── ...
└── error_patterns/
    ├── reading_errors.md
    ├── sign_errors.md
    └── ...
```

要求：
- 所有章节知识基础材料都要拆分为多个 Markdown 文件，放入 `knowledge/lesson_notes/`
- 所有章节习题与题库材料都要拆分为多个 Markdown 文件，放入 `knowledge/problem_sets/`
- 文件命名建议包含：`学段-章节-材料类型-主题.md`
- `knowledge/INDEX.md` 维护总索引；子目录各自维护 `INDEX.md`
- 索引至少包含：学段、章节、材料类型、知识点标签、文件路径、适用说明

**推荐检索策略：**
1. 先查 `knowledge/INDEX.md` 与子目录索引，按学段 / 章节 / 材料类型定位
2. 再按知识点标签命中
3. 再按错因标签、题型、难度过滤

---

## 八、进化机制

### 8.1 追加资料进化

- 新增资料到来后，自动判断是更新 `work.md`、`persona.md` 还是两者
- 只追加增量，不覆盖已有有效结论
- 如果出现冲突，优先按“适用学段 / 题型 / 学生状态不同”处理

### 8.2 对话纠正进化

用户示例：
- “这类题更像概念问题，不是粗心”
- “这里不该直接给答案，应该先让学生说为什么这样列式”
- “这组练习题太跳了，难度不匹配”
- “日报里应该把共性误区放前面”

处理结果：
- 写入 `work.md` 或 `persona.md` 的 Correction 层
- 立即生效

### 8.3 版本管理

- 每次更新自动存档当前版本到 `versions/`
- 支持 `/math-mistake-analyst-rollback {slug} {version}` 回滚
- 默认保留最近 10 个版本

---

## 九、项目结构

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
└── math_mistake_analysts/
    └── {slug}/
        ├── SKILL.md
        ├── work.md
        ├── persona.md
        ├── method_skill.md
        ├── persona_skill.md
        ├── meta.json
        ├── students/
        ├── reports/
        │   └── daily/
        ├── knowledge/
        │   ├── problems/
        │   ├── error_patterns/
        │   └── sources/
        └── versions/
```

---

## 十、关键文件格式

### `math_mistake_analysts/{slug}/meta.json`

```json
{
  "name": "初中代数错题分析师",
  "slug": "chu-zhong-dai-shu-cuo-ti-fen-xi-shi",
  "created_at": "2026-04-22T10:00:00Z",
  "updated_at": "2026-04-22T12:00:00Z",
  "version": "v1",
  "generator": {
    "schema_version": "3",
    "mode": "synthetic",
    "skill_type": "math_mistake_analyst",
    "domain": "education",
    "subtype": "学生数学错题深度分析师"
  },
  "profile": {
    "based_on_real_person": false,
    "audience": "学生",
    "school_stage": "初中",
    "math_domains": ["方程与函数", "数与代数"],
    "school_context": "课后订正",
    "focus_areas": ["审题错误", "列式错误", "运算失误"],
    "identity_summary": "由多源题库与教学资料合成的数学错题深度分析师"
  }
}
```

---

## 十一、风险与边界

- 首版不把自动调度做成核心依赖，只预留接入位
- 学生身份信息建议在真实姓名、学号、别名之间提供可选策略
- 图片题与手写步骤输入支持依赖底层读取能力，首版不额外承诺 OCR 精度
- 相似题推荐效果取决于知识点与错因标签质量，因此首版必须重视 schema 设计

---

## 十二、验收标准

- 能创建新的数学错题深度分析师 skill
- 能围绕错因诊断、追问、提示、练习、记录、汇总生成结构完整的 artifact
- 生成目录包含 `students/`、`reports/daily/`、`knowledge/problems/`、`knowledge/error_patterns/`
- 文档、提示词、写入器、版本工具的命名与说明一致
- 回滚机制仍然可用
