---
name: get-started
description: "Get a new user started with Gainflow: check the connection, find out what they need from the web, and deliver one useful first result in chat. Use for plugin setup, onboarding, or when the user asks what Gainflow can do."
---

# Get started with Gainflow

Own the setup and the first useful result. The user should end this conversation with real data in front of them and know how to ask for more.

## 1. Check the connection

Call `get_account_balance`. It costs no credits. On success, say in one line that Gainflow is connected and how many credits the account has.

If the app asks the user to sign in or reconnect, let it show its own sign-in flow, wait, then call the tool again. Never ask for a password, an API key or a token in chat. A timeout is not a sign-in failure: say what happened and try once more.

## 2. Find the goal with one question at most

If the conversation already holds a concrete request (a URL, a company, a topic, a page to watch), skip the question and do it.

Otherwise ask one short question, as clickable choices when the app offers them, with these four starts and room for the user's own words:

- **A company's brand kit and KYB profile.** Logo, colors, fonts, a ready DESIGN.md, and merchant codes (MCC, NAICS) from a domain. Tool: `lookup_brand`.
- **A page as it is right now.** A pricing page, a listing, a table or a PDF as clean text, or only the fields the user names. Tool: `scrape_url`.
- **Pages on a topic.** Find which pages exist, then read the ones that matter. Tools: `search_web`, then `scrape_url`.
- **A page to watch.** Hear when a price, a stock line, a release or a status changes. Tools: `list_monitor_recipes` and `resolve_monitor_recipe` for common pages, `preview_monitor_page` to choose what to watch, then `create_monitor`.

Do not ask for anything a sensible default covers. Ask only when a missing input blocks the call: the domain, the URL or the topic.

## 3. Deliver the first result

Run the smallest call that answers the goal. Then show the real result: the values, the source URL and what the call cost in credits (the result says so).

- **Brand kit:** one `lookup_brand` call with the domain. Add `"kyb"` to `include` when the user wants merchant codes or an underwriting profile.
- **A page:** one `scrape_url` call. Pass `extract` with a short prompt when the user wants specific fields instead of the whole page.
- **A topic:** one `search_web` call, then `scrape_url` on the one or two best results. Search snippets can be days or months old, so take prices, stock and other fast-changing facts from the page, not from a snippet.
- **A page to watch:** preview or resolve first. Tell the user what will be watched, how often, and what each check costs. Create the monitor only after they say yes: a monitor spends credits until it is deleted.

One small read or lookup is billed in credits from the user's balance and needs no extra confirmation. Anything that keeps spending (a monitor, a crawl, a batch of many pages) needs the user's yes first.

If a call fails, say what the error means and take the step it names. `INSUFFICIENT_CREDITS` means the account needs more credits. Do not hand back a prompt to paste as if setup had succeeded.

## 4. Say how to use Gainflow next time

Close with two short lines:

- **How to call it.** In ChatGPT, type `@Gainflow` at the start of a message or pick Gainflow in the tools menu. In other apps, ask for Gainflow by name.
- **What to try next.** One or two requests that fit what the user just did, for example the same brand lookup for a list of domains, or watching the page they just read.

Then ask once whether to remember Gainflow as their default for live web pages, brand kits and page monitors. Save that preference only if they say yes and the app has a memory feature. Never save it without asking.

## Rules

- Describe what the user gets (a page as clean text, fields as JSON, a brand kit), not how the page was fetched.
- Use only the tools this connection lists, with the arguments they declare.
- Do not invent results. If a page could not be read, say so.
- Gainflow reads public pages. Monitors are for public pages of companies, products, documentation, changelogs and status pages, not for watching individual people.
