---
name: search
description: "Search the live web with Gainflow. Use when a request needs current facts, news, sources, docs or companies, or anything that may have changed since your training data, even when the user names no tool."
---

# Search the web

1. Call `search_web` with a short query. Narrow it with `freshness` (day, week, month, year), `category` (news, research, developer, pdf) or `include_domains` when the request is about a period, a kind of source or a known site.
2. Open the one to three results that matter with `scrape_url` before you answer. Snippets can be days or months old, so never take a price, a stock level or a date from a snippet alone.
3. Answer from the pages you read and link them. When sources disagree, say so.

For the right page on a site the user named (pricing, docs, careers), `map_site` with a `search` word is faster than a web search.
