from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9-]+$")


def validate_skill(path: Path) -> list[str]:
    errors: list[str] = []
    skill_md = path / "SKILL.md"
    if not skill_md.exists():
        return [f"{path.name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{path.name}: SKILL.md must start with YAML frontmatter")

    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{path.name}: malformed YAML frontmatter")
        return errors

    frontmatter = parts[1]
    name = None
    description = None
    for line in frontmatter.splitlines():
        if line.startswith("name:"):
            name = line.split(":", 1)[1].strip()
        if line.startswith("description:"):
            description = line.split(":", 1)[1].strip()

    if not name:
        errors.append(f"{path.name}: missing name")
    elif not NAME_RE.match(name):
        errors.append(f"{path.name}: invalid name {name!r}")
    elif name != path.name:
        errors.append(f"{path.name}: folder name does not match skill name {name!r}")

    if not description:
        errors.append(f"{path.name}: missing description")
    elif "Use " not in description:
        errors.append(f"{path.name}: description should include a Use trigger")

    agents_yaml = path / "agents" / "openai.yaml"
    if not agents_yaml.exists():
        errors.append(f"{path.name}: missing agents/openai.yaml")

    return errors


def main() -> int:
    if not SKILLS.exists():
        print(f"Missing skills directory: {SKILLS}", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for skill in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        all_errors.extend(validate_skill(skill))

    if all_errors:
        print("Skill validation failed:")
        for error in all_errors:
            print(f"- {error}")
        return 1

    print("All skills are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
