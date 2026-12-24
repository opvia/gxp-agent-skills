"""Check every skill against the Agent Skills specification, the MCP contract and the README.

An agent follows a skill literally, so a wrong tool or argument name here means that the
user's data never reaches the tool. The contract is a copy of contracts/seal-gxp.json in
opvia/seal-gxp-mcp. Copy it again when the tools change.

Specification: https://agentskills.io/specification
"""

import ast
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = Path(__file__).with_name("seal-gxp-contract.json")

LIMITS = {"name": 64, "description": 1024, "compatibility": 500}
FIELDS = {*LIMITS, "license", "metadata", "allowed-tools"}
TYPES = {"array": list, "boolean": bool, "integer": int, "number": (int, float), "string": str}

# Names that skills write as code but that are not tools or arguments: values, response fields,
# symbols and fields of other APIs. Add to this list only after checking the contract.
OTHER_NAMES = {"true", "false", "eligible503b", "gmpExempt", "kLa", "qP"}

# What YAML turns into a boolean, a null, a number or a date.
NOT_TEXT = re.compile(
    r"(?i)true|false|yes|no|on|off|null|~|[-+]?(0x[\da-f_,]+|0o\d+|\.inf|\.nan|[\d.][\d.,:_e+-]*)"
)
FENCE = re.compile(r"^\s*(```|~~~).*?^\s*\1", re.S | re.M)
CODE = re.compile(r"`([^`]+)`")
URL = re.compile(r"https?://\S+")
# A snake_case word, unless it belongs to a path, a file name or a query such as
# `api.fda.gov/device/510k.json?search=product_code:QIH+AND+decision_date:2026`.
SNAKE = re.compile(r"(?<![\w/.?&=+-])[a-z0-9]+(?:_[a-z0-9]+)+(?!\w|[/.-]\w)")
# `cliffYear` or `vvm1`: never an ordinary word, so always worth checking.
MIXED = re.compile(r"[a-z]+[A-Z0-9]\w*")
# `live: true` or `live=true`, but not a URL or a comparison.
PAIR = re.compile(r"([a-z]\w*)(?:: ?|=)(?!//|=)(\S.*)")
# `"21 CFR Part 11"` or `CDRH`. A value with spaces needs quotes.
VALUE = re.compile(r'"([^"]*)"|[\w-]+')


def scalar(text):
    """Read a one-line YAML string. Refuse text that YAML would read as anything else."""
    if text.startswith('"'):
        return json.loads(text)
    if re.fullmatch(r"'(?:[^']|'')*'", text):
        return text[1:-1].replace("''", "'")
    if re.match(r"[-?:,\[\]{}#&*!|>'%@`]", text) or re.search(r": | #|:$|\t", text) or NOT_TEXT.fullmatch(text):
        raise ValueError(f"YAML would not read this as text. Put it on one line in double quotes: {text}")
    return text


def frontmatter(text):
    """Split SKILL.md into its frontmatter fields and its Markdown body."""
    match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        raise ValueError("must start with frontmatter between two --- lines")
    fields = {}
    for line in match[1].split("\n"):
        target = fields
        if line.startswith("  ") and isinstance(fields.get("metadata"), dict):
            target, line = fields["metadata"], line[2:]
        item = re.fullmatch(r"([A-Za-z][\w-]*):(?: +(.*?))? *", line)
        if not item:
            raise ValueError(f"cannot read this frontmatter line: {line}")
        name, value = item[1], item[2] or ""
        if name in target:
            raise ValueError(f"{name} appears twice in the frontmatter")
        target[name] = {} if (name, value) == ("metadata", "") else scalar(value)
    return fields, match[2]


def frontmatter_problems(fields, directory):
    for name in sorted(fields.keys() - FIELDS):
        yield f"{name} is not a field in the Agent Skills specification"
    if not isinstance(fields.get("metadata", {}), dict):
        yield "metadata must be a map of strings"
    for name in ("name", "description"):
        if not fields.get(name, "").strip():
            yield f"{name} is required"
    for name, limit in LIMITS.items():
        if len(fields.get(name, "")) > limit:
            yield f"{name} is longer than {limit} characters"
    name = fields.get("name", "")
    if name and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        yield "name may only use a-z, 0-9 and single hyphens between them"
    if name and name != directory:
        yield f"name must match the directory {directory}"


def link_problems(text, folder, root):
    """Check relative links in exact case, as GitHub and Linux do."""
    text = CODE.sub("", FENCE.sub("", text))
    targets = re.findall(r"\]\(<?([^)\s>]+)", text)
    targets += re.findall(r"^\s*\[[^\]]+\]:\s*<?([^\s>]+)", text, re.M)
    for target in targets:
        if re.match(r"[a-z][a-z0-9+.-]*:|#", target, re.I):
            continue
        place = folder
        for part in PurePosixPath(unquote(re.split("[?#]", target)[0])).parts:
            if part == "..":
                place = place.parent
            elif place.is_dir() and part in os.listdir(place):
                place = place / part
            else:
                yield f"link {target} does not exist"
                break
        else:
            if place != root and root not in place.parents:
                yield f"link {target} points outside {root.name}/"


def paragraphs(body):
    """Join wrapped lines, so each paragraph or list item is one (indent, text) pair."""
    joined = [(0, "")]
    for line in FENCE.sub("", body).split("\n"):
        text = line.strip()
        if joined[-1][1] and text and not re.match(r"([-*+]|\d+[.)])\s|[#|>]", text):
            joined[-1] = (joined[-1][0], f"{joined[-1][1]} {text}")
        else:
            joined.append((len(line) - len(line.lstrip()), text))
    return [item for item in joined if item[1]]


def code_spans(text):
    """Yield each code span, whether it is in brackets, and whether a sentence ended before it."""
    depth = position = 0
    for match in CODE.finditer(text):
        between = text[position : match.start()]
        depth = max(0, depth + between.count("(") - between.count(")"))
        position = match.end()
        yield match[1], depth > 0, bool(re.search(r"[.;] +[A-Z]", between))


def snake_names(text):
    return set(SNAKE.findall(URL.sub("", text)))


def signatures(contract):
    """Map each tool and prompt to the schemas of its arguments."""
    found = {tool["name"]: tool["inputSchema"].get("properties", {}) for tool in contract["tools"]}
    for prompt in contract["prompts"]:
        found[prompt["name"]] = {item["name"]: {"type": "string"} for item in prompt["arguments"]}
    return found


def literal(text):
    try:
        return json.loads(text)
    except ValueError:
        return text


def value_problem(name, schema, value):
    accepted, kind = schema.get("enum"), schema["type"]
    if accepted and value not in accepted:
        return f"`{name}` does not accept {value}. Use {', '.join(accepted)}"
    if not isinstance(value, TYPES[kind]) or (isinstance(value, bool) and kind != "boolean"):
        return f"`{name}` does not accept {value}. Use a value of type {kind}"
    return None


def name_problem(name, called, tools):
    accepted = sorted({argument for tool in called for argument in tools[tool]})
    return (
        f"`{name}` is not an argument of {' or '.join(called)}. "
        f"Use {', '.join(accepted)}, or put quotes around a value"
    )


def argument_problems(body, tools):
    """Check the arguments and values that the text tells an agent to pass.

    In a paragraph or list item that names a tool, and in the bullets nested under it, each
    `word` outside brackets is an argument. The code that follows an argument with a fixed
    list of values must come from that list.
    """
    mentioned = sorted(snake_names(body) & tools.keys())
    parents = []
    for indent, text in paragraphs(body):
        while parents and parents[-1][0] >= indent:
            parents.pop()
        here = [code for code in CODE.findall(text) if code in tools]
        if here:
            parents.append((indent, here))
        called = parents[-1][1] if parents else []
        name, schema = "", {}
        for code, bracketed, new_sentence in code_spans(text):
            if new_sentence:
                schema = {}
            if code in tools:
                called, schema = [code], {}
                continue
            pair = PAIR.fullmatch(code)
            word = pair[1] if pair else code
            if word in OTHER_NAMES:
                continue
            scope = called or mentioned
            found = [tools[tool][word] for tool in scope if word in tools[tool]]
            plain = called and not bracketed and re.fullmatch(r"[a-z]+", word)
            named = pair or plain or MIXED.fullmatch(word)
            value = VALUE.fullmatch(code)
            if found and named:
                name, schema = word, found[0]
                if pair:
                    yield value_problem(name, schema, literal(pair[2]))
            elif named and scope and word not in schema.get("enum", []):
                yield name_problem(word, scope, tools)
            elif value and "enum" in schema:
                yield value_problem(name, schema, value[1] or code)
        if "enum" in schema and re.fullmatch(r"\S+ `\w+`:[^`]*", text):
            yield f"`{name}` needs its exact values in code: {', '.join(schema['enum'])}"


def call_problems(body, tools):
    """Check examples written as tool_name(argument="value")."""
    for match in re.finditer(rf"\b({'|'.join(tools)})\(", body):
        tool = match[1]
        for end in re.finditer(r"\)", body[match.start() :]):
            try:
                call = ast.parse(body[match.start() :][: end.end()], mode="eval").body
                break
            except SyntaxError:
                continue
        else:
            yield f"cannot read the call to {tool}"
            continue
        if call.args:
            yield f"name every argument in the call to {tool}"
        for item in call.keywords:
            try:
                value = ast.literal_eval(item.value)
            except ValueError:
                value = literal(ast.unparse(item.value))
            if item.arg in tools[tool]:
                yield value_problem(item.arg, tools[tool][item.arg], value)
            else:
                yield name_problem(item.arg, [tool], tools)


def unknown_names(text, tools):
    known = OTHER_NAMES.union(tools, *tools.values())
    for name in sorted(snake_names(text) - known):
        yield f"{name} is not a tool in the MCP contract"


def index_problems(readme, skills, tools, contract):
    """Check that the README lists each skill once, with tools that the skill really names."""
    listed = Counter()
    for row in re.findall(r"^\|.*\|$", readme, re.M):
        link = re.search(r"\[`([^`]+)`\]\(skills/([^/)]+)/SKILL\.md\)", row)
        if link:
            label, name = link[1], link[2]
            listed[name] += 1
            if label not in (name, f"skills/{name}/SKILL.md"):
                yield f"the link to {name} is labelled {label}"
            for tool in sorted(tools.keys() & CODE.findall(row)):
                if tool not in snake_names(skills.get(name, "")):
                    yield f"lists {tool} for {name}, but that skill never names it"
    for name in sorted(skills.keys() | listed.keys()):
        if name not in skills or listed[name] != 1:
            yield f"must list each directory in skills/ once: {name} is listed {listed[name]} times"
    if f"## Included Skills ({len(skills)})\n" not in readme:
        yield f"needs the heading: ## Included Skills ({len(skills)})"
    current = (str(len(contract["tools"])), contract["serverInfo"]["version"])
    for stated in re.findall(r"\((\d+) tools, v([\d.]+)\)", readme):
        if stated != current:
            yield "says ({} tools, v{}), but the contract has ({} tools, v{})".format(*stated, *current)


def validate(root, contract):
    """Return every problem as a `path: message` line."""
    tools = signatures(contract)
    problems = []

    def report(path, messages):
        where = path.relative_to(root).as_posix()
        problems.extend(f"{where}: {message}" for message in messages if message)

    skills = {}
    for folder in sorted(path for path in (root / "skills").iterdir() if path.is_dir()):
        path = folder / "SKILL.md"
        skills[folder.name] = ""
        if path.name not in os.listdir(folder):
            report(path, ["does not exist"])
            continue
        try:
            text = skills[folder.name] = path.read_text(encoding="utf-8")
            fields, body = frontmatter(text)
        except ValueError as error:
            report(path, [str(error)])
            continue
        report(path, frontmatter_problems(fields, folder.name))
        report(path, unknown_names(text, tools))
        report(path, argument_problems(body, tools))
        report(path, call_problems(body, tools))
        for page in sorted(folder.rglob("*.md")):
            report(page, link_problems(page.read_text(encoding="utf-8"), page.parent, folder))

    path = root / "README.md"
    readme = path.read_text(encoding="utf-8")
    report(path, link_problems(readme, root, root))
    report(path, unknown_names(readme, tools))
    report(path, index_problems(readme, skills, tools, contract))
    return problems


def main():
    problems = validate(ROOT, json.loads(CONTRACT.read_text(encoding="utf-8")))
    print("\n".join(problems) or "All skills match the specification, the MCP contract and the README.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
