"""Compare the tables and sentences in the docs with the source files."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
SOURCE = (ROOT / "__init__.py").read_text(encoding="utf-8")
TREE = ast.parse(SOURCE)
errors = []


def check(ok, text):
    if not ok:
        errors.append(text)


def rows(page, *header):
    """Rows of each table of `page` whose first header cells are `header`."""
    out, inside = [], False
    for line in page.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif cells[:len(header)] == list(header):
            inside = True
        elif inside and not set(cells[0]) <= set(":- "):
            out.append(cells)
    return out


def expand(pattern):
    """All strings of one intent line with [optional] and (a|b) groups."""
    def parse(i, end):
        options, current = [], [""]
        while i < len(pattern) and pattern[i] not in end:
            char = pattern[i]
            if char in "([":
                group, i = parse(i + 1, ")" if char == "(" else "]")
                if char == "[":
                    group = group + [""]
                current = [a + b for a in current for b in group]
            elif char == "|":
                options += current
                current = [""]
            else:
                current = [a + char for a in current]
            i += 1
        return options + current, i
    return parse(0, "")[0]


def intent_lines(lang):
    path = ROOT / "locale" / lang / "intents" / "start_recording.intent"
    return [l for l in path.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]


def matches(sentence, lang):
    wanted = " ".join(sentence.split())
    for line in intent_lines(lang):
        for text in expand(line):
            regex = re.escape(" ".join(text.split())).replace(re.escape("{name}"), "(.+)")
            if re.fullmatch(regex, wanted):
                return True
    return False


# settings keys and defaults
settings = {}
for node in ast.walk(TREE):
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and node.func.attr == "get" and isinstance(node.func.value, ast.Attribute)
            and node.func.value.attr == "settings"):
        settings[node.args[0].value] = node.args[1].value
for page in (ROOT / "README.md", ROOT / "docs" / "recording.md"):
    table = {r[0].strip("`"): r[1].strip("`") for r in rows(page, "Key", "Default")}
    check(table == {k: str(v) for k, v in settings.items()},
          f"{page.name}: settings {table} != source {settings}")

# skill id and settings path
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
skill_id = next(iter(project["entry-points"]["ovos.plugin.skill"]))
for page in PAGES:
    text = page.read_text(encoding="utf-8")
    for found in re.findall(r"ovos-skill-audio-recording\.[a-z]+", text):
        check(found == skill_id, f"{page.name}: skill id {found} != {skill_id}")
    for found in re.findall(r"uv pip install (?:--\S+ )*(\S+)", text):
        check(found == project["name"], f"{page.name}: package {found}")

# intent file name
intents = [d.args[0].value for f in ast.walk(TREE) if isinstance(f, ast.FunctionDef)
           for d in f.decorator_list
           if isinstance(d, ast.Call) and getattr(d.func, "id", "") == "intent_handler"]
voice = (ROOT / "docs" / "voice-commands.md").read_text(encoding="utf-8")
named = set(re.findall(r"`([a-z_]+\.intent)`", voice))
check(named == set(intents), f"intents {named} != {intents}")

# en-US sentences
sentences = [(page, r[0].strip('"'))
             for page, head in ((ROOT / "README.md", "You say"),
                                (ROOT / "docs" / "voice-commands.md", "Sentence"))
             for r in rows(page, head)]
for page, sentence in sentences:
    check(matches(sentence, "en-US"), f"{page.name}: no en-US line gives '{sentence}'")

# sentences in other languages
readme = (ROOT / "README.md").read_text(encoding="utf-8")
others = re.findall(r'`([a-z]{2,3}(?:-[A-Z]{2})?)`: "([^"]+)"', readme)
for _, tag, cell in rows(ROOT / "docs" / "voice-commands.md", "Language", "Tag"):
    tag = tag.strip("`")
    if cell == "not supported":
        check(not (ROOT / "locale" / tag).is_dir(), f"voice-commands.md: {tag} has a locale folder")
    else:
        others.append((tag, cell.strip('"')))
for lang, sentence in others:
    check((ROOT / "locale" / lang).is_dir() and matches(sentence, lang),
          f"no {lang} line gives '{sentence}'")

# excluded title words
words = [l for l in (ROOT / "locale/en-US/intents/name.blacklist")
         .read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
listed = re.search(r"words that are not titles:\n(.+)\.\n", voice)
listed = re.findall(r"`([^`]+)`", listed.group(1)) if listed else []
check(listed == words, f"excluded words {listed} != {words}")

# bus messages
sent, read = set(), set()
for node in ast.walk(TREE):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
        if node.func.attr == "add_event":
            read.add(node.args[0].value)
        elif node.func.attr == "forward":
            sent.add(node.args[0].value)
    elif isinstance(node, ast.Call) and getattr(node.func, "id", "") == "Message":
        sent.add(node.args[0].value)
bus = ROOT / "docs" / "bus-messages.md"
doc_sent = {r[0].strip("`") for r in rows(bus, "Message", "Data")}
doc_read = {r[0].strip("`") for r in rows(bus, "Message", "Effect")}
check(doc_sent == sent, f"sent {doc_sent} != {sent}")
check(doc_read == read, f"read {doc_read} != {read}")

print(json.dumps({"settings": settings, "skill_id": skill_id, "intents": intents,
                  "sentences": len(sentences) + len(others), "excluded": words,
                  "sent": sorted(sent), "read": sorted(read)}, ensure_ascii=False))
for error in errors:
    print("FAIL", error)
sys.exit(1 if errors else 0)
