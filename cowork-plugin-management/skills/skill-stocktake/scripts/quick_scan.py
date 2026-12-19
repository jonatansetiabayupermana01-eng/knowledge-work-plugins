"""Read only the SKILL.md of each explicitly selected local skill."""
import argparse
import json
from pathlib import Path
import re

import yaml


def owner(raw):
    parts = raw.split("/")
    if (len(parts) < 4 or parts[1] != "skills"
            or any(not part or part.startswith(".") or "\\" in part or ":" in part for part in parts)
            or not all(re.fullmatch(r"[a-z0-9][a-z0-9-]*", parts[i]) for i in (0, 2))):
        raise ValueError("Expected plugin/skills/name/file with no hidden or parent paths")
    return Path(*parts[:3])


def inspect(folder):
    path = folder / "SKILL.md"
    if any(part.is_symlink() for part in (path, *path.parents)):
        return ["Symlink refused"]
    if not path.is_file():
        return ["Missing SKILL.md"]
    if path.stat().st_size > 512 * 1024:
        return ["SKILL.md exceeds quick scan limit"]
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
        if not lines or lines[0] != "---" or "---" not in lines[1:]:
            return ["Missing frontmatter delimiters"]
        end = lines.index("---", 1)
        metadata = yaml.safe_load("\n".join(lines[1:end]))
    except (UnicodeError, yaml.YAMLError, RecursionError):
        return ["Invalid UTF-8 or YAML"]
    if not isinstance(metadata, dict):
        return ["Expected frontmatter mapping"]
    issues = []
    if metadata.get("name") != folder.name:
        issues.append("Skill name differs from directory")
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip():
        issues.append("Missing description")
    if not isinstance(metadata.get("disable-model-invocation", False), bool):
        issues.append("Expected boolean disable-model-invocation")
    if not any(line.strip() for line in lines[end + 1:]):
        issues.append("Empty skill body")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="Changed file path relative to the marketplace root")
    try:
        folders = sorted({owner(raw) for raw in parser.parse_args().paths})
    except ValueError as exc:
        parser.error(str(exc))
    results = {}
    for folder in folders:
        try:
            results[folder.as_posix()] = inspect(folder)
        except OSError:
            results[folder.as_posix()] = ["Cannot read SKILL.md"]
    print(json.dumps(results, indent=2))
    return int(any(results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
