#!/usr/bin/env python3
"""Validate a pi skill's SKILL.md frontmatter.

Usage: python quick_validate.py <skill-dir>
Exit code 0 when valid, 1 otherwise.
"""
import re
import sys
from pathlib import Path

ALLOWED = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
    "disable-model-invocation",
}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _parse_block(block):
    """Parse simple `key: value` frontmatter without a YAML dependency."""
    data = {}
    for raw in block.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw[:1].isspace():  # nested key (e.g. under metadata)
            continue
        key, sep, value = raw.partition(":")
        if not sep:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key.strip()] = value
    return data


def _read_frontmatter(text):
    if not text.startswith("---"):
        return None, "missing YAML frontmatter"
    end = text.find("\n---", 3)
    if end == -1:
        return None, "unterminated frontmatter"
    block = text[3:end]
    try:
        import yaml

        data = yaml.safe_load(block)
        if not isinstance(data, dict):
            return None, "frontmatter must be a mapping"
        return data, None
    except ImportError:
        return _parse_block(block), None
    except Exception as exc:  # malformed YAML
        return None, f"invalid YAML: {exc}"


def validate(skill_dir):
    skill_dir = Path(skill_dir)
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return False, "SKILL.md not found"

    data, err = _read_frontmatter(skill_md.read_text(encoding="utf-8"))
    if err:
        return False, err

    unknown = set(data) - ALLOWED
    if unknown:
        return False, f"unknown frontmatter keys: {', '.join(sorted(unknown))}"

    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return False, "missing or non-string 'name'"
    name = name.strip()
    if not NAME_RE.match(name):
        return False, f"name '{name}' must be kebab-case (a-z, 0-9, single hyphens)"
    if len(name) > 64:
        return False, f"name is {len(name)} chars; max 64"

    desc = data.get("description")
    if not isinstance(desc, str) or not desc.strip():
        return False, "missing or non-string 'description'"
    desc = desc.strip()
    if len(desc) > 1024:
        return False, f"description is {len(desc)} chars; max 1024"
    if "<" in desc or ">" in desc:
        return False, "description must not contain angle brackets"

    compat = data.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or len(compat) > 500):
        return False, "compatibility must be a string of at most 500 chars"

    if skill_dir.name and skill_dir.name != name:
        print(f"warning: name '{name}' differs from folder '{skill_dir.name}'")

    return True, "valid"


def main(argv):
    if len(argv) != 2:
        print("usage: python quick_validate.py <skill-dir>")
        return 2
    ok, message = validate(argv[1])
    print(message)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
