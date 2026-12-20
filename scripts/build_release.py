#!/usr/bin/env python3
"""重建 agent-dev 资源包，并将 Skill 与快速上手指南打包到 out/。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import build_skill_package as kit


RELEASE_PATH = kit.PROJECT_ROOT / "out" / "PluginBaseAgent.zip"


def main() -> int:
    argparse.ArgumentParser(description=__doc__).parse_args()
    skill = kit.PROJECT_ROOT / "skill" / kit.SKILL_NAME
    try:
        for required in (skill / "SKILL.md", skill / "scripts" / "install_kit.py"):
            if not required.is_file():
                raise RuntimeError(f"缺少 Skill 文件：{required}")

        kit.build(kit.OUTPUT_PATH, kit.source_files())
        print(f"已构建 Skill 资源包：{kit.OUTPUT_PATH}")

        # 必须在资源包生成后再收集文件，确保全新检出时也能包含内层 ZIP。
        entries = kit.source_files((Path("QUICKSTART.md"), Path("skill")))
        kit.write_archive(RELEASE_PATH, entries)
    except (OSError, RuntimeError) as error:
        print(f"构建失败：{error}", file=sys.stderr)
        return 1
    print(f"已构建发行包：{RELEASE_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
