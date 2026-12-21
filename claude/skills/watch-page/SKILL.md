---
name: watch-page
description: "Set up a Gainflow monitor that watches a public web page for changes and sends an alert when a specific condition happens. Use when the user asks to watch a page, track price or status changes, create a web alert, list connected alert destinations or change where alerts go."
---

# Watch a page for changes with Gainflow

Set up a reliable page monitor that tracks the exact values the user cares about and only alerts when their rule matches.

## Connected destinations

Call `list_destinations` for a lookup or before setting `destination_ids`. Filter by `type` if known (`slack`, `email`, `telegram` or `webhook`). The lookup is free and read-only. It returns 20 results by default, up to 25. A full page may be incomplete. For a lookup alone, report matching names, types and statuses, then stop.

Match an active destination by name, including workspace and channel for Slack. Ask the user to choose if ambiguous. If none matches, point them to https://app.gainflow.ai/destinations and retry after setup. Never guess IDs or silently omit requested alerts. For a routing change, use `get_monitor` first. The list in `update_monitor` replaces all destinations, so preserve existing ones unless the user asks to remove them.

## 1. Write a clear alert rule (`prompt` or `threshold`)

A good `prompt` names both **what to watch** and **when to alert**. Concrete numeric thresholds and quoted text checks compile into deterministic rules that run at 0 extra AI credits per check. For explicit numeric targets on a watched numeric part, you can also pass `threshold` directly, e.g. `{"op": "lt", "value": 15, "part_key": "pro_price", "currency": "USD"}` (`op`: `lt`, `lte`, `gt` or `gte`; pass `threshold: null` in `update_monitor` to clear it):

- Good: `"Alert when the Starter plan price changes"`
- Good: `"Alert when the Pro plan price drops below $15"`
- Good: `"Alert when any plan price drops; ignore copy tweaks"`
- Good: `'Alert when stock says "In Stock"'`
- Good: `'Alert when changelog mentions "Breaking"'`
- Good: `"Alert when a new release version is published"`
- Weak: `"Watch this page"` (too vague; fires on small layout or copy edits)

## 2. Working example (try it as-is)

When the user wants to see how alerts work before pointing at their own page, run this live preview on Gainflow's own pricing page (always reachable, daily check = 30 credits/month, saves nothing during preview):

```json
{
  "url": "https://gainflow.ai/pricing",
  "prompt": "Alert when the Starter plan price changes",
  "interval_sec": 86400,
  "dry_run": true
}
```

## 3. Preview first, then save after confirmation

1. If the user gave a site or page type instead of an exact URL (a pricing page, changelog, GitHub repo, or status page), call `list_monitor_recipes` and `resolve_monitor_recipe` first to find the right URL.
2. Call `create_monitor` with `url`, a clear `prompt`, `interval_sec` (default `86400` for daily checks unless the user asks for faster; minimum `300` seconds), and `dry_run: true`.
3. Show the user what Gainflow found on the live page:
   - the live `observed` values currently on the page (including detected `value_kind`, `numeric_value` and `currency` when present),
   - the `example_alert` preview,
   - the check interval and `estimated_credits_per_month`.
   Confirm the schedule and the chosen delivery by name. Without destinations, changes are recorded only in Gainflow.
4. Only after a clear yes, call `create_monitor` again with the same `url`, `prompt`, `interval_sec` (and optional `destination_ids`) without `dry_run`. Within 10 minutes Gainflow reuses the preview snapshot at 0 extra credits.
5. Report the saved monitor's live `observed` values, `compiled_rule` and `rule_evaluation` (`mode: "deterministic"` or `"ai"`, and whether `matches_current_value` is already true), then tell the user how to check changes later (`list_monitor_events`), check now (`run_monitor`), pause (`update_monitor`) or stop watching (`delete_monitor`).

## Rules

- Gainflow monitors public pages of companies, products, docs, changelogs and status pages. Never set up monitors for watching individual people.
- A saved monitor checks on a schedule and spends credits on every check until paused or deleted. Always show the interval and monthly credit estimate and wait for a clear yes before saving.
- Describe what the user gets (live watched values, diff alerts, delivery channels), not how pages are fetched.
