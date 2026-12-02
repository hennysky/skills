---
name: hennysky-stretchable-face-hero
description: Build a WebGL2 stretchable-face interactive portfolio hero (taffy-pull portrait mesh with damped spring rebound, multi-touch, cheek blushing, patience meter, eye tracking, and aligned expression swapping) customized to any person's IP character and ANY visual design style. Use this skill whenever a user asks to build an interactive stretchable/pinchable face hero, an Otis-style portfolio landing page, a playful 3D/2D/anime/clay/photo IP avatar hero, or wants to reuse the stretchable-face engine under a completely different aesthetic (minimalist, obsidian dark, warm editorial, cyber pop, pastel, etc.).
---

# Stretchable-Face Interactive Hero

Build a production-grade portfolio hero where visitors can grab and pull a character's face like taffy using a raw **WebGL2 128×128 deformable mesh**, completely decoupled from visual style and character art direction.

## Core Architecture (Do Not Replace)

Keep the physics and WebGL2 rendering intact from `assets/engine/`:
- `assets/engine/engine.ts`: 128×128 UV grid, 4 concurrent grab slots with Gaussian falloff (`sigma` widens with stretch length), damped spring release (`stiffness=260, damping=11`), `tanh` rubber-banding, cheek/face blush shader, and disc clipping below the disc center so hair/head break out above the disc.
- `assets/engine/FaceCanvas.tsx`: Full-hero `pointer-events: none` WebGL2 overlay + alpha-sampled hit layer (transparent corners stay clickable) + eye tracking + nose hover cross-eye + tap jiggle + mood/patience state emitter.
- `assets/engine/hooks.ts`: `useFitHeadline` (scales the hero `<h1>` to exact container width) and `useTheme` (persisted light/dark mode toggle).

**What changes per user**:
1. **Visual theme & typography** — swap CSS tokens (`--page`, `--ink`, `--mute`, `--line`, `--field`, `--disc`, `--sun`) and fonts; pick from `references/style-presets.md` or invent a bespoke palette.
2. **Character art style** — works with 3D Pixar, anime/cel-shaded, claymation, retro comic, pixel art, or studio photography, as long as all expression frames share the exact same 1:1 front-facing bust framing.
3. **Hero layout & below-the-fold sections** — use as a standalone one-screen hero OR wrap the hero in a `min-h-[100svh]` container above a full scrolling portfolio (keep `<FaceCanvas>` scoped to the hero `<main>`, never spanning the whole multi-screen page).

---

## Step-by-Step Workflow

### Phase 1: Confirm Scope, Character Style & Visual Aesthetic
Before generating images or code, clarify 4 things with the user (use concise questions, or infer from provided assets):
1. **Subject & Art Style**: Reference photo/IP image + desired character style (e.g., 3D Pixar, 2D anime, clay stop-motion, flat vector, realistic cutout).
2. **Visual Aesthetic**: Choose or customize a visual direction from `references/style-presets.md` (Gallery Pop, Obsidian Terminal, Warm Editorial, Cyber Pop, Soft Pastel, or custom brand colors).
3. **Page Scope**: Standalone one-screen hero, or full scrolling portfolio (projects, architecture modals, timeline, resume PDF, contacts)?
4. **Copy & Links**: Display name for the giant headline, handle, short bio, mood strings (English or Chinese), and real action links (avoid fake subscribe forms unless requested).

### Phase 2: Generate the Locked Master Bust (`base`)
Generate **one** master `base` portrait first and inspect it before creating expressions:
- 1:1 square canvas, solid pure white (`#FFFFFF`) background with zero shadows or gradients.
- Symmetrical front-facing chest-up bust centered horizontally, generous white margins on left/right (~66%–76% character width).
- Vertical landmarks: hair top near `v ≈ 0.03–0.10`, eyes `v ≈ 0.42–0.44`, nose `v ≈ 0.49–0.51`, chin `v ≈ 0.67–0.70`, shoulders extending cleanly to bottom edge (`v = 1.0`).
- Read `references/expression-prompts.md` for exact master & expression prompt templates.

### Phase 3: Generate Pixel-Aligned Expression Variants
Using the locked `base` image as the strict reference, generate expression edits while locking camera angle, head size/position, hair silhouette, glasses/accessories, outfit, and `#FFFFFF` background 100% unchanged:
- **Core set (minimum viable — 8 expressions)**: `base`, `l_right` (mirror eyes to synthesize `l_left` automatically!), `x_cross`, `g_grimace`, `g_ouch`, `g_squish`, `x_shock`, `x_dizzy`.
- **Full set (add 4–6 release reactions)**: `x_tongue`, `x_whistle`, `x_smug`, `x_laugh`, `x_skeptic`.
- If image-generation quota runs out mid-batch, remove ungenerated keys from `releaseFaces` so the app never picks duplicate reactions, and document which keys were skipped.

### Phase 4: Cutout, Defringe, Export WebPs & Favicon
Run the bundled script `scripts/cutout_and_export.py` via `uv` (requires no manual pip setup):

```bash
uv run --with pillow --with numpy python3 scripts/cutout_and_export.py \
  --input-dir <raw-jpg-or-png-dir> \
  --output-dir <project>/public/faces \
  --favicon-dir <project>/public \
  --disc-color "#2f4bf0" \
  --synthesize-left
```

What the script does automatically:
- **Border Flood-Fill white removal**: removes only exterior connected white pixels so eye whites and teeth are **never** accidentally made transparent.
- **Anti-halo dark-mode defringing**: applies color decontamination + subtle 1px outer-rim alpha tightening so dark hair has zero white fringe on dark themes.
- **Zero-quota `l_left` synthesis** (`--synthesize-left`): composites horizontally flipped eye interiors from `l_right` onto `base` with Gaussian feathering.
- **Calibrates `rig` hints**: prints the measured `u`/`v` bounding box so you can verify `rig.disc`, `rig.nose`, `rig.cheeks`, `rig.hairLine`, and `rig.sides` in `src/content.ts`.
- **Generates circular IP favicons**: outputs `favicon.ico` (16/32/48/64), `favicon-64.png`, `favicon-ip.png`, and `apple-touch-icon.png` on the chosen `--disc-color`. Remember to add `?v=1` query params in `index.html` to bust browser favicon cache.

### Phase 5: Assemble Project, Style & Verify
1. Scaffold a Vite 6 + React 19 + TypeScript + Tailwind CSS v4 (`@tailwindcss/vite`) project using `assets/engine/package.template.json`.
2. Copy `engine.ts` and `FaceCanvas.tsx` into `src/face/`, and `hooks.ts` into `src/hooks.ts`.
3. Apply the chosen theme tokens from `references/style-presets.md` into `src/index.css` and pass the matching `discColor` hex string into `<FaceCanvas discColor={...} />`.
4. Populate `src/content.ts` with the user's copy, mood labels, `faces`, `releaseFaces`, and calibrated `rig`.
5. Run verification:
   - `npm run lint` (`tsc --noEmit`) and `npm run build` must exit 0.
   - Verify in a live desktop browser (1440×900): zero console errors, WebGL2 portrait renders cleanly, dragging hair/cheek/chin stretches the mesh and updates mood + patience, light/dark toggle switches cleanly with no white hair fringe, and all links/modals work.
