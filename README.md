# KATTO AUKI

A personalized 20-page travel magazine for a 4-day road trip along the French Riviera. Nice, Monaco, Sanremo, Cannes, the Esterel, Saint-Tropez. May 2026.

Designed and produced end-to-end: brief, editorial voice, layout, typography, print-ready PDF. Register: Condé Nast Traveler, Vogue, T Magazine.

**[View the magazine →](KATTO-AUKI-FINAL-BLEED-v2.pdf)**

---

## Design

**Type:** Bodoni Moda (masthead, headings, pull quotes, drop caps) · Fraunces (body, decks) · Manrope (captions, folios, callouts)

**Palette**

| Token | Hex | Use |
|---|---|---|
| Ivory | `#FAF6EE` | Page background |
| Ink | `#161613` | Body text |
| Rouge | `#B2402A` | Headings, pull quotes, drop caps |
| Bleu | `#1E3A5C` | Numbers, mile markers |
| Sable | `#ECE3CD` | Box backgrounds, map |

**Format:** A4 · 3mm bleed · 12-column grid · 6pt baseline

---

## Build

```
brief.md → riviera-v3.html + css/magazine-bleed.css → Playwright → PDF
```

Single HTML file rendered to print-ready PDF via Playwright. The bleed version (`riviera-v3-bleed.html`) adds 3mm bleed and crop marks for offset printing.

---

## Contents

20 pages across three days and one road:

- Route introduction and crew roles (le pilote, la navigatrice, la DJ)
- Day features: Nice · Grande Corniche · Monaco · Sanremo · Cannes · Esterel · Saint-Tropez
- Grace Kelly sidebar (Monaco, 1956–)
- Illustrated route map (SVG, hand-drawn style)
- Address book: restaurants, detours, stops
- Soundtrack and travel notes
- Closing spread

---

## What's next

`LOVEABLE-SPEC.md` contains the full design system and product spec for a web app that generates personalized travel magazines from user input — same editorial quality, any destination.

---

*Editorial voice: Finnish throughout, French and Italian for place names only. Built with Claude Code.*
