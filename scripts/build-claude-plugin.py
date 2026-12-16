#!/usr/bin/env python3
"""Builds claude/: the Gainflow plugin that Anthropic's Claude directory reads.

The directory accepts only Markdown, JSON and images in a plugin folder, so the plugin lives in its own
subfolder, without this repository's scripts, workflows and Gemini files. It holds the manifest and MCP
config from claude-src/, this repository's job skills and Markdown commands, the icon, README and license.
claude-src/skills/ replaces a skill of the same name. The developer skill `gainflow` (REST, SDKs, API keys)
stays out: in Claude the plugin works through the MCP server's own tools.

Run: python3 scripts/build-claude-plugin.py          (writes claude/)
     python3 scripts/build-claude-plugin.py --check  (fails when claude/ is out of date)
"""

import pathlib
import re
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "claude"
# The directory refuses plugins that read a credential from the user's machine; the docs show a placeholder.
REPLACE = {"$GAINFLOW_API_KEY": "<your-api-key>"}
# The directory's policy refuses a page service that clicks or types on sites, and the Claude profile of
# the MCP server has no `actions` argument: leave browser actions out of the Claude copy of the skills.
LINE_REPLACE = [
    (re.compile(r"^\| A page that needs clicks, scrolling, typing or a wait\s*\|(.*)$", re.M),
     "| A page that needs a full browser or a wait | `render_js: true`, `wait_for_selector`, `wait_for_ms` | `scrape_url` | `/features/scrape` |"),
    (re.compile(r"CSS `parse`, selectors, actions, screenshots"), "CSS `parse`, selectors, screenshots"),
    (re.compile(r"from the request, the conversation or memory\."), "from the request or this conversation."),
    (re.compile(r"and the conversation or memory names them"), "and named them earlier in this conversation"),
]
SKIP_SKILLS = {"gainflow"}
# Anthropic Software Directory Policy 1.G and 2.F: no reading of Claude's memory or chat history, no change
# to its behavior across sessions, no instructions pulled from elsewhere; nor packages or keys to set up.
POLICY = re.compile(
    r"(?<!not )(?<!never )(?<!not from )(?<!never from )\bmemory\b|chat history|recent (?:chats|conversations)|"
    r"as (?:their|the) default|save that preference|llms\.txt|openapi|\bnpx\b|npm install|pip install|GAINFLOW_API_KEY",
    re.I,
)


def write(target: pathlib.Path) -> None:
    src = ROOT / "claude-src"
    (target / ".claude-plugin").mkdir(parents=True)
    shutil.copy(src / "plugin.json", target / ".claude-plugin/plugin.json")
    shutil.copy(ROOT / "assets/logo.png", target / ".claude-plugin/icon.png")
    shutil.copy(src / "mcp.json", target / ".mcp.json")
    shutil.copy(src / "README.md", target / "README.md")
    shutil.copy(ROOT / "LICENSE", target / "LICENSE")
    for path in sorted((ROOT / "skills").rglob("*")):
        if path.is_file() and path.relative_to(ROOT / "skills").parts[0] not in SKIP_SKILLS:
            own = src / path.relative_to(ROOT)
            dest = target / path.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            text = (own if own.is_file() else path).read_text()
            for old, new in REPLACE.items():
                text = text.replace(old, new)
            for pattern, new in LINE_REPLACE:
                text = pattern.sub(new, text)
            dest.write_text(text)
    (target / "commands").mkdir()
    leftover = [p for p in (target / "skills").rglob("*.md") if re.search(r"\bactions\b|clicks|typing", p.read_text())]
    if leftover:
        sys.exit(f"browser actions still named in {leftover}: update LINE_REPLACE")
    for path in sorted((ROOT / "commands").glob("*.md")):
        shutil.copy(path, target / "commands" / path.name)
    for path in [*(target / "skills").rglob("*.md"), *(target / "commands").glob("*.md")]:
        if found := POLICY.search(path.read_text()):
            sys.exit(f"{path.relative_to(target)}: the Claude directory refuses {found.group(0)!r}")


def files(folder: pathlib.Path) -> dict[str, bytes]:
    return {str(p.relative_to(folder)): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


if "--check" in sys.argv:
    with tempfile.TemporaryDirectory() as tmp:
        fresh = pathlib.Path(tmp) / "claude"
        write(fresh)
        if not OUT.exists() or files(fresh) != files(OUT):
            sys.exit("claude/ is out of date: run python3 scripts/build-claude-plugin.py")
    print("ok: claude/ is up to date")
else:
    shutil.rmtree(OUT, ignore_errors=True)
    write(OUT)
    print(f"claude/: {len(files(OUT))} files")
