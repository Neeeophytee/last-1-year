"""Check the catalog and plugin packages using the Python standard library."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((root / path).read_text(encoding="utf-8"))


def check(ok, message):
    if not ok:
        raise ValueError(message)


claude = load(".claude-plugin/plugin.json")
codex = load(".codex-plugin/plugin.json")
catalog = (root / "README.md").read_text(encoding="utf-8")
paths = []
for folder in sorted((root / "skills").iterdir()):
    skill = folder / "SKILL.md"
    expected = {skill}
    if folder.name == "hermes-wrapped":
        expected.update({folder/"scripts", folder/"scripts/render.py"})
    check(folder.is_dir() and set(folder.rglob("*")) == expected, folder)
    check(all(not path.is_symlink() for path in expected), folder)
    text = skill.read_text(encoding="utf-8")
    header = f"---\nname: {folder.name}\ndescription: Use when "
    check(text.startswith(header) and re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", folder.name), skill)
    check("\n---\n" in text and text.rsplit("\n## ", 1)[-1].startswith("Guardrails\n"), skill)
    check(f"(skills/{folder.name}/SKILL.md)" in catalog, folder.name)
    paths.append("./skills/" + folder.name)

check(paths and sorted(claude["skills"]) == paths, "Claude catalog mismatch")
check(codex["skills"] == "./skills/", "Codex directory mismatch")
check(claude["version"] == codex["version"], "Version mismatch")
for file in [".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"]:
    entry, = load(file)["plugins"]
    check(entry["name"] == claude["name"] == codex["name"] == "last-1-year", file)
    check(entry["source"] == "./", file)
for doc in root.rglob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
        if "://" not in link:
            check((doc.parent / link).exists(), link)
print(f"Verified {len(paths)} skills, both plugins, marketplaces and documentation links")
