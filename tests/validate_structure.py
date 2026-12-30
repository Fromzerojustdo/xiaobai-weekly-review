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
    version = re.search(r'(?m)^  version: "([0-9.]+)"$', front).group(1)
    assert (root / "README.md").read_text(encoding="utf-8").splitlines()[0].endswith("v" + version)
    assert (root / "CHANGELOG.md").read_text(encoding="utf-8").split("## ", 1)[1].startswith("v" + version + " ")
    template = (root / "references/report-template.md").read_text(encoding="utf-8")
    stages = ["看见", "理解", "决策", "实践"]
    assert re.findall(r"(?m)^### [一二三四]、([^｜]+)｜", body) == stages
    assert re.findall(r"(?m)^## (.+)$", template) == stages
    for section in ["六步法", "七问", "零或一个", "交付前自查"]:
        assert section in body, (name, section)
    config = (root / "agents/openai.yaml").read_text(encoding="utf-8")
    assert "$" + name in config
    assert re.search(r"(?m)^  allow_implicit_invocation: true$", config)
    for size in ("small", "large"):
        icon = re.search(rf"(?m)^  icon_{size}: (.+)$", config).group(1)
        assert (root / icon).is_file(), icon
    for link in re.findall(r"\[[^\]]+\]\((references/[^)]+)\)", body):
        assert (path.parent / link).is_file(), (name, link)
    print("PASS", name)
for f in ["README.md", "CHANGELOG.md", "AGENTS.md", ".gitignore", "tests/acceptance.md"]:
    assert (root / f).is_file(), f
print("PASS repository structure; semantic acceptance tests not executed")
