# ANIMATION-KIT.md — working code for every animation

Claude Code: read this file BEFORE writing any JavaScript. Every animation on the page
comes from the blocks below. Copy the code, adapt variable names and colours to the
current project's DIRECTION.md palette, and wire it up. Do NOT invent your own animation
approach — use these exact patterns.

---

## 0. CDN links — paste into `<head>`

```html
<!-- GSAP + ScrollTrigger -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>

<!-- Lenis smooth scroll -->
<script src="https://unpkg.com/lenis@1.1.18/dist/lenis.min.js"></script>

<!-- Three.js (for 3D build section) -->
<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>
```

---

## 1. Lenis smooth scroll

```js
// ── Lenis ──────────────────────────────────────────────
// MUST run after DOM ready. Desktop only. Phone OFF.
(function initLenis() {
  const isPhone = window.matchMedia('(pointer: coarse)').matches;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (isPhone || reducedMotion) return;           // skip on phone & reduced-motion

  const lenis = new Lenis({
    duration: 1.2,
    easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
    orientation: 'vertical',
    smoothWheel: true,
  });

  lenis.on('scroll', ScrollTrigger.update);       // connect to GSAP
  gsap.ticker.add((time) => lenis.raf(time * 1000));
  gsap.ticker.lagSmoothing(0);
})();
```

**Do NOT touch** the sticky header or the call-bar `visualViewport` script.
If scroll events feel delayed, call `ScrollTrigger.refresh()` once after Lenis init.

---

## 2. Three.js 3D scroll-scrubbed build (THE SIGNATURE PIECE)

This is the centrepiece of the page. A Three.js scene pinned to the viewport that
assembles a 3D kitchen step-by-step as the user scrolls. Five stages, each revealing
a new part. The kitchen is L-shaped with a sink, backsplash, chimney hood, and walls
behind it so it doesn't float in a void.

### 2a. HTML structure

```html
<section id="build" class="build-section" aria-label="3D interactive build">
  <div class="build-layout">

    <!-- Left: step list -->
    <div class="build-steps">
      <h2 class="build-heading">
        <!-- Adapt headline to what this business makes -->
        A kitchen, assembled as you scroll.
      </h2>
      <ol class="build-step-list">
        <li class="build-step" data-step="0">
          <span class="build-step-num">01</span>
          <div>
            <strong>Carcass</strong>
            <p>Base and wall cabinet boxes fixed to the wall, levelled and lined up.</p>
          </div>
        </li>
        <li class="build-step" data-step="1">
          <span class="build-step-num">02</span>
          <div>
            <strong>Countertop</strong>
            <p>The worktop slab set over the base run, with its front edge squared.</p>
          </div>
        </li>
        <li class="build-step" data-step="2">
          <span class="build-step-num">03</span>
          <div>
            <strong>Shutters</strong>
            <p>Door fronts hung on every box — the finish you choose, on the whole run.</p>
          </div>
        </li>
        <li class="build-step" data-step="3">
          <span class="build-step-num">04</span>
          <div>
            <strong>Handles &amp; edges</strong>
            <p>Handles fitted and a thin brass reveal line run along the worktop edge.</p>
          </div>
        </li>
        <li class="build-step" data-step="4">
          <span class="build-step-num">05</span>
          <div>
            <strong>Lighting strip</strong>
            <p>The under-cabinet line that makes the counter usable after dark.</p>
          </div>
        </li>
      </ol>

      <!-- Finish picker -->
      <div class="finish-picker">
        <span class="finish-label">Shutter finish</span>
        <button class="finish-btn active" data-finish="oak" data-color="#C2A06B">Warm oak</button>
        <button class="finish-btn" data-finish="charcoal" data-color="#3A3A3A">Charcoal</button>
        <button class="finish-btn" data-finish="marble" data-color="#E8E4DF">Marble white</button>
        <button class="finish-btn" data-finish="clove" data-color="#5C3D2E">Clove</button>
      </div>
    </div>

    <!-- Right: Three.js canvas + progress rail -->
    <div class="build-canvas-wrap">
      <canvas id="build-canvas"></canvas>
      <div class="build-progress-rail">
        <div class="build-progress-fill"></div>
      </div>
      <p class="build-canvas-note">3D illustration, not a project photo</p>
    </div>

  </div>
</section>
```

### 2b. CSS

```css
/* ── Build section ───────────────────────────────── */
.build-section {
  background: var(--dark);           /* from palette */
  color: var(--light);
  /* height is set by ScrollTrigger pin spacing — do not set a fixed height */
}
.build-layout {
  display: grid;
  grid-template-columns: 1fr 1.2fr;
  gap: 2rem;
  max-width: 1200px;
  margin: 0 auto;
  padding: 3rem 1.5rem;
  min-height: 100vh;
  align-items: start;
}
@media (max-width: 768px) {
  .build-layout { grid-template-columns: 1fr; }
  .build-canvas-wrap { order: -1; }   /* canvas on top on phone */
}

/* Steps */
.build-step {
  display: flex;
  gap: 1rem;
  padding: 0.75rem 0;
  opacity: 0.3;
  transition: opacity 0.4s ease;
}
.build-step.active { opacity: 1; }
.build-step-num {
  font-variant-numeric: tabular-nums;
  font-size: 0.75rem;
  opacity: 0.5;
  padding-top: 0.25rem;
}

/* Canvas */
.build-canvas-wrap { position: relative; }
#build-canvas {
  width: 100%;
  aspect-ratio: 4 / 3;
  display: block;
  border-radius: 4px;
}

/* Progress rail */
.build-progress-rail {
  position: absolute;
  right: -1.5rem;
  top: 0;
  width: 3px;
  height: 100%;
  background: rgba(255,255,255,0.1);
  border-radius: 2px;
}
.build-progress-fill {
  width: 100%;
  height: 0%;
  background: var(--accent);        /* from palette */
  border-radius: 2px;
  transition: height 0.1s linear;
}

/* Finish picker */
.finish-picker { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 1.5rem; }
.finish-btn {
  padding: 0.4rem 1rem;
  border: 1px solid rgba(255,255,255,0.2);
  background: transparent;
  color: var(--light);
  cursor: pointer;
  font-size: 0.85rem;
  border-radius: 2px;
}
.finish-btn.active { border-color: var(--accent); background: rgba(255,255,255,0.05); }
```

### 2c. Three.js scene + ScrollTrigger

```js
// ── 3D Build ───────────────────────────────────────────
// L-shaped modular kitchen. Five assembly stages.
// Adapt geometry comments per business — see adaptation table in 2d.

(function init3DBuild() {
  const canvas = document.getElementById('build-canvas');
  if (!canvas) return;

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isPhone = window.matchMedia('(pointer: coarse)').matches;

  // ── Renderer ──
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: !isPhone, alpha: true });
  renderer.setPixelRatio(isPhone ? 1 : Math.min(window.devicePixelRatio, 2));
  renderer.setSize(canvas.clientWidth, canvas.clientHeight);
  renderer.shadowMap.enabled = !isPhone;

  // ── Scene ──
  const scene = new THREE.Scene();

  // ── Camera ──
  const camera = new THREE.PerspectiveCamera(35, canvas.clientWidth / canvas.clientHeight, 0.1, 100);
  camera.position.set(4.5, 3.2, 5.5);
  camera.lookAt(0.5, 0.8, -0.3);

  // ── Lights ──
  const ambient = new THREE.AmbientLight(0xffffff, 0.6);
  scene.add(ambient);
  const directional = new THREE.DirectionalLight(0xffffff, 0.8);
  directional.position.set(5, 8, 5);
  if (!isPhone) { directional.castShadow = true; }
  scene.add(directional);
  // Fill light from the left to soften shadows
  const fill = new THREE.DirectionalLight(0xffffff, 0.3);
  fill.position.set(-3, 4, 2);
  scene.add(fill);

  // ── Materials ──
  // Colours from DIRECTION.md section 10
  let shutterColor = 0xC2A06B;    // default: warm oak
  const materials = {
    carcass:    new THREE.MeshStandardMaterial({ color: 0xD2C4B0, roughness: 0.9 }),
    countertop: new THREE.MeshStandardMaterial({ color: 0x2E2B28, roughness: 0.25, metalness: 0.08 }),
    shutter:    new THREE.MeshStandardMaterial({ color: shutterColor, roughness: 0.7 }),
    handle:     new THREE.MeshStandardMaterial({ color: 0xC9A86C, roughness: 0.3, metalness: 0.8 }),
    light:      new THREE.MeshStandardMaterial({ color: 0xFFF4E0, emissive: 0xFFF4E0, emissiveIntensity: 0.5 }),
  };

  // ── Helpers ──
  function makeBox(w, h, d, mat) {
    return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
  }
  function makeCylinder(rTop, rBot, h, mat, segs) {
    return new THREE.Mesh(
      new THREE.CylinderGeometry(rTop, rBot, h, segs || 16),
      mat
    );
  }

  // ── Geometry — KITCHEN (L-shaped, detailed) ─────────────
  const groups = [];   // [0] carcass, [1] countertop, [2] shutters, [3] handles, [4] lights

  // ─── Step 0: Carcass ─────────────────────────────────────
  // L-shaped run: 4 base cabinets along back wall, 1 corner unit,
  // 1 side-wall cabinet, 3 wall cabinets above. Plus kick plate.
  const carcassGroup = new THREE.Group();

  // Back-wall base cabinets (4 units, left to right)
  const baseW = 0.58, baseH = 0.78, baseD = 0.56;
  for (let i = 0; i < 4; i++) {
    const cab = makeBox(baseW, baseH, baseD, materials.carcass);
    cab.position.set(-0.9 + i * 0.62, 0.49, 0);
    if (!isPhone) cab.castShadow = true;
    carcassGroup.add(cab);
  }

  // Corner unit (wraps to side wall)
  const corner = makeBox(0.58, baseH, 0.58, materials.carcass);
  corner.position.set(-0.9 + 4 * 0.62, 0.49, -0.3);
  if (!isPhone) corner.castShadow = true;
  carcassGroup.add(corner);

  // Side-wall base cabinet (perpendicular)
  const sideCab = makeBox(baseD, baseH, 0.58, materials.carcass);
  sideCab.position.set(-0.9 + 4 * 0.62 + 0.01, 0.49, -0.88);
  if (!isPhone) sideCab.castShadow = true;
  carcassGroup.add(sideCab);

  // Wall cabinets (3 above back-wall run)
  const wallW = 0.58, wallH = 0.52, wallD = 0.32;
  for (let i = 0; i < 3; i++) {
    const wCab = makeBox(wallW, wallH, wallD, materials.carcass);
    wCab.position.set(-0.9 + (i + 0.5) * 0.62, 1.66, 0.12);
    carcassGroup.add(wCab);
  }

  // Kick plate (continuous dark strip under base units)
  const kickMat = new THREE.MeshStandardMaterial({ color: 0x1A1A1A, roughness: 0.95 });
  const kick = makeBox(2.52, 0.08, 0.02, kickMat);
  kick.position.set(0.33, 0.04, 0.28);
  carcassGroup.add(kick);
  const kickSide = makeBox(0.02, 0.08, 1.16, kickMat);
  kickSide.position.set(1.59, 0.04, -0.3);
  carcassGroup.add(kickSide);

  carcassGroup.visible = false;
  scene.add(carcassGroup);
  groups.push(carcassGroup);

  // ─── Step 1: Countertop ──────────────────────────────────
  // L-shaped dark granite slab with sink basin and backsplash
  const countertopGroup = new THREE.Group();

  // Back-wall slab
  const slabBack = makeBox(2.62, 0.035, 0.62, materials.countertop);
  slabBack.position.set(0.33, 0.9, -0.01);
  if (!isPhone) slabBack.castShadow = true;
  countertopGroup.add(slabBack);

  // Side slab (wraps corner)
  const slabSide = makeBox(0.62, 0.035, 0.68, materials.countertop);
  slabSide.position.set(1.58, 0.9, -0.6);
  if (!isPhone) slabSide.castShadow = true;
  countertopGroup.add(slabSide);

  // Sink basin (inset dark rectangle)
  const sinkMat = new THREE.MeshStandardMaterial({ color: 0x1A1817, roughness: 0.15, metalness: 0.3 });
  const sink = makeBox(0.44, 0.03, 0.36, sinkMat);
  sink.position.set(-0.28, 0.885, -0.02);
  countertopGroup.add(sink);
  const sinkWell = makeBox(0.4, 0.14, 0.32, sinkMat);
  sinkWell.position.set(-0.28, 0.81, -0.02);
  countertopGroup.add(sinkWell);

  // Backsplash (marble-white panel behind counter)
  const backsplashMat = new THREE.MeshStandardMaterial({ color: 0xE8E4DF, roughness: 0.4 });
  const backsplash = makeBox(2.56, 0.52, 0.012, backsplashMat);
  backsplash.position.set(0.33, 1.18, -0.3);
  countertopGroup.add(backsplash);

  countertopGroup.visible = false;
  scene.add(countertopGroup);
  groups.push(countertopGroup);

  // ─── Step 2: Shutters ────────────────────────────────────
  // Door fronts on every cabinet + drawer fronts + lift-up wall panels
  const shutterGroup = new THREE.Group();

  // Base cabinet doors (4 × 2 doors)
  for (let i = 0; i < 4; i++) {
    for (let d = 0; d < 2; d++) {
      const door = makeBox(0.27, 0.72, 0.018, materials.shutter);
      door.position.set(-0.9 + i * 0.62 + (d - 0.5) * 0.29, 0.46, 0.29);
      shutterGroup.add(door);
    }
  }

  // Corner unit door
  const cornerDoor = makeBox(0.52, 0.72, 0.018, materials.shutter);
  cornerDoor.position.set(1.58, 0.46, -0.01);
  shutterGroup.add(cornerDoor);

  // Side cabinet doors
  for (let d = 0; d < 2; d++) {
    const sDoor = makeBox(0.25, 0.72, 0.018, materials.shutter);
    sDoor.position.set(1.58 + (d - 0.5) * 0.01, 0.46, -0.88 + (d * 0.3));
    sDoor.rotation.y = Math.PI / 2;
    shutterGroup.add(sDoor);
  }

  // Wall cabinet lift-up panels
  for (let i = 0; i < 3; i++) {
    const lift = makeBox(0.54, 0.48, 0.018, materials.shutter);
    lift.position.set(-0.9 + (i + 0.5) * 0.62, 1.66, 0.29);
    shutterGroup.add(lift);
  }

  // Drawer fronts (on second base cabinet — 2 drawers stacked)
  for (let row = 0; row < 2; row++) {
    const drawer = makeBox(0.54, 0.33, 0.02, materials.shutter);
    drawer.position.set(-0.28, 0.17 + row * 0.38, 0.295);
    shutterGroup.add(drawer);
  }

  shutterGroup.visible = false;
  scene.add(shutterGroup);
  groups.push(shutterGroup);

  // ─── Step 3: Handles + brass edge ────────────────────────
  // Cylindrical pulls on doors, horizontal bars on wall units and drawers,
  // brass reveal line along countertop edge (the signature motif)
  const handleGroup = new THREE.Group();

  // Door handles — slim vertical cylinders
  for (let i = 0; i < 4; i++) {
    for (let d = 0; d < 2; d++) {
      const h = makeCylinder(0.008, 0.008, 0.1, materials.handle);
      h.position.set(-0.9 + i * 0.62 + (d - 0.5) * 0.29 + 0.1, 0.56, 0.305);
      handleGroup.add(h);
    }
  }

  // Wall cabinet handles — horizontal bars
  for (let i = 0; i < 3; i++) {
    const wh = makeCylinder(0.006, 0.006, 0.18, materials.handle);
    wh.rotation.z = Math.PI / 2;
    wh.position.set(-0.9 + (i + 0.5) * 0.62, 1.42, 0.305);
    handleGroup.add(wh);
  }

  // Drawer pulls — small horizontal bars
  for (let row = 0; row < 2; row++) {
    const dp = makeCylinder(0.006, 0.006, 0.12, materials.handle);
    dp.rotation.z = Math.PI / 2;
    dp.position.set(-0.28, 0.17 + row * 0.38, 0.31);
    handleGroup.add(dp);
  }

  // Brass reveal line — countertop front edge
  const reveal = makeBox(2.56, 0.006, 0.006, materials.handle);
  reveal.position.set(0.33, 0.918, 0.3);
  handleGroup.add(reveal);
  // Side reveal
  const revealSide = makeBox(0.006, 0.006, 0.68, materials.handle);
  revealSide.position.set(1.59, 0.918, -0.6);
  handleGroup.add(revealSide);
  // Corner tick (the 6px amber square from the brass-reveal motif)
  const tick = makeBox(0.012, 0.006, 0.012, materials.handle);
  tick.position.set(1.59, 0.918, 0.0);
  handleGroup.add(tick);

  handleGroup.visible = false;
  scene.add(handleGroup);
  groups.push(handleGroup);

  // ─── Step 4: Under-cabinet lighting + chimney hood ───────
  const lightGroup = new THREE.Group();

  // LED strip under wall cabinets
  const strip = makeBox(1.86, 0.012, 0.012, materials.light);
  strip.position.set(0.02, 1.39, 0.28);
  lightGroup.add(strip);

  // Warm glow
  const underLight = new THREE.PointLight(0xFFF4E0, 0.6, 2.5);
  underLight.position.set(0.02, 1.3, 0.4);
  lightGroup.add(underLight);

  // Chimney hood (over the hob position — third base cabinet)
  const hoodMat = new THREE.MeshStandardMaterial({ color: 0x3A3A3A, roughness: 0.3, metalness: 0.6 });
  const hoodBody = makeBox(0.56, 0.3, 0.38, hoodMat);
  hoodBody.position.set(0.95, 1.65, 0.0);
  lightGroup.add(hoodBody);
  const duct = makeBox(0.28, 0.35, 0.22, hoodMat);
  duct.position.set(0.95, 1.98, 0.0);
  lightGroup.add(duct);

  lightGroup.visible = false;
  scene.add(lightGroup);
  groups.push(lightGroup);

  // ─── Walls (give the kitchen context, not floating) ──────
  const wallMat = new THREE.MeshStandardMaterial({ color: 0xF5F0E8, roughness: 0.95 });
  const backWall = makeBox(4, 2.8, 0.05, wallMat);
  backWall.position.set(0.5, 1.4, -0.35);
  scene.add(backWall);
  const sideWall = makeBox(0.05, 2.8, 2.5, wallMat);
  sideWall.position.set(1.9, 1.4, -0.6);
  scene.add(sideWall);

  // ── Floor ──
  const floor = new THREE.Mesh(
    new THREE.PlaneGeometry(6, 6),
    new THREE.MeshStandardMaterial({ color: 0x8B8178, roughness: 0.9 })
  );
  floor.rotation.x = -Math.PI / 2;
  floor.receiveShadow = true;
  scene.add(floor);

  // ── Render loop ──
  let currentStep = -1;
  function render() { renderer.render(scene, camera); }

  function showUpToStep(step) {
    if (step === currentStep) return;
    currentStep = step;
    groups.forEach((g, i) => { g.visible = i <= step; });
    // Highlight active step in the HTML list
    document.querySelectorAll('.build-step').forEach((el, i) => {
      el.classList.toggle('active', i <= step);
    });
    render();
  }

  // ── Reduced motion: show final state, no scroll scrubbing ──
  if (reducedMotion) {
    showUpToStep(groups.length - 1);
    return;
  }

  // ── ScrollTrigger: pin + scrub ──
  gsap.registerPlugin(ScrollTrigger);

  ScrollTrigger.create({
    trigger: '#build',
    start: 'top top',
    end: '+=300%',               // 3× viewport height of scroll distance
    pin: true,
    pinType: 'transform',        // prevents CLS (measured: fixed=1.98, transform=0.0001)
    pinSpacing: true,
    scrub: 1,                    // smooth scrub (1 second lag)
    onUpdate: (self) => {
      const p = self.progress;   // 0 → 1
      const step = Math.min(Math.floor(p * groups.length), groups.length - 1);
      showUpToStep(step);
      // Update progress rail
      const fill = document.querySelector('.build-progress-fill');
      if (fill) fill.style.height = (p * 100) + '%';
    }
  });

  // Initial render
  showUpToStep(-1);
  render();

  // ── Finish picker ──
  document.querySelectorAll('.finish-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.finish-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const hex = parseInt(btn.dataset.color.replace('#', ''), 16);
      materials.shutter.color.setHex(hex);
      render();
    });
  });

  // ── Resize ──
  window.addEventListener('resize', () => {
    renderer.setSize(canvas.clientWidth, canvas.clientHeight);
    camera.aspect = canvas.clientWidth / canvas.clientHeight;
    camera.updateProjectionMatrix();
    render();
  });

})();
```

### 2d. Adapting the 3D object per business

**If the business does NOT make something that assembles** (e.g. a decor store,
a paint shop, a cleaning service), do NOT use the 3D build. Instead, use the
**Scroll-driven showcase** from section 2e below.

**If the business makes something** (kitchens, wardrobes, sofas, furniture), adapt
the geometry in the `// ── Geometry` section:

| Business makes | Step 0 | Step 1 | Step 2 | Step 3 | Step 4 |
|---|---|---|---|---|---|
| Kitchen | Carcass boxes (L-shaped) | Countertop slab + sink + backsplash | Shutter fronts + drawers | Handles + brass edge | Under-cabinet light + chimney hood |
| Wardrobe | Carcass frame | Internal shelves + hanging rod | Doors / shutters | Handles + mirror panel | Internal LED strip |
| Sofa | Timber frame | Webbing + springs | Foam padding | Upholstery fabric | Cushions + headrests |
| Bed | Frame + slats | Mattress base | Headboard panel | Side tables | Reading lamps |
| Bookshelf | Vertical panels | Horizontal shelves | Back panel | Doors / glass | Accent lighting |

Keep the geometry as boxes and cylinders — not CAD. But add enough detail that it
reads as the actual object: kick plates, drawer lines, backsplash, hood, handles as
cylinders not boxes. And always add walls behind so it doesn't float in a void.

### 2e. Scroll-driven showcase (ALTERNATIVE when no 3D build fits)

For businesses that don't make a physical product (decor stores, design consultancies,
paint shops), replace the Three.js section with a pinned crossfade showcase:

```html
<section id="showcase" class="showcase-section">
  <div class="showcase-layout">
    <div class="showcase-text">
      <h2>What we bring to a room.</h2>
      <div class="showcase-slides-text">
        <div class="showcase-slide-text" data-slide="0">
          <strong>Console &amp; side tables</strong>
          <p>Statement surfaces that anchor a room's layout.</p>
        </div>
        <div class="showcase-slide-text" data-slide="1">
          <strong>Wall mirrors &amp; frames</strong>
          <p>Light and depth without moving a wall.</p>
        </div>
        <div class="showcase-slide-text" data-slide="2">
          <strong>Accent chairs</strong>
          <p>The piece you notice when you sit down.</p>
        </div>
        <div class="showcase-slide-text" data-slide="3">
          <strong>Lighting fixtures</strong>
          <p>Pendants, sconces and table lamps chosen for the room.</p>
        </div>
      </div>
      <!-- Progress dots -->
      <div class="showcase-dots">
        <span class="showcase-dot active" data-slide="0"></span>
        <span class="showcase-dot" data-slide="1"></span>
        <span class="showcase-dot" data-slide="2"></span>
        <span class="showcase-dot" data-slide="3"></span>
      </div>
    </div>
    <div class="showcase-visual">
      <!-- Stack of placeholder divs, crossfaded by scroll -->
      <div class="showcase-slide-img active" data-slide="0">
        <div class="placeholder" style="aspect-ratio:4/3;background:#2a2a2a;">Owner photo — console table</div>
      </div>
      <div class="showcase-slide-img" data-slide="1">
        <div class="placeholder" style="aspect-ratio:4/3;background:#2a2a2a;">Owner photo — wall mirror</div>
      </div>
      <div class="showcase-slide-img" data-slide="2">
        <div class="placeholder" style="aspect-ratio:4/3;background:#2a2a2a;">Owner photo — accent chair</div>
      </div>
      <div class="showcase-slide-img" data-slide="3">
        <div class="placeholder" style="aspect-ratio:4/3;background:#2a2a2a;">Owner photo — pendant light</div>
      </div>
    </div>
  </div>
</section>
```

```css
.showcase-section { background: var(--dark); color: var(--light); }
.showcase-layout {
  display: grid; grid-template-columns: 1fr 1.2fr; gap: 2rem;
  max-width: 1200px; margin: 0 auto; padding: 3rem 1.5rem; min-height: 100vh;
  align-items: center;
}
@media (max-width: 768px) { .showcase-layout { grid-template-columns: 1fr; } }

.showcase-visual { position: relative; }
.showcase-slide-img {
  position: absolute; top: 0; left: 0; width: 100%;
  opacity: 0; transition: opacity 0.4s ease;
}
.showcase-slide-img:first-child { position: relative; }  /* first one takes space */
.showcase-slide-img.active { opacity: 1; }

.showcase-slide-text { display: none; }
.showcase-slide-text.active { display: block; }

.showcase-dots { display: flex; gap: 0.5rem; margin-top: 1.5rem; }
.showcase-dot {
  width: 8px; height: 8px; border-radius: 50%;
  background: rgba(255,255,255,0.2); transition: background 0.3s;
}
.showcase-dot.active { background: var(--accent); }
```

```js
// ── Scroll-driven showcase (non-3D alternative) ───────
(function initShowcase() {
  const section = document.querySelector('.showcase-section');
  if (!section) return;

  const totalSlides = section.querySelectorAll('.showcase-slide-img').length;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (reducedMotion) {
    // Show all slides stacked vertically, no pinning
    section.querySelectorAll('.showcase-slide-img').forEach(s => {
      s.style.position = 'relative'; s.style.opacity = '1';
    });
    section.querySelectorAll('.showcase-slide-text').forEach(s => s.style.display = 'block');
    return;
  }

  gsap.registerPlugin(ScrollTrigger);

  ScrollTrigger.create({
    trigger: '.showcase-section',
    start: 'top top',
    end: '+=300%',
    pin: true,
    pinType: 'transform',
    pinSpacing: true,
    scrub: 1,
    onUpdate: (self) => {
      const idx = Math.min(Math.floor(self.progress * totalSlides), totalSlides - 1);

      section.querySelectorAll('.showcase-slide-img').forEach((el, i) => {
        el.classList.toggle('active', i === idx);
      });
      section.querySelectorAll('.showcase-slide-text').forEach((el, i) => {
        el.classList.toggle('active', i === idx);
      });
      section.querySelectorAll('.showcase-dot').forEach((el, i) => {
        el.classList.toggle('active', i === idx);
      });
    }
  });
})();
```

---

## 3. Heading reveals (section headings only)

```js
// ── Heading reveals ────────────────────────────────────
// ONLY h2 or elements with .section-heading class. NOT every element.
(function initHeadingReveals() {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  gsap.registerPlugin(ScrollTrigger);

  gsap.utils.toArray('h2, .section-heading').forEach(heading => {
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
})();
```

---

## 4. Number count-ups

```js
// ── Count-ups ──────────────────────────────────────────
// Use ONLY on real numbers from the listing. No invented metrics.
(function initCountUps() {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  function countUp(el, target, decimals) {
    const io = new IntersectionObserver(([entry]) => {
      if (!entry.isIntersecting) return;
      io.disconnect();
      const duration = 1500;
      const start = performance.now();
      (function step(now) {
        const p = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - p, 3);            // ease-out cubic
        el.textContent = decimals
          ? (target * eased).toFixed(decimals)
          : Math.round(target * eased);
        if (p < 1) requestAnimationFrame(step);
      })(performance.now());
    }, { threshold: 0.5 });
    io.observe(el);
  }

  // ── Wire up: find elements by data attribute ──
  // In the HTML, mark count-up elements:
  //   <span data-countup="4.7" data-decimals="1">0</span>
  //   <span data-countup="15">0</span>
  document.querySelectorAll('[data-countup]').forEach(el => {
    const target = parseFloat(el.dataset.countup);
    const decimals = parseInt(el.dataset.decimals || '0');
    countUp(el, target, decimals);
  });
})();
```

**HTML usage:** Add `data-countup` and `data-decimals` attributes:
```html
<span data-countup="4.7" data-decimals="1">0</span> from
<span data-countup="15">0</span> Google reviews
```

---

## 5. Clip-path photo reveal (ONE image, ONE reveal)

```js
// ── Clip-path reveal ───────────────────────────────────
// Apply to ONE placeholder/photo. Mark it with class .reveal-image
(function initClipReveal() {
  const img = document.querySelector('.reveal-image');
  if (!img) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  gsap.registerPlugin(ScrollTrigger);

  gsap.from(img, {
    clipPath: 'inset(0 100% 0 0)',    // wipe from left
    duration: 1.2,
    ease: 'power2.inOut',
    scrollTrigger: {
      trigger: img,
      start: 'top 75%',
      once: true,
    }
  });
})();
```

**HTML usage:** Add class `reveal-image` to ONE placeholder div:
```html
<div class="placeholder reveal-image" style="aspect-ratio:4/3; background:#2a2a2a;">
  Owner photo — living room
</div>
```

---

## 6. Scroll progress bar (desktop only)

```html
<!-- Put this as the FIRST child of <body> -->
<div class="scroll-progress" aria-hidden="true"></div>
```

```css
.scroll-progress {
  position: fixed; top: 0; left: 0; z-index: 9999;
  height: 3px; width: 0%;
  background: var(--accent);
  pointer-events: none;
}
@media (pointer: coarse) { .scroll-progress { display: none; } }
```

```js
// ── Scroll progress ────────────────────────────────────
(function initScrollProgress() {
  if (window.matchMedia('(pointer: coarse)').matches) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  gsap.registerPlugin(ScrollTrigger);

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
})();
```

---

## 7. Header shrink on scroll (desktop only)

```css
header {
  transition: padding 0.3s ease;
}
header.scrolled {
  padding-top: 0.5rem;
  padding-bottom: 0.5rem;
}
@media (pointer: coarse) {
  header.scrolled { padding-top: revert; padding-bottom: revert; }
}
```

```js
// ── Header shrink ──────────────────────────────────────
(function initHeaderShrink() {
  if (window.matchMedia('(pointer: coarse)').matches) return;

  gsap.registerPlugin(ScrollTrigger);

  ScrollTrigger.create({
    start: 'top -80',
    onUpdate: () => {
      const scrolled = window.scrollY > 80;
      document.querySelector('header').classList.toggle('scrolled', scrolled);
    }
  });
})();
```

---

## Checklist — Claude Code must verify ALL of these work

After implementing, open in browser and check:

- [ ] Desktop scroll feels smooth (Lenis), not jerky
- [ ] The 3D build section pins to viewport and animates as you scroll
- [ ] The kitchen is L-shaped with sink, backsplash, chimney — not floating boxes
- [ ] The section unpins smoothly (no jump) when done
- [ ] The finish picker changes the 3D shutter material
- [ ] Progress rail fills as you scroll through the pinned section
- [ ] Section headings clip up once when they enter
- [ ] Numbers count up from 0 to their target
- [ ] One image has a clip-path wipe reveal
- [ ] Thin progress bar at top fills as you scroll (desktop)
- [ ] Header gets compact after scrolling past hero (desktop)
- [ ] Phone: no Lenis, no progress bar, 3D at pixelRatio 1, no header shrink
- [ ] prefers-reduced-motion: everything visible, nothing animates
- [ ] Console: no errors
- [ ] No layout shift from any animation (use pinType: 'transform')
