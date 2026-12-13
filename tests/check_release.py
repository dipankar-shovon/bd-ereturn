import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skill = root / "bd-ereturn" / "SKILL.md"
document = skill.read_text(encoding="utf-8")

frontmatter = re.match(
    r"\A---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^<>\n]+)\n---\n",
    document,
)
assert frontmatter and frontmatter.group(1) == skill.parent.name
assert 0 < len(frontmatter.group(2)) <= 1024

choice_example = re.search(r"```json\n(.*?)\n```", document, re.S)
assert choice_example, "Missing Claude choice tool example"
question = json.loads(choice_example.group(1))["questions"][0]
assert [option["label"] for option in question["options"]] == ["English", "\u09ac\u09be\u0982\u09b2\u09be"]
assert question["multiSelect"] is False
assert all(option["description"] for option in question["options"])
assert "AskUserQuestion" in document
assert "/bd-ereturn help me submit my e-Return" in document
assert len(frontmatter.group(2)) <= 200
for obsolete in ("\ue200genui\ue202", "request_user_input", "ChatGPT", "Codex", "bangladesh-e-return"):
    assert obsolete not in document, obsolete

gross = (75_000 + 30_000 + 10_000) * 12 + 120_000
taxable = gross - min(gross // 3, 500_000)
ordinary = 300_000 * 10 // 100 + (taxable - 675_000) * 15 // 100
investments = 24_000 + min(144_000, 120_000) + 2 * 39_600
rebate = min(taxable * 3 // 100, investments * 10 // 100, 750_000)
car_ait = 24_300
liability = ordinary - rebate
payments = 27_130 + car_ait + 5_000
assert liability > car_ait, "The standard fixture must not invoke the car threshold"
assert liability == payments == 56_430

opening = sum([650_000, 120_000, 240_000, 180_000, 10_000])
closing = sum([650_000, 874_970, 384_000, 259_200, 40_000])
sources = gross + 39_600
outflows = 451_000 + 24_000 + payments
assert opening + sources - outflows == closing == 2_208_170

demo = (skill.parent / "references/demo.md").read_text(encoding="utf-8")
for amount in (gross, taxable, ordinary, investments, rebate, payments, opening, closing, outflows):
    assert f"\u09f3{amount:,}" in demo, f"Demo amount changed: {amount:,}"

for marker in (
    "before the final review and submission handoff",
    "Draft \u2014 verification pending",
    "Explain the whole return",
    "Explain a section",
    "the taxpayer makes the declaration and presses **Submit**",
    "Report **filed** only",
):
    assert marker in document, f"Missing workflow instruction: {marker}"

print("Claude skill name, choices, demo calculations and handoff instructions pass.")
