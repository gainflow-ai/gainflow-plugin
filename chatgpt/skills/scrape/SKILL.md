---
name: scrape
description: "Read any public web page, PDF or YouTube video (with spoken transcript and timestamps) as it is right now with Gainflow, as clean text, a table or JSON. Use when the user gives a link, wants a YouTube video transcript, wants current prices, plans, stock, listings or tables from a page, or wants many pages or a whole site read."
---

# Read pages, PDFs and YouTube videos

- **One page or PDF:** `scrape_url` with the URL. Add `max_age_sec: 0` when the answer must be from this moment.
- **YouTube videos and Shorts:** `scrape_url` with the YouTube URL (`youtube.com/watch`, `youtu.be`, Shorts, or finished livestream) returns the full spoken transcript with `[MM:SS]` timestamps in the video's original language (preferring creator captions over auto-generated) at 1 credit. Pass `transcript: {"language": "pl"}` to pick a caption language, `transcript: {"timestamps": false}` for plain prose, or `formats: ["markdown", "transcript"]` for structured segments and available languages.
- **Fields or a table:** `scrape_url` with `extract` and a prompt or schema that names the columns. Show the result as one table with the source link.
- **Prices of several companies:** find each pricing page with `map_site` (`search: "pricing"`), read each one with `scrape_url`, then build one table: plan, price, billing unit, limits.
- **Stores and marketplaces:** read the site's own search results page with the user's query, then open single offers.
- **A list of links:** `create_batch`, then `get_batch` until it completes.
- **A whole site or section:** `create_crawl` with a small `max_pages`, then `get_crawl`. Tell the user the page limit before you start, because every page costs credits.

Write only what the page says. When a page could not be read or a field is missing, say so and do not fill it in.
