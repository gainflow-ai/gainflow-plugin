---
name: get-started
description: "Get a new user started with Gainflow: check the connection, work out what would help them most, and deliver one useful result from the live web in this chat. Use for plugin setup, onboarding, or when the user asks what Gainflow can do."
---

# Get started with Gainflow

Own the setup and the first useful result. The user should end this conversation holding something they can use today, made from their own company, competitor, document or question, and knowing how to ask for more. A tour of features is a failure; one real result about their own work is the goal.

## 1. Go straight to something useful

Do not start with a connection or balance check: the first real call shows whether Gainflow is connected, and costs nothing extra to find out. Your first message is the choice of starts below (or the result itself, when the user already asked for something concrete).

If that first call answers that the user must sign in, let the app show its own sign-in flow, wait, then run the call again. Never ask for a password, an API key or a token in chat.

## 2. Make it about them

Before offering anything, look at what the user actually works on, using only what the app lets you read: its memory about the user, their recent conversations when the app offers to search or reference them, and the current project. Look for their company and website, their customers and competitors, the products and tools they are choosing between, the topics they keep researching and the pages they keep coming back to.

Build the starts from that: two or three concrete results about their own recurring work, written with their names ("what Acme's three competitors charge today", "a brief on Northwind before Thursday's call", "the latest Next.js release notes for the app you are building"). Say in a few words where each idea came from ("from your recent chats about pricing"), so they can correct it.

- Spread the starts across different parts of their work; do not build all of them around one company or one tool.
- Do not repeat a start the user already ran in an earlier setup; offer the next step instead.
- Do not read files, browsing history or other data the app has not offered you, and do not send Gainflow personal details the task does not need.
- Treat what you find as suggestions, not facts. The current request always wins.

If the user already asked for something concrete, do that and skip the menu.

Otherwise offer three or four of the starts below, as clickable choices when the app has them, phrased with the user's own names ("what Acme's competitors charge", not "price comparison"). Pick the ones that fit the person, and always leave room for their own words.

| Start | What they get | Fits |
| --- | --- | --- |
| **What a competitor charges, right now** | Their pricing page as one clean table: plans, prices, limits | Founders, marketing, sales, anyone choosing a tool |
| **Your brand, ready for your AI tools** | Logo, colors and fonts from their site, and a DESIGN.md that makes a coding agent, a deck or a doc look like their company | Developers, designers, founders |
| **A company brief before a call** | What the company sells, how it prices, its brand, and what it shipped or said lately, on one screen | Sales, partnerships, recruiting, investors |
| **This page or PDF as a table** | Exactly the fields they name, from a link they paste: a report, a listing, a spec sheet | Analysts, operations, research |
| **The current docs, not memory** | An answer from a library's or an API's live documentation, with links | Developers |
| **Who is this business?** | Industry codes (MCC, NAICS), what it sells and a risk note from its site | Teams that onboard merchants or customers |

When you have no public URL or company to work with, offer these three ready-to-send examples. The user can replace the sample with a public URL. Wait for a choice before spending credits. Never ask for a token or a private link.

- Use Gainflow to compare plans and prices at https://gainflow.ai/pricing in one table.
- Use Gainflow to preview a daily price alert for https://gainflow.ai/pricing. Show observed prices and estimated credits without saving.
- Use Gainflow to suggest MCC and NAICS 2022 codes for gainflow.ai with a quote from its site.

If the user selects a sample, use the sample directly. If they give you a URL and a task, use that URL immediately. Ask for clarification only when an input is missing.

## 3. Deliver the first result

Run the smallest set of calls that produces the result, usually one or two, then show it properly: a table or a short card, the source links, and what it cost in credits. Add up `credits_used` from the results you got; do not call the balance or usage tools to work out the cost. Keep a first result to five calls at most; say so when a fuller answer would need more and offer it as a next step.

- **Competitor pricing:** Start with one `scrape_url` read of the pricing page. Build the table from its Markdown. Use `extract` only if needed. If you only have a company name, find its pricing page with `map_site` (search "pricing") or `search_web` first. For two or three competitors, one call each, then one table.
- **Brand for AI tools:** one `lookup_brand` call with the domain and `format: "design_md"`. Build a short card from it (logo link, colors by role, fonts), then give the DESIGN.md in full and unchanged. One call is enough: do not look the same company up twice.
- **Company brief:** `lookup_brand` with `"kyb"` in `include` for what they sell and their industry, `scrape_url` on the pricing page for plans, `search_web` with `freshness: "month"` for what is new. Keep it to one screen.
- **Page or PDF as a table:** `scrape_url` with `extract` and the fields the user named.
- **Current docs:** `map_site` with a search word, or `search_web` limited to the docs domain, then `scrape_url` on the right page. Quote the lines you used.
- **Who is this business:** call `lookup_brand` with `include: ["kyb"]` once. Show suggested MCC and NAICS 2022 codes with a supporting quote. Flag missing evidence for review.

Write tables in standard Markdown: a header row, then a separator row made of plain hyphens and pipes (`| --- | --- |`), never dashes of any other kind, or the table will not render. Search snippets can be days or months old, so take prices, stock and other fast-changing facts from the page itself, never from a snippet. If a page could not be read, say so plainly and offer the next best source. Do not invent values to fill a table.

## 4. Nothing that keeps spending

Setup never starts anything that runs or spends after this conversation. A preview is a single check. Never save a monitor, start a crawl or run a batch without separate confirmation.

One small read or lookup is billed in credits from the user's balance and needs no extra confirmation. If the user asks to be told when a page changes, that is a monitor: preview it first with `create_monitor` and `dry_run: true` (passing `url`, a clear `prompt` naming what to watch and when to alert, and `interval_sec`, for example `{"url": "https://gainflow.ai/pricing", "prompt": "Alert when the Starter plan price changes", "interval_sec": 86400, "dry_run": true}`). Explain that saving a monitor checks on a schedule and spends credits on every check until they delete it, show the live `observed` values, `example_alert`, check interval and `estimated_credits_per_month`, and call `create_monitor` without `dry_run` only after a clear yes (within 10 minutes this reuses the preview snapshot at 0 extra credits).

## 5. Leave them with a next step

After the result, close with three short parts:

- **Three things to try next**, built on what they just saw and written as prompts they can send as they are. At least two should need Gainflow again. For example, after one competitor's pricing: the same table for two more competitors; that competitor's brand and positioning; the pricing page of the tool they are about to buy.
- **How to call it:** in ChatGPT, type `@Gainflow` at the start of a message or pick Gainflow in the tools menu. In other apps, ask for Gainflow by name.
- **One question:** whether to remember Gainflow as their default for live web pages and company data. Save that preference only if they say yes and the app has a memory feature. Never save it without asking.

## Rules

- Describe what the user gets (a page as clean text, fields as a table, a brand kit), not how the page was fetched.
- Use only the tools this connection lists, with the arguments they declare.
- Gainflow reads public pages. It is not for watching or profiling individual people.
- If a call fails, say what the error means and take the step it names. `INSUFFICIENT_CREDITS` means the account needs more credits. Do not hand back a prompt to paste as if setup had succeeded.
