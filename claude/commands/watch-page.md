---
name: watch-page
description: Watch a web page with Gainflow and get an alert when it changes
---

# Watch a page

Set up a Gainflow monitor for the page the user names.

1. If the user names a kind of page rather than a URL (a pricing page, a changelog, a GitHub repo), call `list_monitor_recipes` and `resolve_monitor_recipe` to get a ready setup.
2. Call `preview_monitor_page` on the URL to see the parts of the page that can be watched, and pick the ones that match what the user cares about (a price, a status, a list).
3. Confirm with the user what will be watched, how often (every 5 minutes at the fastest) and where alerts go, then call `create_monitor`.
4. Tell the user how to see changes later: `list_monitor_events`, or the alerts they chose.
