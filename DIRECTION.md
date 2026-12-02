# DIRECTION.md — DreamHouzz rebuild

Single-page rebuild of https://dreamhouzz.co.in/ (DreamHouzz, Architecture & Interiors,
JP Nagar 7th Phase, Bangalore). Brand kept, 2018 WordPress template killed.

## 1. References — one clause each

1. **dreamhouzz.co.in** — the brand only: the DH monogram, the "Architecture & Interiors"
   lockup, and the amber-gold-on-charcoal pairing their logo already uses.
2. **living-space-three.vercel.app** — the scroll-scrubbed 3D build: an object that
   assembles step by step while the section is held on screen.
3. **eat-move-rest-concept.netlify.app** — the narrative spine: each section gets its own
   background colour and its own structure, so no two read the same.

## 2. What this site feels like

Walking through a friend's newly finished flat in Bangalore — the cabinets close softly,
the counter is real stone, and the light strip under the uppers makes you want to cook.

## 3. Type and colour

- **Display:** Cormorant Garamond (Google Fonts) — 300/400/600, large sizes only.
- **Body:** Libre Franklin (Google Fonts) — 400/500/600.
- Checked against LESSONS.md: not used on Bhumi (Fraunces/Instrument Sans),
  Mangesh (Bricolage/Figtree), Harsiddhi (Young Serif/Hanken Grotesk) or
  Living Space (Big Shoulders/Public Sans). No conflict.

| Role | Hex |
|---|---|
| Deep charcoal — page background, hero scrim, build section | `#1A1A1A` |
| Amber gold — primary accent, numerals, rails, focus ring | `#D4A843` |
| Warm cream — light sections, body text on dark | `#F5F0E8` |
| Muted brass — hairlines, borders, secondary accent | `#A8894A` |
| Soft graphite — gallery bed, form bed, card surfaces | `#2A2A2A` |

Derived from DreamHouzz's existing gold-on-dark scheme. Not changed.

## 4. Signature move

**The scroll-scrubbed 3D kitchen build.** The section is held on screen and a kitchen
assembles in five stages as you scroll: carcass boxes → countertop slab → shutter fronts
→ handles and a brass edge reveal → the under-cabinet light strip. A finish picker
(Warm oak / Charcoal / Marble white / Clove) re-skins the shutters live. A gold rail on
the right fills as the build completes.

## 5. Static motif (new — must differ from earlier sites)

**The brass reveal line.** A 1px `#A8894A` hairline that stops short of its container and
ends in a 6px solid amber square — the shadow-gap detail you get where a worktop meets a
shutter. Used as the section divider and under the display headings. Distinct from
Mangesh's LED glow (that one was a soft gradient; this is a hard hairline + tick).

## 6. Page order (no two sections share a structure)

| # | Section | Background | Structure |
|---|---|---|---|
| 1 | Hero | Photo + charcoal scrim | Full-bleed photo, content pinned bottom-left, no form, no eyebrow |
| 2 | What they do | Cream | Dramatically sparse — one sentence at 5× heading size, then an inline run of trades |
| 3 | 3D kitchen build | Charcoal | Pinned split: step list left, canvas + gold rail right, finish picker below |
| 4 | Projects | Graphite | Dense asymmetric grid, mixed spans, tight gutters, click-to-enlarge |
| 5 | Promises | Charcoal | Asymmetric stagger — 45 / 5 / 0 at display scale, diagonal, not columns |
| 6 | How it works | Cream | Horizontal brass timeline, stations alternating above/below the rule |
| 7 | Partners | Cream | Short muted logo strip, greyscale, small |
| 8 | Reviews | Graphite | Four reviews, four different treatments — lead pull-quote, offset pair, inset |
| 9 | Enquiry | Charcoal | Two-column: form left, contact block right |
| 10 | Footer | Charcoal | Light logo, address block, working socials, map link |

## 7. Content — all real, extracted from dreamhouzz.co.in

- **Phone** +91 7795749218 · **Email** contact@dreamhouzz.co.in
- **Address** No 641, 1st floor, 1st cross, RBI Layout, JP Nagar 7th Phase, Bangalore 560078
- **Founders** Girish and Suresh, brothers, 10+ years (About page)
- **Services** Interior Design · Modular Kitchen · Wardrobe · Entertainment Unit
- **Wardrobe types named on their site** sliding, openable, walk-in, with dressing table
- **Entertainment unit** TV units, bar unit, crockery unit
- **Process** Meet & Discuss → Design & Agree → Production → Installation → After Care
- **Promises** 5-year warranty · 45-day installation · free consultation · free annual maintenance
- **Partners (six, not five — Greenlam is on the strip too)** Hettich, Häfele, Ebco,
  Merino Laminates, Aristo India, Greenlam Laminates
- **Reviews (4, verbatim)** Mr. Jagadeesh (DSP) · Mr. Kumar swamy (Hebbal) ·
  Mr. Sunil (JP Nagar) · Mr. Sourav (Concorde Epitome)
- **Projects (11 named)** Dr. K Mohan (Kanakapura Road), Mr. Jayakrishna (Indiranagar),
  Mr. Mahadevan (Hebbal), Mr. Srinivas (JP Nagar), Mr. Sudarshan (Jayanagar),
  Mr. Sunil (JP Nagar 8th Phase), Mr. Vinayak (BTM Layout), Mrs Lakshmi (Brigade Palmeria),
  Mrs Lakshmi (Mantri Primus Reflection, Kanakapura), Pooja Singh (Concorde Epitome)
- **Socials that work** facebook.com/DreamHouzzInteriors, instagram.com/dreamhouzzinteriors
  (the existing footer's Twitter link points at bare `twitter.com/` — dropped)

## 8. Photo honesty — flags for the client

Their site mixes real site photography with 3D visualisations. Captioned accordingly:
photos that are plainly camera work carry the project name alone; images that read as CG
renders (flawless light, no real reflections, nothing real through the windows) carry a
small `visualisation` tag.

- **Camera photos:** Mr. Srinivas (JP Nagar) — nine of them, the largest real set, so it
  gets the most space; Mr. Sunil (JP Nagar 8th Phase) — two; Pooja Singh (Concorde Epitome).
- **Read as 3D visualisations:** Dr. K Mohan, Mr. Jayakrishna, Mr. Mahadevan,
  Mr. Sudarshan, Mr. Vinayak, both Mrs Lakshmi sets, the bedroom set, the villa elevation.
  **Question for the client:** confirm which of these are renders, and whether any have
  been built — if built, send the site photos and the tag comes off.
- **Dropped — not theirs:** `jason-briscoe-1561468-unsplash.jpg` (an Unsplash stock photo,
  shown on their Projects page as "Mrs Lakshmi at Mantri Primus Reflection") and three
  files named `…-Interior-Apartment-Scene-Sketchup-Model-Free-Download-….jpg` (downloaded
  SketchUp scenes). Presenting either as DreamHouzz's work would be a fabrication.
- **Cropped:** Pooja Singh (Concorde Epitome) — the original has an identifiable child on
  the bed. Cropped to the window seat and wardrobe run. **Question for the client:**
  do you have permission to publish the full frame?
- Their own `DREAMHOUZZ` watermark is baked into many files and has been left alone.

## 9. Labelled gaps — not on the site, so not on the page

Google rating and review count (no listing data on the site), years in business as a
number, price ranges, areas served list, showroom vs office, WhatsApp number, YouTube,
working hours beyond "08:00–18:00" in the old header bar.

## 10. 3D finish set — sampled from their own photos

| Finish | Hex | Taken from |
|---|---|---|
| Warm oak | `#C2A06B` | Srinivas wardrobe run, oak-laminate shutters |
| Charcoal | `#3A3A3A` | Vinayak living-room panelling |
| Marble white | `#E8E4DF` | Srinivas kitchen gloss shutters |
| Clove | `#5C3D2E` | Mahadevan hinged-wardrobe veneer |

Countertop in the 3D scene is dark granite `#2E2B28`, sampled from the Srinivas kitchen
worktop (the hero photo). Marble veins stay at alpha ≤ .4 per LESSONS.md.
