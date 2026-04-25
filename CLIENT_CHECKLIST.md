# Client Website Checklist

## Phase 1 — Intake
- [ ] Business name, services, target audience
- [ ] Existing logo / brand colors (or confirm none)
- [ ] Phone, email, address
- [ ] 2–3 competitor or inspiration sites
- [ ] Sections needed (hero, services, about, contact, etc.)
- [ ] Buy domain on Namecheap

## Phase 2 — Setup
- [ ] Create GitHub repo (e.g. `client-business-name`)
- [ ] Clone repo locally
- [ ] Copy `CLAUDE.md` into project root
- [ ] Drop logo/brand files into `brand_assets/`
- [ ] Open Claude Code in project folder

## Phase 3 — Build
- [ ] Write one-paragraph brief for Claude Code
- [ ] Generate `index.html` with Tailwind
- [ ] Run `node serve.mjs` and screenshot
- [ ] Iterate until client-ready (minimum 2 screenshot rounds)
- [ ] Does the site need a contact form that saves data? → wire Supabase; otherwise skip

## Phase 4 — Deploy
- [ ] `git push` to GitHub
- [ ] Connect repo to Vercel (auto-deploys on every push after this)
- [ ] Point Namecheap domain to Vercel (nameservers or CNAME)
- [ ] Confirm live URL loads correctly

## Phase 5 — Handoff
- [ ] Send client the live link
- [ ] Record a short Loom walkthrough
- [ ] Agree on edit arrangement (retainer or per-request)
