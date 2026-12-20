---
name: watch-page
description: Watch a web page with Gainflow and get an alert when it changes
---

# Watch a page

Set up a Gainflow monitor for the page the user names.

1. If the user names a kind of page rather than a URL (a pricing page, a changelog, a GitHub repo), call `list_monitor_recipes` and `resolve_monitor_recipe` to get a ready setup.
2. Call `create_monitor` with `url`, a clear `prompt` naming what to watch and when to alert, `interval_sec` (default `86400` daily; minimum `300`), and `dry_run: true` to preview live `observed` values without saving. Working example: `{"url": "https://gainflow.ai/pricing", "prompt": "Alert when the Starter plan price changes", "interval_sec": 86400, "dry_run": true}`.
3. Show the live `observed` values, `example_alert`, check interval, and `estimated_credits_per_month`. For delivery, call `list_destinations` first, filtering by `type` when known. Match the requested active channel by name and workspace. Ask if ambiguous. If missing, offer https://app.gainflow.ai/destinations and retry after setup. Confirm the schedule and delivery, then call `create_monitor` with the selected `destination_ids` and without `dry_run`. Never guess an ID.
4. Tell the user how to see changes later: `list_monitor_events`, `run_monitor`, `update_monitor`, or the alerts they chose.
