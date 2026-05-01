# LOVEABLE APP SPEC — Travel Magazine Generator

## What This Is

A web application that generates a personalized travel magazine in PDF format. The user inputs trip details (destinations, restaurants, routes, images, names, dates) and the app produces a 20-page Condé Nast-quality editorial magazine.

Reference: `/Users/macesko/nizza/riviera-v3.html` + `/Users/macesko/nizza/css/magazine.css`

---

## 1. DESIGN SYSTEM

### 1.1 Color Palette

```css
--ivory:  #FAF6EE   /* page background */
--ink:    #161613   /* body text */
--rouge:  #B2402A   /* primary accent: headings, pull quotes, eyebrows, drop caps */
--bleu:   #1E3A5C   /* secondary accent: numbers, mile markers */
--sable:  #ECE3CD   /* box backgrounds, map page background */
--line:   #C9BFA6   /* subtle dividers */
```

### 1.2 Fonts (Google Fonts)

| Role | Font | Size | Weight | Notes |
|---|---|---|---|---|
| Masthead/cover | Bodoni Moda | 72pt | 900 | `font-variation-settings: 'opsz' 96`, uppercase |
| Section headings | Bodoni Moda | 34pt | 900 | `opsz 48` |
| Subheading | Bodoni Moda | 22pt | 500 italic | `opsz 24` |
| Eyebrow | Manrope | 8pt | 500 | `letter-spacing: 0.28em`, uppercase, rouge |
| Deck | Fraunces | 12pt | 300 | `opsz 14` |
| Body | Fraunces | 9-10pt | 400 | `opsz 11`, `line-height: 1.55-2.0` |
| Pull quote | Bodoni Moda | 13-26pt | 500 italic | rouge, `border-bottom: 1.5px solid rouge` |
| Pull quote sm | Bodoni Moda | 13-18pt | 500 italic | rouge, `border-bottom: 1px solid rouge` |
| Drop cap | Bodoni Moda | 52pt | 900 | `float: left`, rouge |
| Caption | Manrope | 7-8pt | 400 | `letter-spacing: 0.04em` |
| Folio | Manrope | 8pt | 300 | `letter-spacing: 0.2em` |
| Callout title | Manrope | 7pt | 600 | `letter-spacing: 0.2em`, uppercase, rouge |
| Callout body | Fraunces | 8pt | 400 | `opsz 9` |

Google Fonts import:
```
https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..900;1,6..96,400..900&family=Fraunces:ital,opsz,wght@0,9..144,300..900;1,9..144,300..900&family=Manrope:wght@300;400;500;600&display=swap
```

### 1.3 Page Geometry

```
Page size: 210mm × 297mm (A4)
Bleed: 3mm per side (print version: 216mm × 303mm)
Margins:
  - Top: 22-24mm
  - Bottom: 14-26mm (varies by page type)
  - Outside: 18-20mm
  - Inside: 15mm
Baseline grid: 6pt
Column grid: 12-column (available, not mandatory)
```

### 1.4 Rules

**NEVER:**
- Gradient backgrounds (except on images for text readability)
- Border-radius on headings/images/boxes
- Emoji
- Inter, Roboto, Arial, system-ui
- Lorem ipsum

**ALWAYS:**
- `object-fit: cover` on images
- `font-variation-settings: 'opsz'` for Bodoni/Fraunces
- `page-break-after: always` between pages
- Rouge sparingly — only in headings, pull quotes, eyebrows, drop caps

---

## 2. PAGE TYPES (11 types)

### Type A: COVER (S1)
Full-bleed hero image, 3 layers:
1. `img.hero-full` (z-index 1)
2. `.grad-top` + `.grad-bottom` (z-index 2)
3. Text (z-index 3):
   - Top bar: issue info (Manrope 7pt, left + right)
   - Masthead: magazine name on one line (Bodoni 72pt, 900, centered)
   - Subtitle: "Travel & Road Trip Guide" (Manrope 8pt)
   - Left coverlines: small teaser headlines (eyebrow + Bodoni 12-14pt)
   - Right feature: large italic headline (Bodoni 26pt italic)
   - Bottom left: names + main headline (Bodoni 36pt + 28pt italic)
   - Bottom right: date + route

### Type B: MAP (S2)
Background: `--sable`. Content:
- Centered title (Bodoni italic)
- Subtitle (Bodoni italic smaller, black)
- Map image (`<img>`, user provides or auto-generated)
- Legend (days color-coded)
- Google Maps routes (Fraunces 7.5pt)
- La distribution (names + roles)
- Summary italic (Fraunces 9pt)

### Type C: INTRO/FOREWORD (S3)
- Eyebrow at top
- Drop cap, Fraunces body text
- Image band in middle (landscape, `height: 200px`, `object-fit: cover`)
- Day structure at bottom: Roman numerals (Bodoni 24pt bleu) + days (Manrope eyebrow rouge) + routes (Fraunces 8pt)

### Type D: HERO IMAGE PAGE (S4, S7, S9, S12, S15)
Full-bleed image, text at bottom with gradient:
- `.hero-full` image
- `.hero-text-bottom`: gradient + eyebrow + title (Bodoni 36-38pt white) + deck (Fraunces 9pt)
- Or just caption at bottom left

**Variant D2: POSTER PAGE** (like Corniche d'Or vintage poster)
- Full-bleed image/poster
- Small text at bottom in black (on sand area)

### Type E: TEXT PAGE (S5, S6, S13, S17)
Multiple variants:

**E1: Asymmetric** (text + image sidebar)
- Text on left (flex: 3)
- Image on right as vertical sidebar (flex: 1.5-2)
- Pull quote + callouts at bottom

**E2: Image band + text** (S6 Polygone)
- `.img-band` at top (42% height)
- Text below, generous spacing (`line-height: 1.75`)
- Callout at bottom (`position: absolute; bottom: 0`)

**E3: Float layout** (S13 Sanremo, S10 Monaco)
- Image floats (`float: right/left`) inside text
- Text wraps around image
- Casino image overlaps header area (`margin-top: -18mm`)

### Type F: GRACE KELLY PAGE (S8) — special layout
- Large pull quote at top (Bodoni 22pt italic rouge)
- Two columns: text on left (flex: 3), images on right (flex: 2)
- Chronology in sable box (years in rouge bold)
- Princess Grace image in center
- Èze callout at bottom

### Type G: MONACO PAGE (S10) — special layout
- Harbor image header (40%)
- Title on image with gradient
- Casino image floats right, overlaps into header area
- Text wraps around
- Condamine image at bottom left (position: absolute)
- Captions in Bodoni italic 7pt

### Type H: MENTON PAGE (S11) — colorful
- Background: `#faf5e0` (warm)
- Lemon image full bleed at top (28%)
- Title on image with gradient
- Text on left, vintage poster on right (`transform: rotate(1.5deg)`)
- Bottom: three sections side by side (image + text sable + image)

### Type I: THREE STOPS (S16)
- Hero image at top (55%)
- Ivory box on image, top left
- Rouge box on image, bottom right
- Three columns side by side: Roman numerals (36pt bleu), titles, descriptions
- Callout + pull quote at bottom side by side

### Type J: ADDRESS BOOK + SOUNDTRACK (S19)
- Two-column address book (7pt, column-count: 2)
- Rule as separator
- Soundtrack + Notes side by side
- QR code at bottom of Notes column

### Type K: STILL GOING (S20) — last page
- French quote at top (Bodoni 28pt italic rouge)
- "How it begun." heading
- Photo frame: `transform: rotate(-1.2deg)`, sepia filter, shadow
- "Still going strong." rouge italic
- Names + place + date
- "— FIN —" at very bottom

---

## 3. SPREAD LOGIC (20 pages)

```
Cover (S1)        — always alone, right page
S2  | S3          — map (left) | intro (right, "arrival page")
S4  | S5          — hero image (left) | text (right)
S6  | S7          — text (left) | hero image (right) OR hero (left) | text (right)
S8  | S9          — special page (left) | hero image (right)
S10 | S11         — Monaco (left) | Menton (right)
S12 | S13         — hero image (left) | text (right)
S14 | S15         — text (left) | hero/poster (right)
S16 | S17         — stops (left) | text + images (right)
S18 | S19         — Lentement (left) | Address Book (right)
S20               — Still Going (last page)
```

**Rule:** Hero image pages on left (even), text on right. Intro/foreword on right side.

---

## 4. USER INPUT DATA

### 4.1 Basic Info
```json
{
  "magazine_name": "KATTO AUKI",
  "subtitle": "Travel & Road Trip Guide",
  "issue": "Spring / Summer 2026",
  "edition": "Escape Edition",
  "travelers": [
    {"name": "Esko", "role": "le pilote"},
    {"name": "Nina", "role": "la DJ"},
    {"name": "Nita", "role": "la navigatrice"}
  ],
  "dates": "6.–9. mai 2026",
  "car": "Mini Cooper Cabriolet",
  "home_base": "Nice",
  "destinations": ["Nice", "Monaco", "Sanremo", "Cannes", "Saint-Tropez"]
}
```

### 4.2 Days
```json
{
  "days": [
    {
      "number": "I",
      "day_name": "WEDNESDAY",
      "title": "L'arrivée",
      "route": "Nice → Vieux Nice → La Merenda → Polygone Riviera",
      "hero_image": "day1-hero.jpg",
      "body_text": "...",
      "restaurants": [...],
      "sights": [...],
      "pull_quote": "..."
    }
  ]
}
```

### 4.3 Restaurants
```json
{
  "name": "La Merenda",
  "address": "4 Rue Raoul Bosio, 06300 Nice",
  "phone": null,
  "price": "€€",
  "notes": "No phone, cash only",
  "maps_query": "La Merenda, Nice"
}
```

### 4.4 Images (user uploads)
| Image Type | Orientation | Min Size | Usage |
|---|---|---|---|
| Cover hero | Portrait | 2400×3200 | S1 full bleed |
| Day hero | Landscape OR Portrait | 2400×1600+ | Full page image |
| Text image | Landscape | 1200×800 | Floats inside text |
| Food image | Landscape | 1200×800 | Floats or inline |
| Person image | Portrait | 800×1000 | Sidebar, small |
| Map | Landscape | 1340×615+ | S2 map image |
| Friends photo | Landscape | 1080×590+ | S20 sepia frame |

### 4.5 Soundtrack
```json
{
  "days": [
    {
      "title": "wednesday · arrival",
      "tracks": [
        {"artist": "Françoise Hardy", "song": "Tous les garçons et les filles"}
      ]
    }
  ]
}
```

---

## 5. COMPONENTS (HTML)

### 5.1 Callout
```html
<div class="callout">
  <div class="callout-title">TITLE</div>
  <div class="callout-body">Address · Price · Maps: <em>query</em></div>
</div>
```

### 5.2 Pull Quote
```html
<div class="pull-quote">Quote text here.</div>
<!-- or smaller: -->
<div class="pull-quote-sm">Quote text here.</div>
```

### 5.3 Drop Cap
```html
<p class="drop-cap">First paragraph here...</p>
```

### 5.4 Eyebrow
```html
<div class="eyebrow">— wednesday · day I —</div>
```

### 5.5 Hero Full Bleed
```html
<div class="page page--dark">
  <img class="hero-full" src="image.jpg" style="object-position: 50% 30%;">
  <div class="grad-top"></div>
  <div class="grad-bottom"></div>
  <div class="hero-text-bottom">
    <div class="eyebrow" style="color: rgba(255,255,255,0.7);">— eyebrow —</div>
    <div class="t-section" style="color: white;">Title</div>
  </div>
</div>
```

### 5.6 Image Band (top image strip)
```html
<div class="img-band">
  <img src="image.jpg" style="object-position: 50% 35%;">
</div>
```

### 5.7 Float Image (floats inside text)
```html
<div style="float: right; width: 42%; margin: 0 0 12px 14px; box-shadow: 0 4px 18px rgba(0,0,0,0.10);">
  <img src="image.jpg" style="width: 100%; display: block;">
  <div style="font-family: var(--font-display); font-size: 7pt; font-style: italic; color: #999;">Caption</div>
</div>
```

### 5.8 Mile Marker
```html
<div class="mile">
  <div class="mile-num">I</div>
  <div>
    <div class="mile-title">Stop name</div>
    <div class="mile-text">Description...<br><span class="addr-maps">Maps: query</span></div>
  </div>
</div>
```

### 5.9 Photo Frame (Still Going)
```html
<div class="photo-frame">
  <img src="friends.jpg" style="width: 140mm;">
</div>
```

### 5.10 Address Entry
```html
<div class="addr-entry">
  <div class="addr-name">Restaurant name</div>
  <div class="addr-detail">Address · Phone · Price</div>
  <div class="addr-maps">Maps: query</div>
</div>
```

### 5.11 Ivory Box (text over image)
```html
<div style="position: absolute; top: 14mm; left: 16mm; max-width: 46%; background: rgba(250,246,238,0.88); padding: 12px 16px;">
  <div class="body">Text here...</div>
</div>
```

### 5.12 Rouge Box (text over image)
```html
<div style="position: absolute; bottom: 8mm; right: 16mm; max-width: 44%; background: rgba(178,64,42,0.90); padding: 10px 14px;">
  <div style="font-family: var(--font-display); font-size: 13pt; font-style: italic; color: white;">Text</div>
</div>
```

---

## 6. PDF GENERATION

### Playwright (Node.js or Python)

```python
import asyncio
from playwright.async_api import async_playwright

async def generate_pdf(html_path, pdf_path):
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=['--font-render-hinting=none'])
        page = await browser.new_page(viewport={"width": 794, "height": 1123})
        await page.goto(f"file://{html_path}", wait_until="networkidle")
        await page.evaluate("() => document.fonts.ready")
        await page.wait_for_timeout(4000)
        
        await page.pdf(
            path=pdf_path,
            width="210mm",
            height="297mm",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            tagged=True,
        )
        await browser.close()
```

### Bleed version (for print)
Same but `width="216mm"`, `height="303mm"` with CSS overrides:
```css
@page { size: 216mm 303mm; }
.page { width: 216mm; height: 303mm; padding: 3mm; }
```

---

## 7. KEY DESIGN PRINCIPLES

1. **What you leave out matters as much as what you include** — Condé Nast principle
2. **Editorial rhythm like a road trip:** open road → arrival → intimacy → departure
3. **Every spread is a unit** — left and right pages talk to each other
4. **Rouge sparingly** — only for accents, never in body text
5. **Images dominate** — text gets space, not the other way around
6. **Floating images** — `float` inside text creates editorial feel
7. **Typographic hierarchy is non-negotiable** — eyebrow < deck < heading < body
8. **White space is a design element** — don't fill everything
9. **Different layout for every page** — never repeat the same pattern
10. **This is a gift** — it must feel made with love, not generated

---

## 8. SOUNDTRACK (default playlist)

```json
{
  "playlist_name": "KATTO AUKI · Côte d'Azur · Mai 2026",
  "description": "Four days, three friends, two coastlines and one convertible.",
  "days": [
    {
      "title": "wednesday · arrival",
      "tracks": [
        {"artist": "Françoise Hardy", "song": "Tous les garçons et les filles"},
        {"artist": "Charlotte Gainsbourg", "song": "Heaven Can Wait"},
        {"artist": "Serge Gainsbourg", "song": "La Décadanse"}
      ]
    },
    {
      "title": "thursday · grande corniche",
      "tracks": [
        {"artist": "Paolo Conte", "song": "Via con me"},
        {"artist": "Mina", "song": "Tintarella di luna"},
        {"artist": "Ennio Morricone", "song": "Chi Mai"},
        {"artist": "Dalida", "song": "Paroles paroles"}
      ]
    },
    {
      "title": "friday · corniche d'or",
      "tracks": [
        {"artist": "Air", "song": "La femme d'argent"},
        {"artist": "Phoenix", "song": "Lisztomania"},
        {"artist": "Stereolab", "song": "French Disko"},
        {"artist": "Khruangbin", "song": "Maria También"}
      ]
    },
    {
      "title": "saturday · departure",
      "tracks": [
        {"artist": "Yann Tiersen", "song": "La Valse d'Amélie"},
        {"artist": "Françoise Hardy", "song": "Le temps de l'amour"}
      ]
    }
  ]
}
```

---

## 9. JOURNEY MAP (Google Maps Integration)

### 9.1 Functionality
User inputs the trip route (departure, destinations, dates). The app:
1. Fetches route data, distances, and drive times from Google Maps / Places API
2. Auto-generates an SVG or image map of the route
3. Marks stops, cities, and daily routes in different colors
4. Places the map on page S2

### 9.2 Google APIs
```
- Directions API: routes, drive times, distances
- Places API: restaurant search, reviews, addresses, opening hours
- Static Maps API: map image generation OR
- Maps JavaScript API: interactive map for screenshot
```

### 9.3 Map Data Structure
```json
{
  "journey": {
    "days": [
      {
        "day": "WED",
        "color": "#C9BFA6",
        "style": "dashed",
        "waypoints": [
          {"name": "Nice Côte d'Azur Airport", "lat": 43.665, "lon": 7.215},
          {"name": "La Merenda, Nice", "lat": 43.696, "lon": 7.275},
          {"name": "Polygone Riviera, Cagnes-sur-Mer", "lat": 43.664, "lon": 7.149}
        ]
      },
      {
        "day": "THU",
        "color": "#B2402A",
        "style": "dashed",
        "waypoints": [...]
      },
      {
        "day": "FRI",
        "color": "#1E3A5C",
        "style": "solid",
        "waypoints": [...]
      }
    ]
  }
}
```

### 9.4 Map Style
- Not default Google Maps style — editorial: sable background, soft colors
- Use Google Maps Static API custom styles OR generate SVG from coordinates
- Fonts on map: Manrope (cities) + Bodoni Moda italic (sea, countries)
- Compass rose in bottom right corner

---

## 10. RESTAURANT RECOMMENDATIONS (AI + Google Places)

### 10.1 Functionality
User inputs preferences, app suggests restaurants:

```json
{
  "preferences": {
    "budget": "€€",
    "cuisine_likes": ["italian", "provencal", "asian"],
    "cuisine_dislikes": ["seafood"],
    "dietary": ["no_shellfish"],
    "style": ["hidden_gem", "local_favorite", "terrace"],
    "meal_types": ["lunch", "dinner"]
  }
}
```

### 10.2 Search Logic
1. Fetch restaurants from Google Places API in destination cities
2. Filter by preferences (budget, cuisine, restrictions)
3. Prioritize: high rating (4.2+), many reviews, "hidden gem" type
4. AI generates a short editorial description for each restaurant in Condé Nast style
5. Add addresses, Maps links, opening hours, price level

### 10.3 Restaurant Data
```json
{
  "name": "La Merenda",
  "address": "4 Rue Raoul Bosio, 06300 Nice",
  "phone": null,
  "price_level": "€€",
  "rating": 4.5,
  "cuisine": "niçoise",
  "maps_url": "https://maps.google.com/?q=La+Merenda+Nice",
  "description": "Ten tables, paper tablecloths, no phone. Le Stanc left two Michelin stars for this.",
  "tips": "Cash only. Knock on the door.",
  "day": "WED",
  "meal": "lunch"
}
```

### 10.4 Address Book Page (S19)
Restaurants and places grouped by day:
- Day as eyebrow header (WEDNESDAY · NICE & CAGNES)
- Each place: name (Bodoni 10pt bold) + address + details (Fraunces 7pt)
- Maps link for each
- Two columns (column-count: 2)

---

## 11. REFERENCE FILES

- `riviera-v3.html` — full magazine HTML (20 pages)
- `css/magazine.css` — design system CSS
- `gen-print-final.py` — PDF generation trim + bleed
- `images/` — all images
- `COPY-APPROVED.md` — approved texts
