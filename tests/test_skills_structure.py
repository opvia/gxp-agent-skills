"""Checks that this repository passes scripts/validate_skills.py, and that the script works."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))

import validate_skills  # noqa: E402

CONTRACT = {
    "serverInfo": {"version": "1.2.3"},
    "prompts": [{"name": "plan_visit", "arguments": [{"name": "site"}]}],
    "tools": [
        {
            "name": "find_part",
            "inputSchema": {
                "properties": {
                    "q": {"type": "string"},
                    "kind": {"type": "string", "enum": ["bolt", "nut"]},
                    "maxRows": {"type": "integer"},
                    "live": {"type": "boolean"},
                }
            },
        },
        {"name": "order_part", "inputSchema": {"properties": {"partId": {"type": "string"}}}},
    ],
}

SKILL = """---
name: parts
description: Finds parts. Use when someone needs a part.
license: MIT
metadata:
  version: "1.0"
---

# Parts

1. Call `find_part` with `q` (a name such as `washer`), `kind: "bolt"` or `"nut"`, and optional `live`.
   - `maxRows`: Number of rows.
2. Read [the guide](references/guide.md#sizes) or start from `plan_visit`.
"""

README = """# Parts (2 tools, v1.2.3)

## Included Skills (1)

| Skill | Path | Tools |
|---|---|---|
| **Parts** | [`parts`](skills/parts/SKILL.md) | `find_part` |
"""

FIND_PART = "is not an argument of find_part. Use kind, live, maxRows, q, or put quotes around a value"
NOT_TEXT = "YAML would not read this as text. Put it on one line in double quotes: "


def problems(skill=SKILL, readme=README):
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "skills/parts/references").mkdir(parents=True)
        (root / "skills/parts/references/guide.md").write_text("# Sizes\n", encoding="utf-8")
        (root / "skills/parts/SKILL.md").write_text(skill, encoding="utf-8")
        (root / "README.md").write_text(readme, encoding="utf-8")
        return validate_skills.validate(root, CONTRACT)


class RepositoryTest(unittest.TestCase):
    def test_every_skill_and_the_readme_pass(self):
        contract = json.loads(validate_skills.CONTRACT.read_text(encoding="utf-8"))
        self.assertEqual(validate_skills.validate(ROOT, contract), [])


class ValidatorTest(unittest.TestCase):
    maxDiff = None

    def check_skill(self, old, new, *expected):
        self.assertIn(old, SKILL)
        with self.subTest(new[:80]):
            found = problems(skill=SKILL.replace(old, new, 1))
            self.assertEqual(found, [f"skills/parts/SKILL.md: {message}" for message in expected])

    def check_readme(self, old, new, *expected):
        self.assertIn(old, README)
        with self.subTest(new[:80]):
            found = problems(readme=README.replace(old, new, 1))
            self.assertEqual(found, [f"README.md: {message}" for message in expected])

    def test_sound_skill_passes(self):
        self.assertEqual(problems(), [])

    def test_frontmatter_follows_the_specification(self):
        start = "must start with frontmatter between two --- lines"
        spelling = "name may only use a-z, 0-9 and single hyphens between them"
        directory = "name must match the directory parts"
        self.check_skill("---\nname", "name", start)
        self.check_skill("---\nname", "\ufeff---\nname", start)
        self.check_skill("name: parts", "name: other-parts", directory)
        for name in ("Parts", "parts-", "part--s", "part.s"):
            self.check_skill("name: parts", f"name: {name}", spelling, directory)
        self.check_skill("name: parts\n", "", "name is required")
        self.check_skill("Finds parts. Use when someone needs a part.", '" "', "description is required")
        self.check_skill("Finds parts.", "x" * 1024, "description is longer than 1024 characters")
        self.check_skill("license: MIT", "licence: MIT", "licence is not a field in the Agent Skills specification")
        self.check_skill("license: MIT", "name: parts", "name appears twice in the frontmatter")
        self.check_skill("license: MIT", "license", "cannot read this frontmatter line: license")

    def test_frontmatter_means_the_same_to_every_yaml_parser(self):
        # YAML rejects the first, cuts the second short and reads the others as other types.
        for text in ("Parts: find them", "Finds parts #1", "Yes", "2026-12-24", "[parts]", ">-"):
            self.check_skill("Finds parts. Use when someone needs a part.", text, NOT_TEXT + text)
        self.check_skill('version: "1.0"', "version: 1.0", NOT_TEXT + "1.0")
        for text in ('"Parts: find them #1"', "'Someone''s parts'"):
            self.check_skill("Finds parts. Use when someone needs a part.", text)

    def test_relative_links_resolve_inside_the_skill(self):
        link = "references/guide.md#sizes"
        self.check_skill(link, "references/gone.md", "link references/gone.md does not exist")
        self.check_skill(link, "references/Guide.md", "link references/Guide.md does not exist")
        self.check_skill(link, "../../README.md", "link ../../README.md points outside parts/")
        for target in ("https://example.com/gone", "#parts", "references"):
            self.check_skill(link, target)

    def test_tools_exist_in_the_contract(self):
        self.check_skill("`plan_visit`", "`plan_trip`", "plan_trip is not a tool in the MCP contract")
        self.check_skill("Finds parts.", "Runs find_parts.", "find_parts is not a tool in the MCP contract")
        for text in (
            "scripts/find_it.py",
            "`https://example.com/parts.json?search=(part_code:M6+AND+sold_date:2026)`",
            "`example.com/parts.json?search=part_code:M6+AND+sold_date:2026&sort=sold_date:desc`",
            "`find_part`, `order_part`",
        ):
            self.check_skill("`plan_visit`", text)
        with mock.patch.object(validate_skills, "OTHER_NAMES", {"sold_date", "partsPerBox"}):
            self.check_skill("optional `live`", "read `sold_date` and `partsPerBox`")

    def test_arguments_exist_in_the_contract(self):
        self.check_skill("optional `live`", "optional `size`", f"`size` {FIND_PART}")
        self.check_skill("optional `live`", "optional `live` (or `isLive`)", f"`isLive` {FIND_PART}")
        self.check_skill("optional `live`", "`limit: 5`", f"`limit` {FIND_PART}")
        self.check_skill("optional `live`", "`limit=5`", f"`limit` {FIND_PART}")
        self.check_skill("`maxRows`: Number", "`rows`: Number", f"`rows` {FIND_PART}")
        self.check_skill("`maxRows`: Number", "`partId`: Number", f"`partId` {FIND_PART}")
        self.check_skill("`plan_visit`", 'find_part(size="M6")', f"`size` {FIND_PART}")
        self.check_skill("`plan_visit`", 'find_part("M6")', "name every argument in the call to find_part")
        self.check_skill("`plan_visit`", 'find_part(q="M6"', "cannot read the call to find_part")

    def test_values_match_the_contract(self):
        kind = "Use bolt, nut"
        self.check_skill('or `"nut"`', 'or `"NUT"`', f"`kind` does not accept NUT. {kind}")
        self.check_skill('`kind: "bolt"`', "`kind` (`screw`)", f"`kind` does not accept screw. {kind}")
        self.check_skill('`kind: "bolt"`', '`kind: "screw"`', f"`kind` does not accept screw. {kind}")
        self.check_skill("`plan_visit`", 'find_part(kind="screw")', f"`kind` does not accept screw. {kind}")
        self.check_skill("`live`", '`live: "yes"`', "`live` does not accept yes. Use a value of type boolean")
        self.check_skill("`live`", "`maxRows: true`", "`maxRows` does not accept True. Use a value of type integer")
        self.check_skill("`maxRows`: Number of rows.", "`kind`: A part.", "`kind` needs its exact values in code: bolt, nut")

    def test_other_code_is_not_mistaken_for_an_argument(self):
        for text in (
            'report `gmpExempt` when `state === "Open"`',
            "`live` as `true`, then open `https://example.com/a?b=c`",
            "`live: true`",
            '`plan_visit`. Report `N2 = 3 × N1` and `"any text"`',
            'find_part(q="M6 (steel)", kind="nut", live=true, maxRows=5)',
            "\n\n   ```sh\n   run `size` partsPerBox [gone](gone.md)\n   ```\n",
        ):
            self.check_skill("optional `live`", text)

    def test_readme_lists_each_skill_once_with_its_own_tools(self):
        row = README.splitlines()[-1] + "\n"
        once = "must list each directory in skills/ once: "
        self.check_readme(row, "", f"{once}parts is listed 0 times")
        self.check_readme(row, row * 2, f"{once}parts is listed 2 times")
        self.check_readme("[`parts`]", "[`bolts`]", "the link to parts is labelled bolts")
        self.check_readme(
            "| `find_part` |", "| `order_part` |", "lists order_part for parts, but that skill never names it"
        )
        self.check_readme("Skills (1)", "Skills (2)", "needs the heading: ## Included Skills (1)")
        self.check_readme(
            "(2 tools, v1.2.3)", "(3 tools, v1.2.3)", "says (3 tools, v1.2.3), but the contract has (2 tools, v1.2.3)"
        )


if __name__ == "__main__":
    unittest.main()
