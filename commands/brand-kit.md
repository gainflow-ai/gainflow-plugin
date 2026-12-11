---
name: brand-kit
description: Get a company's logo, colors, fonts, DESIGN.md and KYB audit with Gainflow
---

# Brand kit and KYB

Look up a company with the Gainflow `lookup_brand` tool.

1. Take the domain from the user's message (for example `gainflow.ai`). For up to 25 domains at once, use `lookup_brands_batch`.
2. Call `lookup_brand` with the domain. Pass `include: ["styleguide", "kyb"]` when the user asks about industry codes (NAICS, SIC, MCC), risk or policies, and `format: "design_md"` when they want a DESIGN.md file to build in that style.
3. Show the logo URLs, the colors as hex values, the fonts and, for KYB, the codes with the quote they were based on.
