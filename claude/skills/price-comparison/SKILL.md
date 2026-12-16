---
name: price-comparison
description: "Compare what companies charge right now: read the live pricing pages of products, plans, subscriptions or tools and return one table of plans, prices, billing units and limits with links. Use when the user asks what a competitor charges, compares plans or tools before buying, or wants a pricing table of several vendors."
---

# Compare prices and plans with Gainflow

Return one table built from the pricing pages as they are today, never from memory.

1. Collect the companies or products. Use the ones the user named; if they said "my competitors" and named them earlier in this conversation, propose that list in one line and continue.
2. Find each pricing page. Use the URL if given. Otherwise call `map_site` on the company's domain with `search: "pricing"`, or `search_web` for "<company> pricing".
3. Read each page with `scrape_url`, passing `extract` with a prompt that names the columns: plan name, price, billing unit (per user, per month, per year, usage), the three limits or features that matter most, and whether a free plan or trial exists. Set `max_age_sec: 0` when the user needs today's price.
4. Put everything in one table, one row per plan, with the source link under it. Keep the page's own wording for prices such as "Contact sales". Mark a value as missing instead of guessing it.
5. Add two or three lines on what stands out: the cheapest way to start, where limits bite, what only one vendor offers.

Each page read costs credits from the user's Gainflow balance; say the total at the end. If a pricing page could not be read, say so and name the page.

Write tables in standard Markdown with a separator row of plain hyphens (`| --- | --- |`), never other dash characters, so they render.
