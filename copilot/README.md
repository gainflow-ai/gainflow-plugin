# Brand to code, for GitHub Copilot

Restyle a repository to a company's brand by changing the design tokens it already has, then check the changed lines.

## What it does

1. Finds the token file the repository uses (Tailwind `@theme` or config, CSS variables, SCSS, a theme object).
2. Reads the brand's colors, fonts and radii from the company's website, once, and saves them as `DESIGN.md`.
3. Maps brand roles to the existing token names. Tokens the brand has no value for stay as they are and are listed.
4. Runs `check-brand.ts` on the lines added since the last commit. It reports color literals that are not in `DESIGN.md`, and text and background pairs under 4.5:1.

Example request: `Restyle this app to match gainflow.ai. Keep our token names.`

## Install

```bash
copilot plugin install gainflow-ai/gainflow-plugin:copilot
```

## Requirements and limits

- A Gainflow account. Copilot opens the browser to sign in. Each brand lookup uses credits; there is a free monthly amount. [Docs](https://docs.gainflow.ai).
- Node.js 22.18 or later for the checker. It has no dependencies and makes no network requests. It also works on its own with any `DESIGN.md` that defines `--brand-*` colors.
- The checker reads hex, `rgb()`, `hsl()` and `oklch()` literals. It does not see named colors, bare HSL channels or Tailwind palette classes such as `bg-blue-500`, and it checks the contrast of the brand's own pairs, not of rendered pages.
- Brand values are read from a public website and can be incomplete. Use another company's brand only where you have the right to.

Maintained by Gainflow, which also runs the lookup service.
