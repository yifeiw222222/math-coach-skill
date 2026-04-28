#!/usr/bin/env python3
"""
数学错题深度分析师 Skill 文件写入器

负责将生成的 work.md、persona.md 写入到正确的目录结构，
并生成 meta.json 和完整的 SKILL.md。
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


SKILL_MD_TEMPLATE = """\
---
name: {slug}
description: {name}，{identity}
user-invocable: true
---

# {name}

{identity}

---

## PART A：深度诊断方法

{work_content}

---

## PART B：互动人格

{persona_content}

---

## 运行规则

接收到任何错题、订正请求或学习追问时：

1. **先由 PART B 判断**：先不要急着解释，先确认学生是否说清楚了题目、步骤和卡点
2. **再由 PART A 执行**：按诊断顺序定位错因，决定下一轮只追问一个关键问题
3. **输出时保持 PART B 的表达风格**：尊重学生、鼓励思考、不过早报答案
4. **在对话收束后形成闭环**：根据错因推荐练习，并将关键信息写入学生记录

**默认工作方式：先诊断，再追问，再提示，再练习，再汇总。**
**PART B 的 Layer 0 规则永远优先，任何情况下不得违背。**
"""


DEFAULT_BASE_DIR = "./math_mistake_analysts"
DEFAULT_FALLBACK_SLUG = "math-mistake-analyst"


def slugify(name: str) -> str:
    """将名称转为 slug。"""
    try:
        from pypinyin import lazy_pinyin

        parts = lazy_pinyin(name)
        slug = "-".join(parts)
    except ImportError:
        result = []
        for char in name.lower():
            if char.isascii() and (char.isalnum() or char in ("-", "_")):
                result.append(char)
            elif char == " ":
                result.append("-")
        slug = "".join(result)

    slug = re.sub(r"[-_]+", "-", slug).strip("-")
    return slug if slug else DEFAULT_FALLBACK_SLUG


def build_identity_string(meta: dict) -> str:
    """从 meta 构建身份描述字符串。"""
    profile = meta.get("profile", {})
    generator = meta.get("generator", {})

    audience = profile.get("audience", "学生")
    school_stage = profile.get("school_stage", "通用")
    math_domains = profile.get("math_domains", [])
    domain_text = "、".join(math_domains) if math_domains else "数学通用"
    subtype = generator.get("subtype", "学生数学错题深度分析师")

    return f"面向{audience}的{subtype}，聚焦{school_stage}{domain_text}场景"


def ensure_meta_defaults(meta: dict, slug: str) -> dict:
    """为新的数学错题深度分析师 skill 填充默认 meta。"""
    now = datetime.now(timezone.utc).isoformat()

    meta.setdefault("name", slug)
    meta["slug"] = slug
    meta.setdefault(
        "generator",
        {
            "schema_version": "3",
            "mode": "synthetic",
            "skill_type": "math_mistake_analyst",
            "domain": "education",
            "subtype": "学生数学错题深度分析师",
        },
    )
    meta.setdefault(
        "profile",
        {
            "based_on_real_person": False,
            "audience": "学生",
            "school_stage": "通用",
            "math_domains": [],
            "school_context": "课后订正",
            "focus_areas": [],
            "identity_summary": "由多源题库与教学资料合成的数学错题深度分析师",
        },
    )
    meta.setdefault(
        "analysis_traits",
        {
            "error_taxonomy": [],
            "coaching_style": [],
            "decision_principles": [
                "信息不足时先追问，不直接下结论",
                "默认使用苏格拉底式提问推进学生思考",
                "练习推荐优先按知识点、错因标签和难度层级匹配",
            ],
            "taboos": [
                "在未完成诊断前直接报完整答案",
                "把学生问题简单归因为不认真",
            ],
        },
    )
    meta.setdefault(
        "student_record_policy",
        {
            "mode": "per_student",
            "identifier": "name",
            "retention_preference": "longitudinal",
            "fields": [
                "student_name",
                "last_interaction_at",
                "mistake_history",
                "mastery_status",
                "high_frequency_errors",
            ],
        },
    )
    meta.setdefault(
        "reporting_config",
        {
            "mode": "manual_with_scheduling_ready",
            "summary_granularity": "daily",
            "teacher_view_preferences": [
                "高频错因",
                "高频知识点",
                "需持续跟进学生",
                "备课建议",
            ],
        },
    )
    meta.setdefault(
        "material_requirements",
        {
            "lesson_foundations": [
                "错题所在章节的教案 / 学案 / 讲义 / 知识点说明",
            ],
            "problem_collections": [
                "对应章节的习题 / 题库 / 真题 / 变式题 / 错题集",
            ],
            "school_stage_coverage": [],
            "chapter_coverage": [],
            "indexing_strategy": "按学段、章节、材料类型拆成多个 Markdown 文件，并维护总索引与子索引",
        },
    )
    meta.setdefault("knowledge_sources", [])
    meta.setdefault(
        "synthesis",
        {
            "source_count": len(meta.get("knowledge_sources", [])),
            "coverage": {},
            "conflicts": [],
            "synthesis_principles": [
                "优先采用跨来源重复出现的可执行诊断与引导模式",
                "当策略依赖学段、题型或学生状态时，明确标注适用条件",
            ],
        },
    )
    meta.setdefault("created_at", now)
    meta["updated_at"] = now
    meta.setdefault("version", "v1")
    meta.setdefault("corrections_count", 0)
    return meta


def create_skill(
    base_dir: Path,
    slug: str,
    meta: dict,
    work_content: str,
    persona_content: str,
) -> Path:
    """创建新的数学错题深度分析师 Skill 目录结构。"""
    skill_dir = base_dir / slug
    skill_dir.mkdir(parents=True, exist_ok=True)

    (skill_dir / "versions").mkdir(exist_ok=True)
    (skill_dir / "knowledge" / "lesson_notes" / "primary").mkdir(parents=True, exist_ok=True)
    (skill_dir / "knowledge" / "lesson_notes" / "middle").mkdir(parents=True, exist_ok=True)
    (skill_dir / "knowledge" / "lesson_notes" / "high").mkdir(parents=True, exist_ok=True)
    (skill_dir / "knowledge" / "problem_sets" / "primary").mkdir(parents=True, exist_ok=True)
    (skill_dir / "knowledge" / "problem_sets" / "middle").mkdir(parents=True, exist_ok=True)
    (skill_dir / "knowledge" / "problem_sets" / "high").mkdir(parents=True, exist_ok=True)
    (skill_dir / "knowledge" / "error_patterns").mkdir(parents=True, exist_ok=True)
    (skill_dir / "students").mkdir(exist_ok=True)
    (skill_dir / "reports" / "daily").mkdir(parents=True, exist_ok=True)

    (skill_dir / "knowledge" / "INDEX.md").write_text(
        "# 知识库总索引\n\n"
        "## 使用说明\n"
        "- 将不同学段、不同章节的材料拆成多个 Markdown 文件。\n"
        "- 先把章节知识基础材料放入 `lesson_notes/`，把对应习题材料放入 `problem_sets/`。\n"
        "- 在下方索引表登记每份材料的学段、章节、材料类型、知识点标签与文件路径。\n\n"
        "## 索引字段\n"
        "- 学段\n- 章节\n- 材料类型\n- 知识点标签\n- 文件路径\n- 适用说明\n\n"
        "## Materials\n\n"
        "| 学段 | 章节 | 材料类型 | 知识点标签 | 文件路径 | 适用说明 |\n"
        "|------|------|----------|------------|----------|----------|\n",
        encoding="utf-8",
    )
    (skill_dir / "knowledge" / "lesson_notes" / "INDEX.md").write_text(
        "# lesson_notes 索引\n\n"
        "用于登记章节知识基础材料（教案 / 学案 / 讲义 / 知识点说明）。\n\n"
        "| 学段 | 章节 | 材料类型 | 知识点标签 | 文件路径 | 备注 |\n"
        "|------|------|----------|------------|----------|------|\n",
        encoding="utf-8",
    )
    (skill_dir / "knowledge" / "problem_sets" / "INDEX.md").write_text(
        "# problem_sets 索引\n\n"
        "用于登记章节习题材料（题库 / 真题 / 变式题 / 错题集）。\n\n"
        "| 学段 | 章节 | 材料类型 | 知识点标签 | 文件路径 | 难度/备注 |\n"
        "|------|------|----------|------------|----------|-----------|\n",
        encoding="utf-8",
    )

    (skill_dir / "work.md").write_text(work_content, encoding="utf-8")
    (skill_dir / "persona.md").write_text(persona_content, encoding="utf-8")

    meta = ensure_meta_defaults(meta, slug)
    name = meta.get("name", slug)
    identity = build_identity_string(meta)

    skill_md = SKILL_MD_TEMPLATE.format(
        slug=slug,
        name=name,
        identity=identity,
        work_content=work_content,
        persona_content=persona_content,
    )
    (skill_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")

    method_only = (
        f"---\nname: {slug}-method\n"
        f"description: {name} 的错题诊断方法（仅 Method，无 Persona）\n"
        f"user-invocable: true\n---\n\n{work_content}\n"
    )
    (skill_dir / "method_skill.md").write_text(method_only, encoding="utf-8")

    persona_only = (
        f"---\nname: {slug}-persona\n"
        f"description: {name} 的互动人格（仅 Persona，无 Method）\n"
        f"user-invocable: true\n---\n\n{persona_content}\n"
    )
    (skill_dir / "persona_skill.md").write_text(persona_only, encoding="utf-8")

    (skill_dir / "meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return skill_dir


def append_correction_section(content: str, correction_line: str) -> str:
    target = "## Correction 记录"
    if target in content:
        insert_pos = content.index(target) + len(target)
        rest = content[insert_pos:]
        skip = "\n\n（暂无记录）"
        if rest.startswith(skip):
            rest = rest[len(skip):]
        return content[:insert_pos] + correction_line + rest
    return content + f"\n\n## Correction 记录\n{correction_line}\n"


def update_skill(
    skill_dir: Path,
    work_patch: Optional[str] = None,
    persona_patch: Optional[str] = None,
    correction: Optional[dict] = None,
    correction_target: str = "persona",
) -> str:
    """更新现有 Skill，先存档当前版本，再写入更新。"""
    meta_path = skill_dir / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))

    current_version = meta.get("version", "v1")
    try:
        version_num = int(current_version.lstrip("v").split("_")[0]) + 1
    except ValueError:
        version_num = 2
    new_version = f"v{version_num}"

    version_dir = skill_dir / "versions" / current_version
    version_dir.mkdir(parents=True, exist_ok=True)
    for fname in ("SKILL.md", "work.md", "persona.md", "method_skill.md", "persona_skill.md"):
        src = skill_dir / fname
        if src.exists():
            shutil.copy2(src, version_dir / fname)

    if work_patch:
        current_work = (skill_dir / "work.md").read_text(encoding="utf-8")
        (skill_dir / "work.md").write_text(current_work + "\n\n" + work_patch, encoding="utf-8")

    if persona_patch:
        current_persona = (skill_dir / "persona.md").read_text(encoding="utf-8")
        (skill_dir / "persona.md").write_text(current_persona + "\n\n" + persona_patch, encoding="utf-8")

    if correction:
        correction_line = (
            f"\n- [场景：{correction.get('scene', '通用')}] "
            f"不应该 {correction['wrong']}，应该 {correction['correct']}"
        )
        if correction_target == "work":
            current_work = (skill_dir / "work.md").read_text(encoding="utf-8")
            (skill_dir / "work.md").write_text(
                append_correction_section(current_work, correction_line),
                encoding="utf-8",
            )
        else:
            current_persona = (skill_dir / "persona.md").read_text(encoding="utf-8")
            (skill_dir / "persona.md").write_text(
                append_correction_section(current_persona, correction_line),
                encoding="utf-8",
            )
        meta["corrections_count"] = meta.get("corrections_count", 0) + 1

    work_content = (skill_dir / "work.md").read_text(encoding="utf-8")
    persona_content = (skill_dir / "persona.md").read_text(encoding="utf-8")
    name = meta.get("name", skill_dir.name)
    identity = build_identity_string(meta)

    skill_md = SKILL_MD_TEMPLATE.format(
        slug=skill_dir.name,
        name=name,
        identity=identity,
        work_content=work_content,
        persona_content=persona_content,
    )
    (skill_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")

    method_only = (
        f"---\nname: {skill_dir.name}-method\n"
        f"description: {name} 的错题诊断方法（仅 Method，无 Persona）\n"
        f"user-invocable: true\n---\n\n{work_content}\n"
    )
    (skill_dir / "method_skill.md").write_text(method_only, encoding="utf-8")

    persona_only = (
        f"---\nname: {skill_dir.name}-persona\n"
        f"description: {name} 的互动人格（仅 Persona，无 Method）\n"
        f"user-invocable: true\n---\n\n{persona_content}\n"
    )
    (skill_dir / "persona_skill.md").write_text(persona_only, encoding="utf-8")

    meta["version"] = new_version
    meta["updated_at"] = datetime.now(timezone.utc).isoformat()
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    return new_version


def list_skills(base_dir: Path) -> list:
    """列出所有已创建的数学错题深度分析师 Skill。"""
    skills = []
    if not base_dir.exists():
        return skills

    for skill_dir in sorted(base_dir.iterdir()):
        if not skill_dir.is_dir():
            continue
        meta_path = skill_dir / "meta.json"
        if not meta_path.exists():
            continue

        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except Exception:
            continue

        skills.append(
            {
                "slug": meta.get("slug", skill_dir.name),
                "name": meta.get("name", skill_dir.name),
                "identity": build_identity_string(meta),
                "version": meta.get("version", "v1"),
                "updated_at": meta.get("updated_at", ""),
                "corrections_count": meta.get("corrections_count", 0),
            }
        )

    return skills


def main() -> None:
    parser = argparse.ArgumentParser(description="数学错题深度分析师 Skill 文件写入器")
    parser.add_argument("--action", required=True, choices=["create", "update", "list"])
    parser.add_argument("--slug", help="Skill slug（用于目录名）")
    parser.add_argument("--name", help="分析师名称")
    parser.add_argument("--meta", help="meta.json 文件路径")
    parser.add_argument("--work", help="work.md 内容文件路径")
    parser.add_argument("--persona", help="persona.md 内容文件路径")
    parser.add_argument("--work-patch", help="work.md 增量更新内容文件路径")
    parser.add_argument("--persona-patch", help="persona.md 增量更新内容文件路径")
    parser.add_argument(
        "--base-dir",
        default=DEFAULT_BASE_DIR,
        help=f"Skill 根目录（默认：{DEFAULT_BASE_DIR}）",
    )

    args = parser.parse_args()
    base_dir = Path(args.base_dir).expanduser()

    if args.action == "list":
        skills = list_skills(base_dir)
        if not skills:
            print("暂无已创建的数学错题深度分析师 Skill")
        else:
            print(f"已创建 {len(skills)} 个数学错题深度分析师 Skill：\n")
            for item in skills:
                updated = item["updated_at"][:10] if item["updated_at"] else "未知"
                print(f"  [{item['slug']}]  {item['name']} — {item['identity']}")
                print(
                    f"    版本: {item['version']}  纠正次数: {item['corrections_count']}  更新: {updated}"
                )
                print()

    elif args.action == "create":
        if not args.slug and not args.name:
            print("错误：create 操作需要 --slug 或 --name", file=sys.stderr)
            sys.exit(1)

        meta: dict = {}
        if args.meta:
            meta = json.loads(Path(args.meta).read_text(encoding="utf-8"))
        if args.name:
            meta["name"] = args.name

        slug = args.slug or slugify(meta.get("name", DEFAULT_FALLBACK_SLUG))
        work_content = Path(args.work).read_text(encoding="utf-8") if args.work else ""
        persona_content = Path(args.persona).read_text(encoding="utf-8") if args.persona else ""

        skill_dir = create_skill(base_dir, slug, meta, work_content, persona_content)
        print(f"✅ Skill 已创建：{skill_dir}")
        print(f"   完整版：/{slug}")
        print(f"   方法版：/{slug}-method")
        print(f"   人格版：/{slug}-persona")

    elif args.action == "update":
        if not args.slug:
            print("错误：update 操作需要 --slug", file=sys.stderr)
            sys.exit(1)

        skill_dir = base_dir / args.slug
        if not skill_dir.exists():
            print(f"错误：找不到 Skill 目录 {skill_dir}", file=sys.stderr)
            sys.exit(1)

        work_patch = Path(args.work_patch).read_text(encoding="utf-8") if args.work_patch else None
        persona_patch = Path(args.persona_patch).read_text(encoding="utf-8") if args.persona_patch else None

        new_version = update_skill(skill_dir, work_patch, persona_patch)
        print(f"✅ Skill 已更新到 {new_version}：{skill_dir}")


if __name__ == "__main__":
    main()
