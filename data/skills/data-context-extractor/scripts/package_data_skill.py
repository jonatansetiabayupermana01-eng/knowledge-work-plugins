#!/usr/bin/env python3
"""
Package a generated data analysis skill into a distributable ZIP archive.
Requires Python 3.10+ and PyYAML to validate the header.

Usage:
    python package_data_skill.py <path/to/skill-folder> [output-directory]

Example:
    python package_data_skill.py /home/claude/acme-data-analyst
    python package_data_skill.py /home/claude/acme-data-analyst /tmp/outputs
"""

import sys
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml


def validate_skill(skill_path: Path) -> tuple[bool, str]:
    """Basic validation of skill structure."""

    skill_md = skill_path / "SKILL.md"
    if skill_md.is_symlink() or not skill_md.is_file():
        return False, "Expected a regular SKILL.md file"

    try:
        content = skill_md.read_text(encoding="utf-8")
        lines = content.splitlines()
        if not lines or lines[0] != "---" or "---" not in lines[1:]:
            return False, "SKILL.md missing YAML frontmatter"
        header = yaml.safe_load("\n".join(lines[1:lines.index("---", 1)]))
    except (OSError, UnicodeError, yaml.YAMLError):
        return False, "Cannot read SKILL.md or parse its YAML frontmatter"

    for field in ("name", "description"):
        value = header.get(field) if isinstance(header, dict) else None
        if not isinstance(value, str) or not value.strip():
            return False, f"SKILL.md needs a nonempty '{field}' in frontmatter"

    # Check for placeholder text that wasn't filled in
    if "[PLACEHOLDER]" in content or "[COMPANY]" in content:
        return False, "SKILL.md contains unfilled placeholder text"

    return True, "Validation passed"


def package_skill(skill_path: str, output_dir: str = None) -> Path | None:
    """
    Package a skill folder into a ZIP archive.

    Args:
        skill_path: Path to the skill folder
        output_dir: Optional output directory

    Returns:
        Path to the created .skill file, or None if error
    """
    skill_path = Path(skill_path).resolve()

    # Validate folder exists
    if not skill_path.exists():
        print(f"Error: Skill folder not found: {skill_path}")
        return None

    if not skill_path.is_dir():
        print(f"Error: Path is not a directory: {skill_path}")
        return None

    # Run validation
    print("Validating skill...")
    valid, message = validate_skill(skill_path)
    if not valid:
        print(f"Validation failed: {message}")
        return None
    print(f"{message}\n")

    # Determine output location
    skill_name = skill_path.name
    if output_dir:
        output_path = Path(output_dir).resolve()
    else:
        output_path = Path.cwd()

    skill_filename = output_path / f"{skill_name}.zip"
    try:
        output_path.mkdir(parents=True, exist_ok=True)
        if skill_filename.is_symlink():
            raise ValueError("Refusing to write to a symbolic link")
        # Replace previous output only after the new archive is complete.
        with TemporaryDirectory(dir=output_path, prefix=".package-") as temp:
            draft = Path(temp) / "skill.zip"
            with zipfile.ZipFile(draft, "w", zipfile.ZIP_DEFLATED) as zipf:
                for file_path in sorted(skill_path.rglob("*")):
                    # Only filter paths inside the skill. Its parent can be ~/.claude.
                    relative = file_path.relative_to(skill_path)
                    if any(part.startswith(".") or part == "__pycache__" for part in relative.parts):
                        continue
                    if file_path == skill_filename or file_path.is_symlink() or not file_path.is_file():
                        continue
                    if file_path.name == "Thumbs.db" or file_path.suffix in {".pyc", ".pyo"}:
                        continue
                    arcname = file_path.relative_to(skill_path.parent)
                    zipf.write(file_path, arcname)
                    print(f"  Added: {arcname}")
                zipf.getinfo(f"{skill_name}/SKILL.md")
            draft.replace(skill_filename)

        print(f"\nSuccessfully packaged skill to: {skill_filename}")
        return skill_filename

    except Exception as e:
        print(f"Error creating zip file: {e}")
        return None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    skill_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None

    print(f"Packaging skill: {skill_path}")
    if output_dir:
        print(f"   Output directory: {output_dir}")
    print()

    result = package_skill(skill_path, output_dir)
    sys.exit(0 if result else 1)


if __name__ == "__main__":
    main()
