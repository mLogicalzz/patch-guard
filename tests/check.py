"""Repo self-check: python3 tests/check.py"""
import json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
manifest = json.loads((root / ".claude-plugin/plugin.json").read_text())
market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
assert manifest["name"] == market["plugins"][0]["name"] == "patch-guard"
assert f"[{manifest['version']}]" in (root / "CHANGELOG.md").read_text()

skills = sorted((root / "skills").glob("*/SKILL.md"))
assert len(skills) == 5
shared = set()
for path in skills:
    text = path.read_text()
    front = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", text)
    assert front, f"bad frontmatter: {path}"
    assert front[1] == path.parent.name
    assert 0 < len(front[2]) <= 1024 and ": " not in front[2]
    assert f"`{front[1]}`" in (root / "README.md").read_text()
    shared.add(text[text.index("## Review method"):])
assert len(shared) == 1, "shared sections differ between skills"
print("OK: 5 skills, manifests and docs consistent")
