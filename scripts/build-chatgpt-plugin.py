#!/usr/bin/env python3
"""Builds dist/gainflow-chatgpt-plugin.zip: the package to upload at
https://platform.openai.com/plugins for the Gainflow plugin in ChatGPT and Codex.

The package is the Agent Plugins layout OpenAI documents
(https://developers.openai.com/plugins/build/plugins): plugin.json, mcp.json and skills/ from chatgpt/, plus the logo.
The skills are ChatGPT's own set, named by what the product does. The other plugins use the skills/ in the root.
OpenAI adds .app.json and the "apps" key itself when it publishes a version: they stay out of the package.

Run: python3 scripts/build-chatgpt-plugin.py          (writes the ZIP)
     python3 scripts/build-chatgpt-plugin.py --check  (only checks what would go into it)
"""

import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "gainflow-chatgpt-plugin.zip"
# OpenAI's plugin guidelines, 3.4: a plugin must not steer which tools the model picks, so no skill here
# may ask to save Gainflow as the default.
POLICY = re.compile(r"\bas (?:their|your|the) default\b|save that preference", re.I)

files: list[tuple[pathlib.Path, str]] = [
    (ROOT / "chatgpt/plugin.json", "plugin.json"),
    (ROOT / "chatgpt/mcp.json", "mcp.json"),
    (ROOT / "assets/logo.png", "assets/logo.png"),
]
for path in sorted((ROOT / "chatgpt/skills").rglob("*")):
    if path.is_file():
        files.append((path, str(path.relative_to(ROOT / "chatgpt"))))

contents: list[tuple[str, bytes]] = []
for source, name in files:
    data = source.read_bytes()
    if name.endswith((".md", ".json")) and (found := POLICY.search(data.decode())):
        sys.exit(f"{name}: the ChatGPT package must not contain {found.group(0)!r}")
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
