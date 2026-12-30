from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
skills = [root / "SKILL.md"]
assert skills[0].is_file(), "expected root SKILL.md"
for path in skills:
    raw = path.read_text(encoding="utf-8")
    assert raw.startswith("---\n")
    front, body = raw.split("---", 2)[1:]
    name = re.search(r"(?m)^name: (.+)$", front).group(1)
    desc = re.search(r"(?m)^description: (.+)$", front).group(1)
    assert name == "xiaobai-weekly-review" and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64
    assert 0 < len(desc) <= 1024
    assert re.search(r'(?m)^  version: "[0-9]+\.[0-9]+\.[0-9]+"$', front)
    for section in ["目的", "执行", "输出", "验收"]:
        assert section in body, (name, section)
    for link in re.findall(r"\[[^\]]+\]\((references/[^)]+)\)", body):
        assert (path.parent / link).is_file(), (name, link)
    print("PASS", name)
for f in ["README.md", "CHANGELOG.md", "AGENTS.md", ".gitignore", "tests/acceptance.md"]:
    assert (root / f).is_file(), f
print("PASS repository structure; semantic acceptance tests not executed")
