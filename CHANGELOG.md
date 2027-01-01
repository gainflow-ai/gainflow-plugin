# Changelog

## Unreleased

- A brand lookup costs 5 credits with the KYB audit included; AI brand context (`include=context`) adds 5. `skills/gainflow/SKILL.md` and the `kyb-review` and `merchant-codes` skills say so. `claude/` is 1.2.11; `opencode/`, `dsh/` and `pi/` are 1.0.3. The versions before them (1.2.10 and 1.0.2, both of January 1, 2027) said 10 credits for every lookup.
- Synced `skills/gainflow/SKILL.md` to v2.6 with YouTube video transcripts (1 credit, original language, manual-over-auto, language selection, timestamps, structured `formats: ["transcript"]`), and updated connector skills & commands (`chatgpt/skills/scrape`, `commands/read-page`, `rules/gainflow.mdc`, `GEMINI.md`, `claude/` 1.2.9, `chatgpt/` 1.3.4, `opencode/` 1.0.1, `dsh/` 1.0.1, `pi/` 1.0.1) so agents know `scrape_url` reads YouTube transcripts.
- Synced `skills/gainflow/SKILL.md` to v2.5 (`gainflow-cli`, keyless trial, `/mcp/trial`, `timeout_ms` up to 120s, `return_partial`, `search` `limit` up to 100 and `from`/`to` dates) and documented `gainflow-cli` + `/mcp/trial` in `README.md`.
- ChatGPT package: `chatgpt/` now holds version 1.3.3, the one in OpenAI's directory, with its own skills in `chatgpt/skills/` (company-check, get-started, logo-and-design, monitor, scrape, search) and its own version number. No skill in it may ask to save Gainflow as the default.
- DeepSeek Harness plugin `dsh-plugin-gainflow` in `dsh/`: the MCP server with a sign-in card on the Plugins page, and the skills.
- Pi package `pi-gainflow` in `pi/`: the MCP server and the skills.
- GitHub Copilot plugin `gainflow-brand-to-code` in `copilot/`: maps a company's brand onto the design tokens a repository already has and checks the changed lines.

## 1.2.8 (2026-12-22)

- Antigravity plugin: `.antigravity-plugin/plugin.json` and `mcp_config.json`, with the shared `skills/`.
- OpenCode plugin `opencode-gainflow` in `opencode/`: adds the MCP server and the skills in one command, on OpenCode 1 and 2.
- README: T3 Code setup. The texts for Claude, Gemini CLI and OpenCode say that the 1,000 free credits come every month.
- README: installs only from the places that carry the plugin today.

## 1.2.6 (2026-12-20)

- Lead with a logo and brand kit, a DESIGN.md design system and a KYB website review. Keep merchant codes as a separate task.

## 1.2.5 (2026-12-20)

- Added a merchant classification skill and command with website evidence and missing-data guidance.
- Added first tasks that work with a sample URL or the user's own public page. Price alerts start as previews.

## 1.2.4 (2026-12-18)

- Added the `watch-page` skill with a worked, always-reachable alert example (`https://gainflow.ai/pricing`, `"Alert when the Starter plan price changes"`, daily check, preview-first with `create_monitor` and `dry_run: true`).
- Updated ChatGPT's third starter prompt (`chatgpt/plugin.json`), `get-started`, `watch-page` commands, `rules/gainflow.mdc`, `GEMINI.md` and `skills/gainflow/SKILL.md` to use Monitor API v3 (`create_monitor` with `dry_run: true` preview and live `observed` values) instead of the removed `preview_monitor_page` tool.
- Updated tool count in `README.md` to 22 tools.

## 1.2.3 (2026-12-16)

- Claude plugin: its own `get-started` skill (`claude-src/skills/`) opens with four prompts the user can send, works only from the current conversation and saves no preference.
- The Claude copies of `brand-kit` and `price-comparison` take company names from the request or the conversation only.
- The developer skill `gainflow` (REST API, SDKs, API keys) is no longer in the Claude plugin, which works through the MCP server's tools. `build-claude-plugin.py` fails when such content comes back.

## 1.2.2 (2026-12-12)

- The Claude copy of the `gainflow` skill leaves out browser actions (clicks, scrolling, typing): the Claude directory's policy refused 1.2.1 as "a page service that signs in, clicks or types", and the Claude profile of the MCP server has no `actions` argument either. `build-claude-plugin.py` fails if a skill names them again.

## 1.2.1 (2026-12-12)

- The Claude plugin lives in `claude/`, built by `scripts/build-claude-plugin.py` from `claude-src/`, `skills/` and the Markdown commands: Anthropic's directory accepts only Markdown, JSON and images in a plugin folder, so the repository root (scripts, workflows, Gemini commands) cannot be submitted. API key examples there use `<your-api-key>`. The marketplace entry points to `./claude`; `validate.py` fails when `claude/` is out of date.

## 1.2.0 (2026-12-12)

- Claude and Claude Code plugin: `.claude-plugin/plugin.json`, `marketplace.json` and `.mcp.json` with the hosted MCP server, so the same skills (`get-started`, `price-comparison`, `brand-kit`, `company-brief`, `gainflow`) load in Claude. Install line in the README.

## 1.1.1 (2026-12-12)

- ChatGPT package: no `.app.json` (OpenAI refuses packages that reference an app; the MCP server URL is enough) and a subtitle of 30 characters or fewer, both from the review portal's findings.
- Skills ask for standard Markdown tables (`| --- |` separators): in a ChatGPT test the model wrote the separator with long dashes and the table showed as raw text.
- `get-started` opens with the choice of starts instead of a balance check: one round trip less before the first result.
- `get-started` builds its starts from the user's own recurring work (app memory, recent chats when the app offers them, the current project), spreads them across that work and does not repeat a start from an earlier setup. Starter prompts ask for results based on the user's own chats and work.
- Shorter ChatGPT listing: a three-sentence description, six capabilities and starter prompts of a few words, as Exa, Tavily and Firecrawl list theirs.

## 1.1.0 (2026-12-12)

- New `get-started` skill: checks the connection, offers starts that fit the user (a competitor's live pricing as a table, their brand as a DESIGN.md, a company brief before a call, a page or PDF as a table, current docs, a merchant check), delivers one real result and says how to call Gainflow next time. It never starts a monitor, a crawl or a batch during setup and asks before saving a preference.
- Three job skills: `price-comparison`, `brand-kit` and `company-brief`.
- ChatGPT and Codex package in `chatgpt/` (Agent Plugins layout): the hosted MCP server, the skills, three starter prompts and `get-started` as the setup skill. `scripts/build-chatgpt-plugin.py` zips it for upload.
- Tested with GPT-6.2 and Claude Sonnet 5.5 against the live Gainflow tools in six first-run scenarios before release.

## 1.0.1 (2026-12-11)

- The `gainflow` skill is now version 2.0 from https://gainflow.ai/skill.md: a task table, getting an API key, credits and budgets, errors and retries, and a checklist for the end of a task.

## 1.0.0 (2026-12-11)

- Gemini CLI extension: the hosted Gainflow MCP server over HTTP with OAuth sign-in, `GEMINI.md` context, the `gainflow` skill and four commands (`/gainflow:read-page`, `/gainflow:search-web`, `/gainflow:brand-kit`, `/gainflow:watch-page`).
- Grok Build plugin: the same MCP server in `mcp.json`, the `gainflow` skill, the `gainflow` rule and four commands.
