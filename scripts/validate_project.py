#!/usr/bin/env python3
"""Validate IS Design skills and internal references using only Python stdlib."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".agents" / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter start")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("missing YAML frontmatter end")
    raw = text[4:end]
    fields = {}
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#") or line.startswith(" "):
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip().strip('"\'')
    return fields, text[end + 5:]


def main():
    errors, warnings = [], []
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()) if SKILLS_DIR.exists() else []
    if not skill_dirs:
        errors.append("No skill folders found")
    ids = {p.name for p in skill_dirs}
    skill_text = {}

    for folder in skill_dirs:
        path = folder / "SKILL.md"
        if not path.is_file():
            errors.append(f"{folder.name}: missing SKILL.md")
            continue
        try:
            text = path.read_text(encoding="utf-8")
            fm, body = parse_frontmatter(text)
            name = fm.get("name", "")
            desc = fm.get("description", "")
            if not NAME_RE.fullmatch(name): errors.append(f"{folder.name}: invalid skill name {name!r}")
            if name != folder.name: errors.append(f"{folder.name}: frontmatter name must match directory")
            if not desc or len(desc) > 1024: errors.append(f"{folder.name}: description missing or >1024 chars")
            desc_line = next((line for line in text.splitlines() if line.startswith("description: ")), "")
            try:
                json.loads(desc_line[len("description: "):])
            except Exception:
                errors.append(f"{folder.name}: description must be a valid quoted YAML scalar")
            if len(body.strip()) < 250: warnings.append(f"{folder.name}: unusually short skill instructions")
            skill_text[folder.name] = text
        except Exception as exc:
            errors.append(f"{folder.name}: {exc}")

    # Verify platform-specific copies remain byte-for-byte identical to canonical skills.
    for platform_dir in [ROOT / ".claude" / "skills", ROOT / ".opencode" / "skills"]:
        platform_ids = {p.name for p in platform_dir.iterdir() if p.is_dir()} if platform_dir.exists() else set()
        if platform_ids != ids:
            errors.append(f"{platform_dir.relative_to(ROOT)} does not contain the same skill set")
        for sid in ids & platform_ids:
            canonical = SKILLS_DIR / sid / "SKILL.md"
            copied = platform_dir / sid / "SKILL.md"
            if not copied.is_file() or copied.read_bytes() != canonical.read_bytes():
                errors.append(f"{platform_dir.relative_to(ROOT)}/{sid}/SKILL.md differs from canonical copy")

    dep_file = ROOT / "skill-dependencies.json"
    if not dep_file.is_file():
        errors.append("missing skill-dependencies.json")
    else:
        try:
            dependencies = json.loads(dep_file.read_text(encoding="utf-8"))
            for sid, deps in dependencies.items():
                if sid not in ids: errors.append(f"dependency graph: missing skill node {sid}")
                for dep in deps:
                    if dep not in ids: errors.append(f"{sid}: missing dependency {dep}")
            if set(dependencies) != ids: errors.append("dependency graph and skill folders do not match")
        except Exception as exc:
            errors.append(f"invalid skill-dependencies.json: {exc}")

    for sid, text in skill_text.items():
        folder = SKILLS_DIR / sid
        for ref_path in re.findall(r"`((?:\.\./|references/)[^`]+\.md)`", text):
            resolved = (folder / ref_path).resolve()
            if not resolved.is_file():
                errors.append(f"{sid}: missing supporting reference {ref_path}")

    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        content = md.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            local = (md.parent / target.split("#", 1)[0]).resolve()
            if target.split("#", 1)[0] and not local.exists():
                errors.append(f"{md.relative_to(ROOT)}: broken local link {target}")

    required = ["README.md", "README_AR.md", "LICENSE", "INSTALL.md", "CITATION.cff", "skill-index.json", "references/book-map.md", "references/engineering-method.md", "references/workflow-matrix.md", "references/coverage-matrix.md", "templates/design-review-checklist.md", "templates/feasibility-assessment.md", "templates/traceability-matrix.md", "examples/fictional-clinic-system.md"]
    for rel in required:
        if not (ROOT / rel).is_file(): errors.append(f"missing required file: {rel}")
    for n in range(1, 15):
        chapter = ROOT / "references" / "chapter-guides" / f"chapter-{n:02d}.md"
        if not chapter.is_file(): errors.append(f"missing chapter guide: {chapter.relative_to(ROOT)}")

    try:
        index = json.loads((ROOT / "skill-index.json").read_text(encoding="utf-8"))
        indexed = {item["id"] for item in index["skills"]}
        if indexed != ids: errors.append("skill-index.json does not match skill folders")
    except Exception as exc:
        errors.append(f"invalid skill-index.json: {exc}")

    print(f"IS Design validation: {len(skill_text)} skills discovered")
    for w in warnings: print(f"WARNING: {w}")
    if errors:
        for e in errors: print(f"ERROR: {e}")
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"PASSED: skills, dependencies, references and repository links checked; {len(warnings)} warning(s)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
