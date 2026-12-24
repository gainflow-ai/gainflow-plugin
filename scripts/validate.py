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

# The ChatGPT and Codex package (chatgpt/, zipped by scripts/build-chatgpt-plugin.py).
chatgpt = load_json("chatgpt/plugin.json")
openai = chatgpt.get("extensions", {}).get("com.openai", {})
interface = openai.get("interface", {})
if chatgpt.get("name") != "gainflow" or chatgpt.get("version") != gemini.get("version"):
    fail("chatgpt/plugin.json must be named gainflow and share the version of the other manifests")
onboarding = openai.get("onboardingSkill", "")
if not onboarding.startswith("./skills/") or not (ROOT / onboarding).exists():
    fail("chatgpt/plugin.json: onboardingSkill must point at a packaged skills/<name>/SKILL.md")
started = front_matter(ROOT / "skills/get-started/SKILL.md")
if started.get("name") != "get-started" or not started.get("description"):
    fail("skills/get-started/SKILL.md needs name: get-started and a description")
prompts = interface.get("defaultPrompt") or []
if not 1 <= len(prompts) <= 3 or not all("Gainflow" in prompt for prompt in prompts):
    fail("chatgpt/plugin.json: one to three starter prompts, each naming Gainflow")
for key in ("displayName", "shortDescription", "longDescription", "privacyPolicyURL", "termsOfServiceURL"):
    if not interface.get(key):
        fail(f"chatgpt/plugin.json: interface.{key} is required")
for key in ("logo", "composerIcon"):
    if not (ROOT / interface.get(key, "missing")).exists():
        fail(f"chatgpt/plugin.json: interface.{key} must be a file in this repository")
if (ROOT / "chatgpt/.app.json").exists() or "apps" in openai:
    fail("chatgpt/: OpenAI refuses packages with .app.json; declare the MCP server URL in mcp.json only")
if len(interface.get("shortDescription", "")) > 30:
    fail("chatgpt/plugin.json: shortDescription (the subtitle) must be 30 characters or fewer")
chatgpt_server = load_json("chatgpt/mcp.json").get("mcpServers", {}).get("gainflow", {})
if chatgpt_server.get("url") != MCP_URL:
    fail(f"chatgpt/mcp.json: mcpServers.gainflow.url must be {MCP_URL}")

# The Antigravity plugin: manifest, mcp_config.json and the shared skills/.
antigravity = load_json(".antigravity-plugin/plugin.json")
if antigravity.get("name") != "gainflow" or antigravity.get("version") != gemini.get("version"):
    fail(".antigravity-plugin/plugin.json must be named gainflow and share the version of the other manifests")
for key in ("displayName", "description", "author", "logo"):
    if not antigravity.get(key):
        fail(f".antigravity-plugin/plugin.json: {key} is required by the Marketplace")
if not (ROOT / antigravity.get("logo", "missing")).is_file():
    fail(".antigravity-plugin/plugin.json: logo must be a file in this repository")
if not 1 <= len(antigravity.get("suggestedPrompts", [])) <= 3:
    fail(".antigravity-plugin/plugin.json: one to three suggestedPrompts")
if load_json("mcp_config.json").get("mcpServers", {}).get("gainflow") != {"url": MCP_URL}:
    fail(f"mcp_config.json: mcpServers.gainflow must be a remote server at {MCP_URL}")

# The OpenCode package (opencode/, published to npm as opencode-gainflow).
if load_json("opencode/package.json").get("name") != "opencode-gainflow":
    fail("opencode/package.json must be named opencode-gainflow")
if f'"{MCP_URL}"' not in (ROOT / "opencode/index.ts").read_text():
    fail(f"opencode/index.ts must connect to {MCP_URL}")

# The DeepSeek Harness and Pi packages (dsh/ and pi/, published to npm).
for folder, package, source in (("dsh", "dsh-plugin-gainflow", "dsh/src/index.ts"), ("pi", "pi-gainflow", "pi/index.ts")):
    if load_json(f"{folder}/package.json").get("name") != package:
        fail(f"{folder}/package.json must be named {package}")
    if f'"{MCP_URL}"' not in (ROOT / source).read_text():
        fail(f"{source} must connect to {MCP_URL}")
if load_json("dsh/package.json").get("dsh", {}).get("bundle", {}).get("patch") != "./cordis.patch.yml":
    fail("dsh/package.json: dsh.bundle.patch must be ./cordis.patch.yml, or DeepSeek Harness does not load the plugin")
if "pi-package" not in load_json("pi/package.json").get("keywords", []):
    fail("pi/package.json: the keyword pi-package lists it on pi.dev/packages")

# The GitHub Copilot plugin (copilot/, listed from this folder by github/awesome-copilot).
copilot = load_json("copilot/plugin.json")
if copilot.get("name") != "gainflow-brand-to-code" or len(copilot.get("keywords", [])) > 10:
    fail("copilot/plugin.json must be named gainflow-brand-to-code and have at most 10 keywords")
if load_json("copilot/mcp.json") != load_json("chatgpt/mcp.json"):
    fail("copilot/mcp.json must match chatgpt/mcp.json, both are Agent Plugins server files")
if front_matter(ROOT / "copilot/skills/brand-to-code/SKILL.md").get("name") != "brand-to-code":
    fail("copilot/skills/brand-to-code/SKILL.md: name must be brand-to-code")

# The skill is a verbatim copy of gainflow.ai/skill.md and is checked where it is written.
own_copy = [ROOT / "README.md", ROOT / "GEMINI.md", ROOT / "CHANGELOG.md", ROOT / "gemini-extension.json",
            ROOT / ".cursor-plugin/plugin.json", *(ROOT / "rules").glob("*.mdc"), *(ROOT / "commands").rglob("*.*"),
            *(path for path in (ROOT / "skills").glob("*/SKILL.md") if path.parent.name != "gainflow"),
            ROOT / "chatgpt/plugin.json", ROOT / ".antigravity-plugin/plugin.json",
            ROOT / "opencode/README.md", ROOT / "opencode/package.json", ROOT / "opencode/index.ts",
            *(ROOT / "dsh").glob("*.*"), *(ROOT / "dsh/src").glob("*.ts"), *(ROOT / "dsh/locale").glob("*.json"),
            ROOT / "pi/README.md", ROOT / "pi/package.json", ROOT / "pi/index.ts",
            ROOT / "copilot/README.md", ROOT / "copilot/plugin.json", *(ROOT / "copilot/skills").rglob("*.*")]
for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
    fields = front_matter(path)
    if fields.get("name") != path.parent.name or not fields.get("description"):
        fail(f"{path.relative_to(ROOT)}: name must be {path.parent.name} and a description is required")
for path in own_copy:
    text = path.read_text()
    if BANNED.search(text):
        fail(f"{path.relative_to(ROOT)}: wording about getting past site protections ({BANNED.search(text).group(0)})")
    if DASHES.search(text):
        fail(f"{path.relative_to(ROOT)}: en or em dash")

import subprocess

for script in ("build-claude-plugin.py", "build-chatgpt-plugin.py"):
    built = subprocess.run([sys.executable, str(ROOT / "scripts" / script), "--check"], capture_output=True, text=True)
    if built.returncode:
        fail((built.stderr or built.stdout).strip())
for path in (p for p in (ROOT / "claude-src").rglob("*") if p.is_file()):
    if BANNED.search(path.read_text()):
        fail(f"{path.relative_to(ROOT)}: wording that claims to get past site protections")

if errors:
    print("\n".join(f"error: {e}" for e in errors))
    sys.exit(1)
print("ok: every plugin manifest is valid")
