# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Always Do First

**Invoke the `frontend-design` skill** before writing any frontend code, every session, no exceptions.

## Stack

- Single `index.html` file, all styles inline, unless user says otherwise
- Tailwind CSS via CDN: `<script src="https://cdn.tailwindcss.com"></script>`
- Placeholder images: `https://placehold.co/WIDTHxHEIGHT`
- Mobile-first responsive

## Local Dev Server

Start in background before taking any screenshots:
```
node serve.mjs
```
Serves the project root at `http://localhost:3000`. Never start a second instance if one is running.

## Screenshot Workflow

Puppeteer install: `C:/Users/nateh/AppData/Local/Temp/puppeteer-test/`  
Chrome cache: `C:/Users/nateh/.cache/puppeteer/`

```
node screenshot.mjs http://localhost:3000
node screenshot.mjs http://localhost:3000 label   # saves as screenshot-N-label.png
```

Screenshots save to `./temporary screenshots/screenshot-N.png` (auto-incremented, never overwritten). Always screenshot from `localhost` — never a `file:///` URL.

After screenshotting, read the PNG with the Read tool and analyze directly. When comparing against a reference, be specific: "heading is 32px but reference shows ~24px", "card gap is 16px but should be 24px". Check: spacing/padding, font size/weight/line-height, colors (exact hex), alignment, border-radius, shadows, image sizing.

**Do at least 2 comparison rounds.** Stop only when no visible differences remain or the user says so.

## Reference Images

- If a reference is provided: match layout, spacing, typography, and color exactly. Use placeholder content. Do not improve or add to the design.
- If no reference: design from scratch using the guardrails below.

## Brand Assets

Check `brand_assets/` before designing — it may contain logos, color guides, or style guides. Use real assets over placeholders wherever available. Use exact palette values if defined; do not invent brand colors.

## Design Guardrails

- **Colors:** Never use default Tailwind palette (indigo-500, blue-600, etc.). Pick a custom brand color and derive from it.
- **Shadows:** Never flat `shadow-md`. Use layered, color-tinted shadows with low opacity.
- **Typography:** Pair a display/serif with a clean sans. Tight tracking (`-0.03em`) on large headings, generous line-height (`1.7`) on body.
- **Gradients:** Layer multiple radial gradients. Add grain/texture via SVG noise filter for depth.
- **Animations:** Only animate `transform` and `opacity`. Never `transition-all`. Use spring-style easing.
- **Interactive states:** Every clickable element needs hover, focus-visible, and active states.
- **Images:** Add a gradient overlay (`bg-gradient-to-t from-black/60`) and a color treatment layer with `mix-blend-multiply`.
- **Spacing:** Use intentional, consistent spacing tokens — not random Tailwind steps.
- **Depth:** Use a layering system (base → elevated → floating).

## Hard Rules

- Do not add sections, features, or content not in the reference
- Do not "improve" a reference design — match it
- Do not stop after one screenshot pass
- Do not use `transition-all`
- Do not use default Tailwind blue/indigo as primary color
