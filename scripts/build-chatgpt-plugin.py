#!/usr/bin/env python3
"""Builds dist/gainflow-chatgpt-plugin.zip: the package to upload at
https://platform.openai.com/plugins for the Gainflow plugin in ChatGPT and Codex.

The package is the Agent Plugins layout OpenAI documents
(https://developers.openai.com/plugins/build/plugins): plugin.json and mcp.json from chatgpt/, plus this repository's skills/ and the logo.

Run: python3 scripts/build-chatgpt-plugin.py          (writes the ZIP)
     python3 scripts/build-chatgpt-plugin.py --check  (only checks what would go into it)
"""

import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "gainflow-chatgpt-plugin.zip"
# OpenAI's plugin guidelines, 3.4: a plugin must not steer which tools the model picks. The shared
# get-started skill ends by asking whether to save Gainflow as the default: leave that out here.
GET_STARTED = "skills/get-started/SKILL.md"
LINE_REPLACE = [
    (re.compile(r"^- \*\*One question:\*\* whether to remember Gainflow as their default.*\n", re.M), ""),
    (re.compile(r"close with three short parts:"), "close with two short parts:"),
]
POLICY = re.compile(r"\bas (?:their|your|the) default\b|save that preference", re.I)

files: list[tuple[pathlib.Path, str]] = [
    (ROOT / "chatgpt/plugin.json", "plugin.json"),
    (ROOT / "chatgpt/mcp.json", "mcp.json"),
    (ROOT / "assets/logo.png", "assets/logo.png"),
]
for path in sorted((ROOT / "skills").rglob("*")):
    if path.is_file():
        files.append((path, str(path.relative_to(ROOT))))

contents: list[tuple[str, bytes]] = []
for source, name in files:
    data = source.read_bytes()
    if name.endswith((".md", ".json")):
        text = data.decode()
        if name == GET_STARTED:
            for pattern, new in LINE_REPLACE:
                text, count = pattern.subn(new, text)
                if count != 1:
                    sys.exit(f"{name}: {pattern.pattern!r} matched {count} times, update LINE_REPLACE")
        if found := POLICY.search(text):
            sys.exit(f"{name}: the ChatGPT package must not contain {found.group(0)!r}")
        data = text.encode()
    contents.append((name, data))

if "--check" in sys.argv:
    print(f"ok: {len(contents)} files fit the ChatGPT package")
    sys.exit()

OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as archive:
    for name, data in contents:
        archive.writestr(name, data)

print(f"{OUT.relative_to(ROOT)}: {len(contents)} files, {OUT.stat().st_size} bytes")
for name, _ in contents:
    print(f"  {name}")
