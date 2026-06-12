# NationalLink — "Buy an ATM" Landing Page

A redesigned, conversion-optimized version of the **Buy Your ATM** page
([original](https://nationallinkatm.com/buy-your-atm/)). Built for review and
A/B testing before going live on the NationalLink WordPress site.

## 👀 View it

- **Live preview (for team feedback):** _add your GitHub Pages URL here once enabled_
- Or open `index.html` locally in any browser.

## 📁 What's in here

| File | Purpose |
|------|---------|
| `index.html` | Static preview version (what the team reviews). Includes a stand-in form that mirrors the real WPForms #27087 fields. Set to `noindex` so it stays out of Google. |
| `index-wordpress.html` | **Production version** for WordPress. Form = the real `[wpforms id="27087"]` shortcode; image paths point to the Media Library; Meta Pixel + GA/Ads (via GTM) tracking wired in. See the instruction block at the top of the file. |
| `images/` | Logo, ATM photos, trust/partner logos, client logos, testimonial portraits. |
| `gen_atms.py`, `gen_portraits.py` | Helper scripts used to generate the ATM and portrait images (read an API key from `~/.gemini_key`; no secret is stored in this repo). |

## ✨ What's improved vs. the original

- Clear value proposition + single form-focused conversion path
- Interactive earnings calculator (with plain-language helper hints)
- Owning-vs-renting comparison, 4-step "how it works", ATM model cards
- Real brand styling, real partner/client logos, photo testimonials
- 13-question FAQ with FAQ schema (JSON-LD)
- Plain, non-jargon copy aimed at non-native / non-technical readers
- Meta Pixel + Google (GTM dataLayer) lead-conversion tracking

## ⚠️ Before publishing (needs real data / sign-off)

- **Prices / finance terms** — currently uses NationalLink's own claim "most machines start under $2,700." Confirm exact figures.
- **ATM model line-up & specs** — confirm G2500 / Halo II / Force are the models sold.
- **Testimonial photos** — names + quotes are NationalLink's own; the photos are AI-generated stand-ins. Swap in real customer photos (with written consent) before launch.
- **ATM product photos** — replace AI representations with official Genmega / Nautilus Hyosung images when available.
- **Google Ads conversion label** — map the `generate_lead` dataLayer event to the Ads conversion in GTM.

## 🚀 Going live (WordPress)

Open `index-wordpress.html` and follow the instruction block at the top of the file
(image upload, where the form shortcode goes, and the tracking notes).
