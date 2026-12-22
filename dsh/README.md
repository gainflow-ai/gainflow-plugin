# Gainflow for DeepSeek Harness

English | [中文](README.zh.md)

Live web data for [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness). One plugin connects the [Gainflow](https://gainflow.ai) MCP server and adds the skills that tell your agent when to use it.

- **Read pages:** any public page or PDF as clean Markdown or JSON, as it is now.
- **Watch pages:** describe a change in plain words and get an alert by email, Slack, Telegram or webhook.
- **Look up brands:** a company's logo, colors and fonts, or a DESIGN.md your agent can build from.
- **Search, map and crawl** when you do not have the URL yet.

## Install

```bash
dsh plugin --profile web add dsh-plugin-gainflow
```

Start `dsh web`, open **Plugins → Gainflow** and press **Connect Gainflow** to sign in. New accounts get 1,000 free credits every month.

Where there is no browser, set `GAINFLOW_API_KEY` to a key from [app.gainflow.ai/api-keys](https://app.gainflow.ai/api-keys) before you start DSH. The plugin sends it only to `mcp.gainflow.ai`.

If your profile already has an MCP server named `gainflow`, the plugin leaves it as it is and adds only the skills.

Needs DSH 0.3.0-rc.1 or later and a profile with the MCP manager, such as `web`. The tools load on demand, so they stay out of the prompt until the agent needs them.

## Try it

> Read https://gainflow.ai/pricing and list every plan with its monthly price and credits.

> Turn the design system of gainflow.ai into a DESIGN.md for this project.

> Preview a daily alert for price changes on https://gainflow.ai/pricing, without saving it.

## Skills

`brand-kit`, `company-brief`, `gainflow` (REST API and SDKs), `kyb-review`, `merchant-codes`, `price-comparison` and `watch-page`.

Calls that read the web, look up a brand or run a monitor check cost credits: see [Credits](https://docs.gainflow.ai/credits). Docs: [docs.gainflow.ai](https://docs.gainflow.ai).

## License

MIT
