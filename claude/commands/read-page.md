---
name: read-page
description: Read a web page with Gainflow and answer from its current content
---

# Read a page

Read the page the user names with the Gainflow `scrape_url` tool and answer from what it says now.

1. Take the URL from the user's message. If there is no URL but the user names a store or catalog, use that site's own search results URL with their query.
2. Call `scrape_url` with the URL. If the user wants specific fields, pass `extract` with a short prompt or a JSON schema instead of reading the whole page.
3. If the result says it was truncated and the answer may be further down, call `scrape_url` again with a higher `max_tokens`.
4. Answer from the page only, quote the lines you used and give the URL.
