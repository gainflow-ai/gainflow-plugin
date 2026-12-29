# Gainflow

The `gainflow` MCP server brings live web data into this session: public pages, PDFs and YouTube video transcripts (with timestamps and language selection) as they are right now, returned as clean Markdown or JSON (pages that need a full browser included), web search, site maps, crawls and batches, brand kits with KYB audits, and monitors that report when a page changes.

## Sign in

The first Gainflow tool call opens a browser to sign in. If it does not, run `/mcp auth gainflow`. New accounts get 1,000 free credits every month; more at https://gainflow.ai/pricing. If a tool answers `INSUFFICIENT_CREDITS`, tell the user and stop.

## Pick the tool by the job

- A URL the user gives, or facts that live on a page or YouTube video right now (prices, stock, listings, tables, contact details, posts, reviews, spoken YouTube transcripts): `scrape_url`. It renders pages that need a browser, reads PDFs, and returns full YouTube transcripts with `[MM:SS]` timestamps in the original language by default at 1 credit (pass `transcript: {"language": "pl"}` to pick a caption language or `formats: ["markdown", "transcript"]` for structured segments).
- Questions about a store or catalog ("cheapest", "in stock", "ending today"): open the site's own search results page with `scrape_url`, using its search URL with the user's query, instead of searching the web.
- Finding which pages exist (articles, docs, company sites, news): `search_web`, then `scrape_url` on the results that matter. Search snippets can be days or months old, so never answer price, stock, availability or "right now" questions from snippets alone.
- Every URL on one site: `map_site`. Many known URLs: `create_batch`, then `get_batch`. A whole site or section: `create_crawl`, then `get_crawl`.
- Logos, brand colors, fonts, DESIGN.md, KYB and MCC codes: `lookup_brand`, or `lookup_brands_batch` for up to 25 domains.
- Watching a page and reporting what changes: `create_monitor` with `url`, a clear `prompt` naming what to watch and when to alert, `interval_sec`, and `dry_run: true` to preview live `observed` values before saving (e.g. `{"url": "https://gainflow.ai/pricing", "prompt": "Alert when the Starter plan price changes", "interval_sec": 86400, "dry_run": true}`), then `create_monitor` without `dry_run` after the user confirms. Use `list_monitor_recipes` and `resolve_monitor_recipe` for ready setups.
- Credits and plan: `get_account_balance`. Past charges: `get_account_usage`.

## Good habits

- When a `scrape_url` result says it was truncated and you need more, call it again with a higher `max_tokens`, or pass `extract` with a prompt or JSON schema to get only the fields you need.
- Crawls, batches and monitors charge per page or per check. Before a large job, check `get_account_balance` and tell the user the scope.
- Quote the page you read and give its URL, so the user can check the answer.

## Writing code against Gainflow

When the user builds with the REST API (`https://api.gainflow.ai`) or the SDKs (`gainflow-ai` on npm, `gainflow` on PyPI), use the `gainflow` skill. Docs: https://docs.gainflow.ai
