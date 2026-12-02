# DESIGN BLUEPRINT — DreamHouzz

This file is the VISUAL AUTHORITY for every section's layout, typography and colour.
CLAUDE.md and ANIMATION-KIT.md control animations. This file controls DESIGN.

**Rule: No two consecutive sections may share the same layout structure.**
If section 3 is "centred heading + content below", section 4 CANNOT be "centred heading + content below."

---

## PALETTE (use these exact values)

| Token          | Hex       | Use                              |
|----------------|-----------|----------------------------------|
| `--charcoal`   | `#1A1A1A` | Dark backgrounds                 |
| `--gold`       | `#D4A843` | Accent, numbers, highlights      |
| `--cream`      | `#F5F0E8` | Light backgrounds                |
| `--brass`      | `#A8894A` | Muted accent, hairlines          |
| `--graphite`   | `#2A2A2A` | Secondary dark                   |
| `--deep-moss`  | `#2C3E2D` | ONE feature section background   |
| `--warm-sand`  | `#E8DDD0` | ONE feature section background   |

---

## TYPOGRAPHY SCALE

Display (Cormorant Garamond):
- `--display-hero`: `clamp(56px, 9vw, 130px)` — hero headline only
- `--display-section`: `clamp(44px, 7vw, 96px)` — section headlines
- `--display-mega`: `clamp(72px, 14vw, 200px)` — giant numbers, one-word statements
- `--display-accent`: `clamp(36px, 5vw, 64px)` — sub-headlines

Body (Libre Franklin):
- `--body`: `18px`, line-height `1.7`
- `--body-small`: `14px`, letter-spacing `0.08em`, uppercase — labels/eyebrows
- `--body-large`: `clamp(18px, 2.5vw, 24px)` — lead paragraphs

**Every section headline must be at `--display-section` minimum.**
**Numbers that sell (45, 5, 0) must be at `--display-mega`.**

---

## SECTION 1 — HERO

**Background:** Full-bleed photo (best kitchen photo), NO solid colour.
**Layout:** Split — NOT centred.

```
┌──────────────────────────────────────────────┐
│                                              │
│  [DH logo top-left]          [nav top-right] │
│                                              │
│   LEFT 50%              │    RIGHT 50%       │
│                         │                    │
│   Eyebrow:              │   (photo fills     │
│   "JP NAGAR, BANGALORE" │    this half,      │
│   14px uppercase brass  │    full height,    │
│                         │    object-fit:     │
│   "Kitchens,            │    cover)          │
│    wardrobes            │                    │
│    and full homes."     │                    │
│   --display-hero        │                    │
│   color: white          │                    │
│                         │                    │
│   "Built in Bangalore   │                    │
│    in 45 days."         │                    │
│   --display-accent      │                    │
│   color: --gold         │                    │
│   font-style: italic    │                    │
│                         │                    │
│   Body text 2 lines     │                    │
│   max-width: 480px      │                    │
│                         │                    │
│   [CTA button]          │                    │
│   NO second button      │                    │
│                         │                    │
└──────────────────────────────────────────────┘
```

- Left half has `background: linear-gradient(90deg, #1A1A1A 55%, transparent 100%)` overlay so text is readable over the photo that bleeds from the right.
- Mobile: photo goes behind everything with dark overlay, text stacks full-width, padding `24px`.
- Min-height: `100vh`.
- The word "45 days" in the italic line is the only gold element.

---

## SECTION 2 — WHAT THEY DO (Services)

**Background:** `--cream` (`#F5F0E8`)
**Layout:** The word "interiors" dominates. NOT a centred paragraph layout.

```
┌──────────────────────────────────────────────┐
│                                              │
│   Eyebrow: "END-TO-END" --body-small brass   │
│                                              │
│   interiors.                                 │
│   ← --display-mega, Cormorant italic         │
│      fills almost full width                 │
│      color: --charcoal                       │
│                                              │
│   "From the first sketch                     │
│    to the last handle."                      │
│   ← --display-accent, regular weight         │
│      color: --brass                          │
│                                              │
│                                              │
│   ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌───┐ │
│   │Kitchens │ │Wardrobes│ │TV units │ │...│ │
│   │         │ │         │ │         │ │   │ │
│   │ photo   │ │ photo   │ │ photo   │ │   │ │
│   │ behind  │ │ behind  │ │ behind  │ │   │ │
│   │ text    │ │ text    │ │ text    │ │   │ │
│   └─────────┘ └─────────┘ └─────────┘ └───┘ │
│   ← horizontal scroll strip, NOT grid        │
│     each card: 280px wide, 360px tall        │
│     photo with dark overlay + white text     │
│     at bottom                                │
│                                              │
│   1px --brass hairline at bottom of section  │
│                                              │
└──────────────────────────────────────────────┘
```

- The word "interiors." must be ENORMOUS — `--display-mega`.
- Service cards are a horizontally scrolling strip (overflow-x: auto, no scrollbar), NOT a grid.
- If no individual service photos exist, use a single kitchen photo with dark overlay and just the text labels stacked.
- Mobile: "interiors." still fills width at `clamp(48px, 12vw, 100px)`.

---

## SECTION 3 — 3D BUILD (keep existing)

**Background:** `--charcoal` (`#1A1A1A`)
**Layout:** DO NOT CHANGE. Keep the existing pinned 3D build exactly as it is.
The animation, geometry, finish picker, step labels — all stay.

Only design tweak allowed:
- Section heading "A kitchen, assembled as you scroll." at `--display-section` (not smaller).
- Step labels (01 Carcass, 02 Countertop...) — number in `--gold`, label in white, description in `rgba(255,255,255,0.6)`.

---

## SECTION 4 — PROJECTS GALLERY

**Background:** `--graphite` (`#2A2A2A`) — slightly lighter than charcoal so it reads as a new section.
**Layout:** ASYMMETRIC MASONRY, not a uniform grid.

```
┌──────────────────────────────────────────────┐
│                                              │
│  "Eleven homes,              --display-section│
│   across Bangalore."         left-aligned    │
│                                              │
│  Subline: locations list     --body-small    │
│                                              │
│  ┌────────────────────┐ ┌──────────┐         │
│  │                    │ │          │         │
│  │   LARGE            │ │  SMALL   │         │
│  │   span 2 cols      │ │  1 col   │         │
│  │   aspect 16:10     │ │  1:1     │         │
│  │                    │ │          │         │
│  └────────────────────┘ └──────────┘         │
│  ┌──────────┐ ┌──────────┐ ┌────────────────┐│
│  │  SMALL   │ │  SMALL   │ │    LARGE       ││
│  │  1:1     │ │  3:4     │ │    span 2      ││
│  │          │ │          │ │    16:10        ││
│  └──────────┘ └──────────┘ └────────────────┘│
│                                              │
│  Pattern: [2col+1col] then [1col+1col+2col]  │
│  Alternating. Never all same size.           │
│                                              │
│  Photo labels: client name + location        │
│  Small white text over dark gradient at      │
│  bottom of each photo. NO gold borders,      │
│  NO separate label bars.                     │
│                                              │
│  gap: 6px (tight, editorial feel)            │
│                                              │
└──────────────────────────────────────────────┘
```

- Mobile: single column, alternating between full-width landscape and two half-width squares side by side.
- The "VISUALISATION" tags: small pill badge, top-right of photo, `background: rgba(212,168,67,0.85)`, `font-size: 11px`, `padding: 4px 10px`.

---

## SECTION 5 — PROMISES (Numbers)

**Background:** `--deep-moss` (`#2C3E2D`) — this is the DRAMATIC COLOUR SHIFT.
Not charcoal. Not cream. A new colour that makes the visitor feel something changed.
**Layout:** Numbers stacked VERTICALLY, each one a mini-section. NOT side by side.

```
┌──────────────────────────────────────────────┐
│  background: #2C3E2D                         │
│                                              │
│  Eyebrow: "WHAT DREAMHOUZZ PUTS IN WRITING" │
│  --body-small, --cream, letter-spacing 0.1em │
│                                              │
│  ┌──────────────────────────────────────────┐│
│  │                                          ││
│  │        45                                ││
│  │   --display-mega, --gold                 ││
│  │   font-size: clamp(80px, 16vw, 220px)   ││
│  │                                          ││
│  │   "days to installation"                 ││
│  │   --display-accent, --cream              ││
│  │                                          ││
│  │   Two-line explanation                   ││
│  │   --body, rgba(245,240,232,0.6)          ││
│  │   max-width: 560px                       ││
│  │                                          ││
│  └──────────────────────────────────────────┘│
│                                              │
│  1px hairline --brass, 120px wide, centered  │
│                                              │
│  ┌──────────────────────────────────────────┐│
│  │        5                                 ││
│  │   same treatment as above                ││
│  │   "year warranty"                        ││
│  └──────────────────────────────────────────┘│
│                                              │
│  1px hairline                                │
│                                              │
│  ┌──────────────────────────────────────────┐│
│  │        0                                 ││
│  │   "cost for annual maintenance"          ││
│  └──────────────────────────────────────────┘│
│                                              │
│  Each number block: text-align center        │
│  padding: 80px 0                             │
│                                              │
└──────────────────────────────────────────────┘
```

- The numbers 45, 5, 0 must be ENORMOUS — `--display-mega` at the larger end.
- This section's colour (#2C3E2D) appears NOWHERE else on the page.
- Mobile: numbers still huge, `clamp(64px, 20vw, 160px)`.

---

## SECTION 6 — PROCESS (Five Stages)

**Background:** `--cream` (`#F5F0E8`)
**Layout:** LEFT-RIGHT alternating, NOT five identical cards.

```
┌──────────────────────────────────────────────┐
│  background: #F5F0E8                         │
│                                              │
│  "Five stages,          --display-section    │
│   in their words."      left-aligned         │
│   "their" in italic gold                     │
│                                              │
│  ┌──────────────────────────────────────────┐│
│  │  01              │  "Meet & discuss"      ││
│  │  --display-mega  │  --display-accent      ││
│  │  --brass         │                        ││
│  │  opacity: 0.3    │  Body text             ││
│  │                  │  max-width: 480px      ││
│  │  LEFT 40%        │  RIGHT 60%             ││
│  └──────────────────────────────────────────┘│
│                                              │
│  ┌──────────────────────────────────────────┐│
│  │  "Design & agree"│  02                    ││
│  │  --display-accent│  --display-mega        ││
│  │                  │  --brass               ││
│  │  Body text       │  opacity: 0.3          ││
│  │                  │                        ││
│  │  LEFT 60%        │  RIGHT 40%             ││
│  └──────────────────────────────────────────┘│
│                                              │
│  Alternating: odd steps = number left,       │
│  even steps = number right.                  │
│  The big number is a background element,     │
│  nearly transparent (opacity 0.15–0.3).      │
│                                              │
│  Vertical 1px --brass line connects all 5    │
│  steps (position: absolute, left: 50%)       │
│  with a 6px dot at each step.                │
│                                              │
└──────────────────────────────────────────────┘
```

- Mobile: number goes above, full-width, then stage name + text below. No alternation on mobile.
- Each stage block: `padding: 60px 0`, separated by the vertical brass line.

---

## SECTION 7 — HARDWARE PARTNERS

**Background:** `--charcoal` (`#1A1A1A`)
**Layout:** Minimal — single horizontal strip. This is a BREATHING SECTION, short.

```
┌──────────────────────────────────────────────┐
│  background: #1A1A1A                         │
│  padding: 60px 0                             │
│                                              │
│  Eyebrow: "HARDWARE & SURFACES"              │
│  --body-small, --brass, centered             │
│                                              │
│  [Hettich] [Häfele] [Aristo] [Greenlam]      │
│  logos in a single row, grayscale,           │
│  opacity: 0.5, centered                     │
│  gap: 48px                                   │
│  max logo height: 28px                       │
│                                              │
│  Total section height: ~180px max            │
│  This section is INTENTIONALLY SHORT.        │
│  It's a palette cleanser, not a feature.     │
│                                              │
└──────────────────────────────────────────────┘
```

- Mobile: 2×2 grid of logos if 4 logos, or single row if they fit.
- NO heading beyond the eyebrow. NO descriptive text.

---

## SECTION 8 — CLIENT REVIEWS

**Background:** `--warm-sand` (`#E8DDD0`) — another unique colour. NOT cream, NOT charcoal.
**Layout:** ONE review visible at a time, large quote typography. NOT cards side by side.

```
┌──────────────────────────────────────────────┐
│  background: #E8DDD0                         │
│                                              │
│  Eyebrow: "FOUR CLIENTS, IN THEIR OWN WORDS"│
│  --body-small, --charcoal, centered          │
│                                              │
│  Giant opening quotation mark                │
│  ", --display-mega, --brass, opacity: 0.2    │
│  position: absolute, top of quote area       │
│                                              │
│  "We enjoyed the process of seeing our       │
│   dream home take shape."                    │
│  --display-accent, --charcoal                │
│  font-style: italic                          │
│  text-align: center                          │
│  max-width: 720px, margin: auto              │
│                                              │
│  — MR. JAGADEESH, DSP                        │
│  --body-small, --brass                       │
│                                              │
│  [dot] [dot] [dot] [dot]  ← pagination dots  │
│  current dot: --gold, others: --brass 0.3   │
│                                              │
│  Auto-advances every 6s, draggable           │
│  NO card borders, NO card backgrounds        │
│                                              │
│  min-height: 60vh so it feels spacious       │
│                                              │
└──────────────────────────────────────────────┘
```

- Each review is a full-section takeover — one review fills the section.
- Short reviews get `--display-accent` (larger text). Long reviews get `--body-large`.
- The giant `"` mark is decorative, behind the text.
- Mobile: same layout, text size drops to `clamp(20px, 5vw, 36px)`.

---

## SECTION 9 — CONTACT CTA

**Background:** `--charcoal` (`#1A1A1A`)
**Layout:** Split — big headline left, form right. NOT centred stack.

```
┌──────────────────────────────────────────────┐
│  background: #1A1A1A                         │
│                                              │
│  LEFT 45%                │  RIGHT 55%        │
│                          │                   │
│  "Tell them what         │  [Name input]     │
│   you're building."      │  [Phone input]    │
│  --display-section       │  [Message input]  │
│  color: --cream          │                   │
│  "building" in italic    │  [Send enquiry]   │
│  --gold                  │  button: bg --gold │
│                          │  color: --charcoal│
│  Body: "A flat, one      │                   │
│  kitchen, or a single    │  Below form:      │
│  wardrobe..."            │  Phone number     │
│  --body, cream 0.6       │  Email            │
│                          │  Hours            │
│                          │                   │
└──────────────────────────────────────────────┘
```

- Form inputs: transparent background, `border-bottom: 1px solid rgba(245,240,232,0.2)`, white text. NO box borders.
- Mobile: headline stacks on top, form below, full width.

---

## SECTION 10 — FOOTER

**Background:** `--graphite` (`#2A2A2A`) with a `border-top: 1px solid --brass`.
**Layout:** Three columns — compact, NO large elements.

```
┌──────────────────────────────────────────────┐
│  1px --brass border-top                      │
│  background: #2A2A2A                         │
│  padding: 48px 0 24px                        │
│                                              │
│  COL 1: DH logo +       COL 2: address,     │
│  one-line tagline        map link            │
│                                              │
│  COL 3: phone, email, social links           │
│                                              │
│  Founders photo: circular, 80px diameter,    │
│  grayscale, in col 3 or beside tagline       │
│                                              │
│  Bottom bar:                                 │
│  "© 2024 DreamHouzz" left                    │
│  "Interior design · Bangalore" right         │
│  --body-small, cream 0.4                     │
│                                              │
│  Total height: ~200px. Keep it TIGHT.        │
│                                              │
└──────────────────────────────────────────────┘
```

---

## SECTION-TO-SECTION BACKGROUND SEQUENCE

This is the colour story the visitor experiences scrolling down:

1. **Hero** — Photo + dark overlay → immersive
2. **Services** — `#F5F0E8` cream → bright, airy, RELIEF
3. **3D Build** — `#1A1A1A` charcoal → cinematic, focused
4. **Projects** — `#2A2A2A` graphite → slightly lighter, gallery feel
5. **Promises** — `#2C3E2D` deep moss → THE SURPRISE. New colour = new mood
6. **Process** — `#F5F0E8` cream → back to light, readable
7. **Partners** — `#1A1A1A` charcoal → short dark breath
8. **Reviews** — `#E8DDD0` warm sand → NOT the same cream. Warmer, different
9. **Contact** — `#1A1A1A` charcoal → closing dark
10. **Footer** — `#2A2A2A` graphite → barely different, end

**No two adjacent sections may have the same background colour.**

---

## WHAT MAKES THIS DIFFERENT FROM EVERY OTHER INTERIORS SITE

The visitor should be able to describe three things:

1. "The numbers were HUGE — 45 days in this deep green section"
2. "You could change the kitchen colour and watch it build"  
3. "Every section felt like turning a page — different colour, different layout"

If the finished site doesn't deliver all three, it's not done.
