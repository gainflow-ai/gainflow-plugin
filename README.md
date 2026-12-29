<p align="center">
  <img src="assets/logo.png" alt="Gainflow" width="96" height="96">
</p>

# Gainflow for Claude, ChatGPT, Antigravity, OpenCode, DeepSeek Harness, Pi, Gemini CLI and Grok Build

[![Listed on Best MCP](https://bestmcp.it/badge/listed.svg?theme=mono)](https://bestmcp.it/web-scraping/gainflow/)

Live web data for your coding agent. [Gainflow](https://gainflow.ai) reads public web pages, PDFs and YouTube videos (with full spoken transcripts and timestamps at 1 credit) as they are right now and returns clean Markdown or JSON, including pages that need a full browser. It also searches the web, maps and crawls sites, returns brand kits with KYB audits, and watches pages for changes.

This repository is the Gainflow plugin for Claude and Claude Code, ChatGPT and Codex, and [Grok Build](https://docs.gainflow.ai/integrations/grok-build), and the Gainflow extension for [Gemini CLI](https://geminicli.com). Each connects your agent to the hosted Gainflow MCP server at `https://mcp.gainflow.ai/mcp` and teaches it when to use each tool.

## Install

### Claude Code

```bash
/plugin install gainflow --marketplace gainflow-ai/gainflow-plugin
```

Run `/mcp` to sign in to Gainflow in your browser. The skills then load when your request fits, or by name, for example `/gainflow:get-started` or `/gainflow:price-comparison`.

### Claude

Add the [Gainflow connector](https://claude.ai/directory/gainflow) from the Claude directory and sign in.

### Gemini CLI

```bash
gemini extensions install https://github.com/gainflow-ai/gainflow-plugin
```

Start `gemini`. The first Gainflow tool call opens your browser to sign in; you can also run `/mcp auth gainflow`. Update later with `gemini extensions update gainflow`.

### Grok Build

Load the plugin from this repository:

```bash
git clone https://github.com/gainflow-ai/gainflow-plugin ~/.cursor/plugins/local/gainflow
```

Then run **Developer: Reload Window** and open **Customize** to check that the Gainflow MCP server, skill, rule and commands are there. Grok Build asks you to sign in the first time it calls a Gainflow tool.

### ChatGPT and Codex

Install [Gainflow from the plugin directory](https://chatgpt.com/plugins/plugin_asdk_app_6b167d26d7208191b0f874724f448086). After installing, run the setup the app offers: it starts the `get-started` skill, which checks the connection and gets you a first result. Later, type `@Gainflow` at the start of a message.

The package OpenAI reviews is built from `chatgpt/` and `assets/`. It has its own skills in `chatgpt/skills/` and its own version number:

```bash
python3 scripts/build-chatgpt-plugin.py
```

It writes `dist/gainflow-chatgpt-plugin.zip`, uploaded as a new version at [platform.openai.com/plugins](https://platform.openai.com/plugins).

### Antigravity

```bash
agy plugin install https://github.com/gainflow-ai/gainflow-plugin
```

Antigravity opens your browser to sign in the first time it uses a Gainflow tool.

### OpenCode

```bash
opencode plugin add opencode-gainflow@latest
opencode mcp auth gainflow
```

The package lives in [`opencode/`](opencode), with setup for OpenCode 1 and for CI.

### DeepSeek Harness

```bash
dsh plugin --profile web add dsh-plugin-gainflow
```

Start `dsh web`, open **Plugins → Gainflow** and press **Connect Gainflow**. The package lives in [`dsh/`](dsh).

### Pi

```bash
pi install npm:pi-gainflow
```

Start `pi` and run `/mcp login gainflow`. The package lives in [`pi/`](pi).

### GitHub Copilot CLI

```bash
copilot plugin install gainflow-ai/gainflow-plugin:copilot
```

One skill: restyle a repository to a company's brand with the design tokens it already has, then check the changed lines. Details in [copilot/README.md](copilot/README.md).

### T3 Code

Open **Settings → Tools** and add an MCP server with this URL, or paste it into `mcpServers` in `~/.t3/userdata/settings.json`:

```json
{
  "mcpServers": {
    "gainflow": { "url": "https://mcp.gainflow.ai/mcp" }
  }
}
```

The first session that uses Gainflow shows a **Sign in** button.

### Terminal CLI (no key needed to try)

Try a single page or web search from any terminal or shell coding agent without signing up:

```bash
npx -y gainflow-cli@latest scrape https://gainflow.ai/pricing --keyless
npx -y gainflow-cli@latest search "web scraping api" --limit 3 --keyless
```

Install globally (`npm i -g gainflow-cli`) and run `gainflow login` for 1,000 free credits every month and full commands (`crawl`, `batch`, `map`, `brand`, `monitor`). For keyless MCP testing (`scrape_url` and `search_web`), point any Streamable HTTP MCP client at `https://mcp.gainflow.ai/mcp/trial`.

### Other apps

Any client that supports remote MCP servers over HTTP: see [Connect AI apps](https://docs.gainflow.ai/connect-ai-apps).

## Sign in

Sign in with your Gainflow account in the browser window that opens (Google, GitHub or email). New accounts get 1,000 free credits every month; plans start at $19 a month on [gainflow.ai/pricing](https://gainflow.ai/pricing).

Where there is no browser, such as CI, use an API key from [app.gainflow.ai/api-keys](https://app.gainflow.ai/api-keys) instead. In Gemini CLI:

```bash
gemini mcp add --scope user --transport http gainflow https://mcp.gainflow.ai/mcp \
  --header "Authorization: Bearer $GAINFLOW_API_KEY"
```

A server in your own settings takes precedence over the one from the extension. Keep the key in an environment variable and never commit it.

## What's inside

| Part | Gemini CLI | Grok Build | What it does |
| --- | --- | --- | --- |
| MCP server `gainflow` | `gemini-extension.json` | `mcp.json` | 24 tools including `scrape_url`, `search_web`, `map_site`, `lookup_brand`, `list_destinations`, `export_batch`, monitors, crawls, batches and credits |
| Context | `GEMINI.md` | `rules/gainflow.mdc` | Which tool to pick for which job |
| Skill `gainflow` | `skills/gainflow` | `skills/gainflow` | The REST API and SDKs, for when you write code against Gainflow |
| Skill `get-started` | `skills/get-started` | `skills/get-started` | Setup: checks the connection, asks what you need once, delivers a first result |
| Skills `price-comparison`, `brand-kit`, `company-brief`, `kyb-review`, `merchant-codes`, `watch-page` | `skills/` | `skills/` | Live pricing tables, brand kits with DESIGN.md, company briefs, KYB reviews, MCC and NAICS codes, and page-change alerts |
| Commands | `/gainflow:read-page`, `/gainflow:search-web`, `/gainflow:brand-kit`, `/gainflow:classify-merchant`, `/gainflow:watch-page` | `/read-page`, `/search-web`, `/brand-kit`, `/classify-merchant`, `/watch-page` | Ready prompts for the most common jobs |

The `gainflow` skill is a copy of [gainflow.ai/skill.md](https://gainflow.ai/skill.md).

## Try it

> Use Gainflow to get the logo files, brand colors and fonts from gainflow.ai.

> Use Gainflow to turn the design system of gainflow.ai into a DESIGN.md for my coding agent.

> Use Gainflow for a KYB review of gainflow.ai. Show company details, policies, risks and missing evidence.

Run `/gainflow:classify-merchant gainflow.ai` in Claude Code or Gemini CLI, or `/classify-merchant gainflow.ai` in Grok Build. Replace the sample with a public company domain. You get suggested MCC and NAICS 2022 codes and a quote to review.

> Use Gainflow to preview a daily price alert for https://gainflow.ai/pricing. Show prices and estimated credits without saving.

> Read https://gainflow.ai/pricing and list every plan with its monthly price and credits.

> /gainflow:brand-kit gainflow.ai

> Map docs.gainflow.ai and list the pages about monitors.

> Which Slack channels can receive my Gainflow alerts? List the connected channels without creating a monitor.

> Watch https://gainflow.ai/pricing daily and alert me when the Starter plan price changes (preview first).

Before you put the output in a project, [inspect the brand kit](https://gainflow.ai/tools/brand-lookup) or [preview a DESIGN.md file](https://gainflow.ai/tools/design-md-generator). The [DESIGN.md guide](https://docs.gainflow.ai/guides/website-to-design-md) shows which tokens to review before passing them to a coding agent.

For merchant checks, [try the MCC and NAICS lookup](https://gainflow.ai/tools/mcc-naics-lookup) and [review the evidence behind the suggested codes](https://docs.gainflow.ai/guides/website-kyb-api).

## Costs

Tool calls that read the web, look up a brand or run a monitor check cost credits; balance, usage and the plan cost nothing. Ask your agent for your balance or open [app.gainflow.ai](https://app.gainflow.ai). Every price is on [Credits](https://docs.gainflow.ai/credits).

## Links

- Docs: [docs.gainflow.ai](https://docs.gainflow.ai)
- MCP tools and prices: [docs.gainflow.ai/mcp-tools](https://docs.gainflow.ai/mcp-tools)
- Gemini CLI guide: [docs.gainflow.ai/integrations/gemini-cli](https://docs.gainflow.ai/integrations/gemini-cli)
- Grok Build guide: [docs.gainflow.ai/integrations/grok-build](https://docs.gainflow.ai/integrations/grok-build)
- Support: [hello@gainflow.ai](mailto:hello@gainflow.ai)

## License

[MIT](LICENSE)
