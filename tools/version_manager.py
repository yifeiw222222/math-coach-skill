#!/usr/bin/env python3
"""
数学错题深度分析师 Skill 版本管理器

负责 Skill 文件的版本存档和回滚。
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

MAX_VERSIONS = 10
DEFAULT_BASE_DIR = "./math_mistake_analysts"
TRACKED_FILES = ("SKILL.md", "work.md", "persona.md", "method_skill.md", "persona_skill.md")


def list_versions(skill_dir: Path) -> list:
    """列出所有历史版本。"""
    versions_dir = skill_dir / "versions"
    if not versions_dir.exists():
        return []

    versions = []
    for version_dir in sorted(versions_dir.iterdir()):
        if not version_dir.is_dir():
            continue

        mtime = version_dir.stat().st_mtime
        archived_at = datetime.fromtimestamp(mtime, tz=timezone.utc).strftime("%Y-%m-%d %H:%M")
        files = [item.name for item in version_dir.iterdir() if item.is_file()]
        versions.append(
            {
                "version": version_dir.name,
                "archived_at": archived_at,
                "files": files,
                "path": str(version_dir),
            }
        )

    return versions


def rollback(skill_dir: Path, target_version: str) -> bool:
    """回滚到指定版本。"""
    version_dir = skill_dir / "versions" / target_version
    if not version_dir.exists():
        print(f"错误：版本 {target_version} 不存在", file=sys.stderr)
        return False

    meta_path = skill_dir / "meta.json"
    current_version = "v?"
    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        current_version = meta.get("version", current_version)
        backup_dir = skill_dir / "versions" / f"{current_version}_before_rollback"
        backup_dir.mkdir(parents=True, exist_ok=True)
        for fname in TRACKED_FILES:
            src = skill_dir / fname
            if src.exists():
                shutil.copy2(src, backup_dir / fname)

    restored_files = []
    for fname in TRACKED_FILES:
        src = version_dir / fname
        if src.exists():
            shutil.copy2(src, skill_dir / fname)
            restored_files.append(fname)

    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        meta["version"] = target_version + "_restored"
        meta["updated_at"] = datetime.now(timezone.utc).isoformat()
        meta["rollback_from"] = current_version
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"已回滚到 {target_version}，恢复文件：{', '.join(restored_files)}")
    return True


def backup_current_version(skill_dir: Path) -> bool:
    """将当前版本存档到 versions/ 目录。"""
    meta_path = skill_dir / "meta.json"
    if not meta_path.exists():
        print("错误：找不到 meta.json，无法确定当前版本号", file=sys.stderr)
        return False

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    current_version = meta.get("version", "v1")
    version_dir = skill_dir / "versions" / current_version
    version_dir.mkdir(parents=True, exist_ok=True)

    backed_up = []
    for fname in TRACKED_FILES:
        src = skill_dir / fname
        if src.exists():
            shutil.copy2(src, version_dir / fname)
            backed_up.append(fname)

    if backed_up:
        print(f"已存档版本 {current_version}，文件：{', '.join(backed_up)}")
    else:
        print(f"警告：{current_version} 无可存档的文件")
    return True


def cleanup_old_versions(skill_dir: Path, max_versions: int = MAX_VERSIONS) -> None:
    """清理超出限制的旧版本。"""
    versions_dir = skill_dir / "versions"
    if not versions_dir.exists():
        return

    version_dirs = sorted(
        [item for item in versions_dir.iterdir() if item.is_dir()],
        key=lambda item: item.stat().st_mtime,
    )
    to_delete = version_dirs[:-max_versions] if len(version_dirs) > max_versions else []

    for old_dir in to_delete:
        shutil.rmtree(old_dir)
        print(f"已清理旧版本：{old_dir.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="数学错题深度分析师 Skill 版本管理器")
    parser.add_argument("--action", required=True, choices=["list", "backup", "rollback", "cleanup"])
    parser.add_argument("--slug", required=True, help="Skill slug")
    parser.add_argument("--version", help="目标版本号（rollback 时使用）")
    parser.add_argument(
        "--base-dir",
        default=DEFAULT_BASE_DIR,
        help=f"Skill 根目录（默认：{DEFAULT_BASE_DIR}）",
    )

    args = parser.parse_args()
    base_dir = Path(args.base_dir).expanduser()
    skill_dir = base_dir / args.slug

    if not skill_dir.exists():
        print(f"错误：找不到 Skill 目录 {skill_dir}", file=sys.stderr)
        sys.exit(1)

    if args.action == "list":
        versions = list_versions(skill_dir)
        if not versions:
            print(f"{args.slug} 暂无历史版本")
        else:
            print(f"{args.slug} 的历史版本：\n")
            for item in versions:
                files = ", ".join(item["files"])
                print(f"  {item['version']}  存档时间: {item['archived_at']}  文件: {files}")

    elif args.action == "backup":
        backup_current_version(skill_dir)

    elif args.action == "rollback":
        if not args.version:
            print("错误：rollback 操作需要 --version", file=sys.stderr)
            sys.exit(1)
        rollback(skill_dir, args.version)

    elif args.action == "cleanup":
        cleanup_old_versions(skill_dir)
        print("清理完成")


if __name__ == "__main__":
    main()
