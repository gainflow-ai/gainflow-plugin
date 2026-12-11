"""Check the Gemini CLI extension and the Grok Build plugin before a push.

Run: python3 scripts/validate.py
"""

import json
import pathlib
import re
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MCP_URL = "https://mcp.gainflow.ai/mcp"
# Copy that leaves this repository must never claim to get past site protections.
BANNED = re.compile(
    r"bypass|circumvent|evade|unblock|get past|get around|bot wall|bot-protected|anti-bot|undetected|captcha|stealth",
    re.IGNORECASE,
)
DASHES = re.compile("[–—]")
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def load_json(path: str) -> dict:
    try:
        return json.loads((ROOT / path).read_text())
    except (OSError, ValueError) as exc:
        fail(f"{path}: {exc}")
        return {}


def front_matter(path: pathlib.Path) -> dict[str, str]:
    text = path.read_text()
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        fail(f"{path.relative_to(ROOT)}: missing YAML front matter")
        return {}
    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


gemini = load_json("gemini-extension.json")
cursor = load_json(".cursor-plugin/plugin.json")
mcp = load_json("mcp.json")

if gemini.get("name") != "gainflow" or cursor.get("name") != "gainflow":
    fail("both manifests must be named gainflow")
if gemini.get("version") != cursor.get("version"):
    fail("gemini-extension.json and .cursor-plugin/plugin.json must share one version")
if gemini.get("mcpServers", {}).get("gainflow", {}).get("httpUrl") != MCP_URL:
    fail(f"gemini-extension.json: mcpServers.gainflow.httpUrl must be {MCP_URL}")
if mcp.get("mcpServers", {}).get("gainflow") != {"type": "http", "url": MCP_URL}:
    fail(f"mcp.json: mcpServers.gainflow must be an http server at {MCP_URL}")
if not (ROOT / gemini.get("contextFileName", "GEMINI.md")).is_file():
    fail("the Gemini context file is missing")
for key in ("logo", "skills", "rules", "commands", "mcpServers"):
    value = cursor.get(key, "")
    if ".." in value or value.startswith("/") or not (ROOT / value).exists():
        fail(f".cursor-plugin/plugin.json: {key} must be a relative path that exists")

skill = front_matter(ROOT / "skills/gainflow/SKILL.md")
if skill.get("name") != "gainflow" or not skill.get("description"):
    fail("skills/gainflow/SKILL.md needs name: gainflow and a description")
for path in sorted((ROOT / "rules").glob("*.mdc")):
    if "description" not in front_matter(path):
        fail(f"{path.relative_to(ROOT)}: missing description")

cursor_commands = {p.stem for p in (ROOT / "commands").glob("*.md")}
gemini_commands = {p.stem for p in (ROOT / "commands/gainflow").glob("*.toml")}
if cursor_commands != gemini_commands:
    fail(f"commands differ: Grok Build {sorted(cursor_commands)}, Gemini CLI {sorted(gemini_commands)}")
for name in sorted(cursor_commands):
    fields = front_matter(ROOT / "commands" / f"{name}.md")
    if fields.get("name") != name or not fields.get("description"):
        fail(f"commands/{name}.md: name must be {name} and a description is required")
for name in sorted(gemini_commands):
    path = ROOT / "commands/gainflow" / f"{name}.toml"
    data = tomllib.loads(path.read_text())
    if not data.get("description") or "{{args}}" not in data.get("prompt", ""):
        fail(f"{path.relative_to(ROOT)}: needs a description and a prompt with {{{{args}}}}")

# The skill is a verbatim copy of gainflow.ai/skill.md and is checked where it is written.
own_copy = [ROOT / "README.md", ROOT / "GEMINI.md", ROOT / "CHANGELOG.md", ROOT / "gemini-extension.json",
            ROOT / ".cursor-plugin/plugin.json", *(ROOT / "rules").glob("*.mdc"), *(ROOT / "commands").rglob("*.*")]
for path in own_copy:
    text = path.read_text()
    if BANNED.search(text):
        fail(f"{path.relative_to(ROOT)}: wording about getting past site protections ({BANNED.search(text).group(0)})")
    if DASHES.search(text):
        fail(f"{path.relative_to(ROOT)}: en or em dash")

if errors:
    print("\n".join(f"error: {e}" for e in errors))
    sys.exit(1)
print("ok: Gemini CLI extension and Grok Build plugin are valid")
