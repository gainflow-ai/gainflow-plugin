---
name: brand-kit
description: "Get a company's brand kit from its website: logo files, colors by role, fonts, slogan and theme, or a ready DESIGN.md that makes a coding agent, a slide deck, a proposal or an email match that company's look. Use when the user asks for a logo, brand colors, fonts, a styleguide, a DESIGN.md, or wants something to look like a named company or their own site."
---

# Brand kits with Gainflow

1. Take the company's domain from the request, the conversation or memory. For "my company", propose the domain you believe is theirs and continue unless they correct it.
2. Call `lookup_brand` with the domain. It returns the logo links, the colors with their roles (background, primary, accent, text), the fonts, the slogan and the theme.
3. Show a short card: logo link, the palette as hex values with roles, the fonts, the slogan. Offer the logo as the hosted link the result gives.
4. When the user wants to build in that style (a page, a component, a deck, a document), make the first and only call `lookup_brand` with `format: "design_md"`: the file already holds the logo, colors and fonts. Give the DESIGN.md in full and unchanged, then use it for the work they asked for.
5. For several companies at once, use `lookup_brands_batch` with up to 25 domains.

A lookup costs credits from the user's Gainflow balance and is cached, so asking again for the same company is quick. Do not invent colors or fonts the result does not contain; say when a part is missing.
