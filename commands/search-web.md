---
name: search-web
description: Search the web with Gainflow, then read the best results before answering
---

# Search, then read

Find pages with the Gainflow `search_web` tool, then read the ones that matter with `scrape_url`.

1. Call `search_web` with the user's question as the query. Narrow it with `category` (`news`, `research`, `developer`, `pdf`) or domain filters when the question calls for it.
2. Pick the two or three results that best answer the question and read each with `scrape_url`. Search snippets can be days or months old, so never answer price, stock, availability or "right now" questions from snippets alone.
3. Answer from the pages you read and list their URLs.
