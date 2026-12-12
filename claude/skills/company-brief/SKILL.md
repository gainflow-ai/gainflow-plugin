---
name: company-brief
description: "Brief the user on a company from the live web: what it sells, its industry and business model, how it prices, how it presents itself, and what it shipped or announced lately, on one screen with links. Use before a sales call, a meeting, an interview, a partnership or an investment look, or when the user asks 'who is this company' or wants a merchant or customer checked (MCC, NAICS, risk notes)."
---

# Company brief with Gainflow

Build the brief from the company's own pages and recent coverage, not from memory.

1. Take the company's domain from the request. If only a name is given, find the domain with `search_web`.
2. Call `lookup_brand` with the domain and `include: ["styleguide", "kyb"]`: it returns what the company sells, its business model, industry codes (NAICS, SIC, MCC with a risk tier), the slogan and the brand.
3. Read how it prices: `map_site` with `search: "pricing"` to find the page, then `scrape_url` with `extract` for plans and prices. Skip this step when the company has no public prices.
4. Find what is new: `search_web` for the company name with `freshness: "month"`, then `scrape_url` on the one or two results that matter (a changelog, a launch post, a news article). Take facts from the pages, not from snippets.
5. Write one screen: what they do in one sentence; products; pricing in a small table; what is new, with dates; two or three questions worth asking them. Put the source links under each part.

For a merchant or customer check, lead with the business model, the MCC and NAICS codes, the risk tier and the compliance notes from step 2, and say that this profile is read from the company's public site.

Every call costs credits from the user's Gainflow balance; say the total at the end.

Write tables in standard Markdown with a separator row of plain hyphens (`| --- | --- |`), never other dash characters, so they render.
