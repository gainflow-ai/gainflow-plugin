# Gainflow for Claude

Live web data in Claude and Claude Code. [Gainflow](https://gainflow.ai) reads public web pages and PDFs as they are right now and returns clean text or tables. Ask what competitors charge today, get a brief on a company before a call, pull a brand's logo, colors, fonts and DESIGN.md, search the web, crawl sites or watch a page for changes.

## Install

In Claude, add the Gainflow plugin from the directory and connect Gainflow under **Connectors** on the plugin's page. In Claude Code:

```bash
/plugin install gainflow --marketplace gainflow-ai/gainflow-plugin
```

Then run `/mcp` and sign in with your Gainflow account in the browser (Google, GitHub or email). No API key to paste. New accounts get 1,000 free credits every month; plans are on [gainflow.ai/pricing](https://gainflow.ai/pricing).

## What's inside

- The hosted Gainflow MCP server, `https://mcp.gainflow.ai/mcp`.
- Skills: `get-started` (ready prompts and a first useful result), `price-comparison`, `brand-kit`, `company-brief` and `watch-page` (page-change alerts with live preview).
- Commands: `/gainflow:read-page`, `/gainflow:search-web`, `/gainflow:brand-kit`, `/gainflow:watch-page`.

Docs: [docs.gainflow.ai](https://docs.gainflow.ai). Privacy: [gainflow.ai/privacy](https://gainflow.ai/privacy). Support: [docs.gainflow.ai/support](https://docs.gainflow.ai/support).

Source: [gainflow-ai/gainflow-plugin](https://github.com/gainflow-ai/gainflow-plugin). This folder is built by `scripts/build-claude-plugin.py`; edit the files outside it.
