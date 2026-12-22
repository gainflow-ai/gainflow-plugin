# Gainflow for OpenCode

Live web data for [OpenCode](https://opencode.ai). One plugin connects the [Gainflow](https://gainflow.ai) MCP server and adds the skills that tell your agent when to use it.

- **Read pages:** any public page or PDF as clean Markdown or JSON, as it is now.
- **Watch pages:** describe a change in plain words and get an alert by email, Slack, Telegram or webhook.
- **Look up brands:** a company's logo, colors and fonts, or a DESIGN.md your agent can build from.
- **Search, map and crawl** when you do not have the URL yet.

## Install

```bash
opencode plugin add opencode-gainflow@latest
opencode mcp auth gainflow
```

The second command opens your browser to sign in. New accounts get 1,000 free credits every month.

On OpenCode 1 (1.18.29 or later), add it to `opencode.json` instead:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "plugin": ["opencode-gainflow"]
}
```

Where there is no browser, such as CI, set `GAINFLOW_API_KEY` to a key from [app.gainflow.ai/api-keys](https://app.gainflow.ai/api-keys). The plugin sends it only to `mcp.gainflow.ai`.

If your config already has an MCP server named `gainflow`, the plugin leaves it as it is.

## Try it

> Read https://gainflow.ai/pricing and list every plan with its monthly price and credits.

> Turn the design system of gainflow.ai into a DESIGN.md for this project.

> Preview a daily alert for price changes on https://gainflow.ai/pricing, without saving it.

## Skills

`brand-kit`, `company-brief`, `gainflow` (REST API and SDKs), `kyb-review`, `merchant-codes`, `price-comparison` and `watch-page`.

Calls that read the web, look up a brand or run a monitor check cost credits: see [Credits](https://docs.gainflow.ai/credits). Docs: [docs.gainflow.ai](https://docs.gainflow.ai/integrations/opencode).

## License

MIT
