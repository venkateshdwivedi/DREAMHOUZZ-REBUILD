---
description: "Scroll-driven animations for single-page HTML sites using GSAP ScrollTrigger (CDN) and Lenis smooth scroll. Use when building any scroll-based animation, parallax, pinning, scrubbing, reveal, or smooth scroll effect."
---

# Scroll Craft — Animation Implementation

## When this skill activates

Any time the task involves: scroll animation, parallax, pin a section, scrub animation,
reveal on scroll, smooth scrolling, scroll-driven motion, GSAP, ScrollTrigger, Lenis.

## First: read ANIMATION-KIT.md

If the project folder contains ANIMATION-KIT.md, **stop and read it now.** It has the
exact working code blocks for every animation pattern on the page. Copy those blocks,
adapt colours and content to match DIRECTION.md, and wire them in.

This skill provides rules and guardrails. ANIMATION-KIT.md provides the actual code.
When both exist, ANIMATION-KIT.md's code wins over examples in this skill.

## Stack — CDN script tags, no bundler

These sites are single-page HTML files. No npm, no bundler, no import statements.
Load everything via CDN `<script>` tags in `<head>`:

```html
<!-- GSAP + ScrollTrigger -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>

<!-- Lenis smooth scroll -->
<script src="https://unpkg.com/lenis@1.1.18/dist/lenis.min.js"></script>

<!-- Three.js (only if the page has a 3D build section) -->
<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>
```

All animation code goes inside `(function() { ... })();` IIFEs in a `<script>` tag
before `</body>`. Never use `import` or `require`.

## Stack choices — GSAP first

**GSAP ScrollTrigger is the first choice for all scroll animations.** Not CSS
`animation-timeline: scroll()` — browser support is too thin and the API is too
limited for pinning, scrubbing, and coordinated timelines.

Use GSAP for: reveals, pinning, scrubbing, progress bars, header shrink, count-ups,
clip-path reveals — everything.

CSS transitions are fine for hover states and simple class-toggle changes (the header
shrink padding, for example). But scroll-triggered animation = GSAP.

## How many animations per page

Follow what CLAUDE.md and ANIMATION-KIT.md specify. A showcase/portfolio build
typically has 5–7 animation patterns working together:

1. Lenis smooth scroll (desktop only)
2. A pinned scroll-scrubbed centrepiece (3D build or showcase crossfade)
3. Heading reveals (h2 only)
4. Number count-ups (real data only)
5. One clip-path photo reveal
6. Scroll progress bar (desktop only)
7. Header shrink on scroll (desktop only)

Each pattern runs independently. They are NOT "one moment" — they are the full
animation set for the page. Implement ALL of them, not just one.

The rule is: **every pattern on the list gets implemented.** If ANIMATION-KIT.md
lists 7 patterns, the page ships with 7 patterns working.

## Rules — always follow

1. **Only animate `transform` and `opacity`.** Never animate width, height, top, left,
   margin, padding, border-radius, or box-shadow on scroll — they cause layout recalc.

2. **Respect reduced motion:**
   ```js
   const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
   if (prefersReduced) {
     // Skip scroll animations, show content in its final state immediately
     gsap.set('.animated-element', { opacity: 1, y: 0 });
   }
   ```

3. **Never hide readable text behind scroll progress.** Body copy must be visible
   in the initial render. Animation can enhance how someone arrives at it, but
   the content must be there if ScrollTrigger fails to load.

4. **Always set explicit `start` and `end`.** Never rely on ScrollTrigger defaults.

5. **Test at 320px width.** Pin heights and scrub distances often break on small screens.
   Use `ScrollTrigger.matchMedia` to adjust or disable on mobile:
   ```js
   ScrollTrigger.matchMedia({
     '(min-width: 768px)': function () {
       // desktop animations here
     },
     '(max-width: 767px)': function () {
       // simpler or no animations for mobile
     },
   });
   ```

6. **`scrub: true` vs `scrub: <number>`:** `true` = instant (follows scroll exactly).
   A number like `scrub: 1` adds smoothing (1 second lag). Use `true` for progress
   indicators and line-draws. Use `0.5`–`1` for content reveals so they feel weighted.

7. **Use `pinType: 'transform'`** on every pinned section. The default `pinType: 'fixed'`
   causes massive CLS (measured 1.98 on a real page). `pinType: 'transform'` took the
   same page to CLS 0.0001.

8. **Anchor links to pinned sections:** resolve the anchor to
   `el.closest('.pin-spacer')` and stop just above it. The section sits inside a
   GSAP `.pin-spacer` and chases a moving target otherwise.

## Phone rules

- Lenis smooth scroll: OFF on phone (`pointer: coarse`)
- 3D scene: `pixelRatio: 1`, shadows off
- Heading reveals: keep but fewer (top 3 h2s only if performance dips)
- Scroll progress bar: hidden on phone
- Header shrink: skip on phone
- Cursor-based effects: desktop only

## Common patterns (use ANIMATION-KIT.md code when available)

### Pinned section with scrub
```js
gsap.registerPlugin(ScrollTrigger);

ScrollTrigger.create({
  trigger: '#build',
  start: 'top top',
  end: '+=300%',
  pin: true,
  pinType: 'transform',
  pinSpacing: true,
  scrub: 1,
  onUpdate: (self) => {
    const p = self.progress;
    // drive animation state from p (0 → 1)
  }
});
```

### Heading reveal
```js
gsap.utils.toArray('h2').forEach(heading => {
  gsap.from(heading, {
    y: 40,
    opacity: 0,
    duration: 0.8,
    ease: 'power2.out',
    scrollTrigger: {
      trigger: heading,
      start: 'top 85%',
      once: true,
    }
  });
});
```

### Clip-path reveal
```js
gsap.from('.reveal-image', {
  clipPath: 'inset(0 100% 0 0)',
  duration: 1.2,
  ease: 'power2.inOut',
  scrollTrigger: {
    trigger: '.reveal-image',
    start: 'top 75%',
    once: true,
  }
});
```

### Scroll progress bar
```js
gsap.to('.scroll-progress', {
  width: '100%',
  ease: 'none',
  scrollTrigger: {
    trigger: document.body,
    start: 'top top',
    end: 'bottom bottom',
    scrub: true,
  }
});
```
