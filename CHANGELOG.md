# Changelog

## 1.1.0 (2026-12-12)

- New `get-started` skill: checks the connection, asks what the user needs at most once, delivers one real first result and says how to call Gainflow next time.
- ChatGPT and Codex package in `chatgpt/` (Agent Plugins layout): the hosted MCP server, both skills, three starter prompts and `get-started` as the setup skill. `scripts/build-chatgpt-plugin.py` zips it for upload.

## 1.0.1 (2026-12-11)

- The `gainflow` skill is now version 2.0 from https://gainflow.ai/skill.md: a task table, getting an API key, credits and budgets, errors and retries, and a checklist for the end of a task.

## 1.0.0 (2026-12-11)

- Gemini CLI extension: the hosted Gainflow MCP server over HTTP with OAuth sign-in, `GEMINI.md` context, the `gainflow` skill and four commands (`/gainflow:read-page`, `/gainflow:search-web`, `/gainflow:brand-kit`, `/gainflow:watch-page`).
- Grok Build plugin: the same MCP server in `mcp.json`, the `gainflow` skill, the `gainflow` rule and four commands.
