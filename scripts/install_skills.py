#!/usr/bin/env python3
"""Install IS Design Agent Skills into common agent discovery folders."""
from pathlib import Path
import argparse, shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".agents" / "skills"
TARGETS = {
    "agents": Path(".agents/skills"),
    "claude": Path(".claude/skills"),
    "opencode": Path(".opencode/skills"),
    "copilot": Path(".github/skills"),
    "cursor": Path(".cursor/skills"),
    "gemini": Path(".gemini/skills"),
}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("destination", type=Path, help="Target project root")
    p.add_argument("--agents", nargs="+", choices=TARGETS, default=["agents"], help="Agent folders to install")
    a=p.parse_args()
    dest=a.destination.expanduser().resolve()
    if not SOURCE.is_dir(): raise SystemExit(f"Missing source skills: {SOURCE}")
    for agent in a.agents:
        out=dest/TARGETS[agent]
        out.mkdir(parents=True,exist_ok=True)
        for skill in SOURCE.iterdir():
            if skill.is_dir(): shutil.copytree(skill,out/skill.name,dirs_exist_ok=True)
        print(f"Installed {len([x for x in SOURCE.iterdir() if x.is_dir()])} skills -> {out}")
if __name__ == "__main__": main()
