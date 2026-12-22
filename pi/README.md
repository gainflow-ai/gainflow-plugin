# Gainflow for Pi

Live web data for [Pi](https://pi.dev). One package connects the [Gainflow](https://gainflow.ai) MCP server and adds the skills that tell your agent when to use it.

- **Read pages:** any public page or PDF as clean Markdown or JSON, as it is now.
- **Watch pages:** describe a change in plain words and get an alert by email, Slack, Telegram or webhook.
- **Look up brands:** a company's logo, colors and fonts, or a DESIGN.md your agent can build from.
- **Search, map and crawl** when you do not have the URL yet.

## Install

```bash
pi install npm:pi-gainflow
```

Start `pi` and run `/mcp login gainflow` to sign in through your browser. New accounts get 1,000 free credits every month.

Where there is no browser, such as CI, set `GAINFLOW_API_KEY` to a key from [app.gainflow.ai/api-keys](https://app.gainflow.ai/api-keys). The package sends it only to `mcp.gainflow.ai`.

Pi calls the tools from [codemode](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/codemode.md) scripts, so they stay out of the prompt. A `gainflow` server in your own `mcp.json` takes precedence over the one from this package.

## Try it

> Read https://gainflow.ai/pricing and list every plan with its monthly price and credits.

> Turn the design system of gainflow.ai into a DESIGN.md for this project.

> Preview a daily alert for price changes on https://gainflow.ai/pricing, without saving it.

## Skills

`brand-kit`, `company-brief`, `gainflow` (REST API and SDKs), `kyb-review`, `merchant-codes`, `price-comparison` and `watch-page`. Load one by name with `/skill:brand-kit`.

Calls that read the web, look up a brand or run a monitor check cost credits: see [Credits](https://docs.gainflow.ai/credits). Docs: [docs.gainflow.ai](https://docs.gainflow.ai).

## License

MIT
