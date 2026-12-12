#!/usr/bin/env python3
"""Builds claude/: the Gainflow plugin that Anthropic's Claude directory reads.

The directory accepts only Markdown, JSON and images in a plugin folder, so the plugin lives in its own
subfolder, without this repository's scripts, workflows and Gemini files. It holds the manifest and MCP
config from claude-src/, this repository's skills/ and Markdown commands, the icon, README and license.

Run: python3 scripts/build-claude-plugin.py          (writes claude/)
     python3 scripts/build-claude-plugin.py --check  (fails when claude/ is out of date)
"""

import pathlib
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "claude"
# The directory refuses plugins that read a credential from the user's machine; the docs show a placeholder.
REPLACE = {"$GAINFLOW_API_KEY": "<your-api-key>"}


def write(target: pathlib.Path) -> None:
    src = ROOT / "claude-src"
    (target / ".claude-plugin").mkdir(parents=True)
    shutil.copy(src / "plugin.json", target / ".claude-plugin/plugin.json")
    shutil.copy(ROOT / "assets/logo.png", target / ".claude-plugin/icon.png")
    shutil.copy(src / "mcp.json", target / ".mcp.json")
    shutil.copy(src / "README.md", target / "README.md")
    shutil.copy(ROOT / "LICENSE", target / "LICENSE")
    for path in sorted((ROOT / "skills").rglob("*")):
        if path.is_file():
            dest = target / path.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            text = path.read_text()
            for old, new in REPLACE.items():
                text = text.replace(old, new)
            dest.write_text(text)
    (target / "commands").mkdir()
    for path in sorted((ROOT / "commands").glob("*.md")):
        shutil.copy(path, target / "commands" / path.name)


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
