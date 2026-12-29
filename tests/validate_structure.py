"""Check the repository contract. Behavioral cases live in acceptance.md."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def validate():
    raw = read("SKILL.md")
    assert raw.startswith("---\n")
    front, body = raw.split("---", 2)[1:]
    name = re.search(r"(?m)^name: (.+)$", front).group(1)
    description = re.search(r"(?m)^description: (.+)$", front).group(1)
    assert name == "xiaobai-weekly-review"
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64
    assert 0 < len(description) <= 1024
    version = re.search(r'(?m)^  version: "(\d+\.\d+\.\d+)"$', front).group(1)
    assert read("README.md").splitlines()[0].endswith("v" + version), "README version"
    assert read("CHANGELOG.md").split("## ", 1)[1].startswith("v" + version + " "), "changelog version"
    for section in ["目的", "执行", "输出", "验收"]:
        assert "## " + section in body, section
    for path in ["AGENTS.md", ".gitignore", "tests/acceptance.md"]:
        assert (ROOT / path).is_file(), path
    for path in ["SKILL.md", "README.md"]:
        for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", read(path)):
            if not link.startswith(("https://", "#")):
                assert (ROOT / link.split("#")[0]).is_file(), link

    template = "references/report-template.md"
    rules = "references/continuity.md"
    for path in [template, rules]:
        assert "(" + path + ")" in body, path
    for category in ["长期问题", "行动实验", "个人认知", "AI 错误与预测"]:
        assert category in read(template) and category in read(rules), category
    for metric in ["90%", "10 倍", "80%"]:
        assert metric in read(rules), metric
    assert "先看这一屏" in read(template)
    assert "零或一个" in body
    for obsolete in ["三个值得追问的问题", "三个行动实验候选", "三问三实验"]:
        assert obsolete not in body + read(template), obsolete
    print("PASS", name, version, "structure only; run semantic cases separately")


if __name__ == "__main__":
    validate()
