#!/usr/bin/env python3
"""Builds dist/gainflow-chatgpt-plugin.zip: the package to upload at
https://platform.openai.com/plugins for the Gainflow plugin in ChatGPT and Codex.

The package is the Agent Plugins layout OpenAI documents
(https://developers.openai.com/plugins/build/plugins): plugin.json, mcp.json and
.app.json from chatgpt/, plus this repository's skills/ and the logo.
"""

import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "gainflow-chatgpt-plugin.zip"

files: list[tuple[pathlib.Path, str]] = [
    (ROOT / "chatgpt/plugin.json", "plugin.json"),
    (ROOT / "chatgpt/mcp.json", "mcp.json"),
    (ROOT / "chatgpt/.app.json", ".app.json"),
    (ROOT / "assets/logo.png", "assets/logo.png"),
]
for path in sorted((ROOT / "skills").rglob("*")):
    if path.is_file():
        files.append((path, str(path.relative_to(ROOT))))

OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as archive:
    for source, name in files:
        archive.write(source, name)

print(f"{OUT.relative_to(ROOT)}: {len(files)} files, {OUT.stat().st_size} bytes")
for _, name in files:
    print(f"  {name}")
