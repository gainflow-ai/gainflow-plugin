---
name: scrape
description: "Read any public web page or PDF as it is right now with Gainflow, as clean text, a table or JSON. Use when the user gives a link, wants current prices, plans, stock, listings or tables from a page, or wants many pages or a whole site read."
---

# Read pages and PDFs

- **One page or PDF:** `scrape_url` with the URL. Add `max_age_sec: 0` when the answer must be from this moment.
- **Fields or a table:** `scrape_url` with `extract` and a prompt or schema that names the columns. Show the result as one table with the source link.
- **Prices of several companies:** find each pricing page with `map_site` (`search: "pricing"`), read each one with `scrape_url`, then build one table: plan, price, billing unit, limits.
- **Stores and marketplaces:** read the site's own search results page with the user's query, then open single offers.
- **A list of links:** `create_batch`, then `get_batch` until it completes.
- **A whole site or section:** `create_crawl` with a small `max_pages`, then `get_crawl`. Tell the user the page limit before you start, because every page costs credits.

Write only what the page says. When a page could not be read or a field is missing, say so and do not fill it in.
