---
name: watch-page
description: Watch a web page with Gainflow and get an alert when it changes
---

# Watch a page

Set up a Gainflow monitor for the page the user names.

1. If the user names a kind of page rather than a URL (a pricing page, a changelog, a GitHub repo), call `list_monitor_recipes` and `resolve_monitor_recipe` to get a ready setup.
2. Call `create_monitor` with `url`, a clear `prompt` naming what to watch and when to alert, `interval_sec` (default `86400` daily; minimum `300`), and `dry_run: true` to preview live `observed` values without saving. Working example: `{"url": "https://gainflow.ai/pricing", "prompt": "Alert when the Starter plan price changes", "interval_sec": 86400, "dry_run": true}`.
3. Show the live `observed` values, `example_alert`, check interval, and `estimated_credits_per_month`. Confirm with the user (and ask for any `destination_ids` from `https://app.gainflow.ai/destinations`), then call `create_monitor` without `dry_run` (0 extra credits within 10 minutes).
4. Tell the user how to see changes later: `list_monitor_events`, `run_monitor`, `update_monitor`, or the alerts they chose.
