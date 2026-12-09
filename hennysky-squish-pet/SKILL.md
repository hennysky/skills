---
name: hennysky-squish-pet
version: 0.1.1
description: Build a cross-platform (macOS + Windows) Tauri 2 3D desktop stress-relief & companion pet customized to any person's photo or IP character. Features WebGL2 128×128 taffy-pull face squishing, 5 comic stress-relief tools (punch, inflatable hammer, dripping tomato splat, flamethrower roast, ice-pack heal), 5 multi-frame scene animations (coding, gaming, sleeping, drinking water with real 3D in-cup water drain, and Huagudeng Dodge Step), 2-level compact Radial Compass, 7 companion personas with categorized custom speech library, custom Pomodoro timer, offline 1-machine-1-code HMAC licensing, Apple-style squircle App Logo generator, and GitHub auto-update notifications.
---

# SquishPet Desktop Pet Builder (`v0.1.1`)

Turn any user's photo or IP character into a **double-click macOS (`.app`/`.dmg`) + Windows (`.exe`/`.msi`) desktop pet** with WebGL2 real-time face squishing, multi-frame 3D living scenes, and commercial-ready copyright protection.

## Version & Commercial Defaults
- **Current Version**: `0.1.1`
- **Feedback & Author Card**: Configure `feedbackFormUrl` (Feishu Base public form with `prefill_` query support), `authorName`, `authorHomepage`, and `authorBio` in `public/pet.json`.
- **Copyright Protection**: All images, copy, and code compile directly into the Rust/Tauri binary (no exposed image folder). Commercial orders enable `"requireActivation": true` in `public/pet.json` for zero-server **offline 1-machine-1-code** activation via `scripts/keygen.py`.
- **Auto-Update**: Set `version` and `updateCheckUrl` (GitHub Releases API or static `version.json`) in `public/pet.json` so existing users receive a subtle top-bar update prompt when you ship new versions.

---

## Step-by-Step Delivery Workflow

### Phase 1: Scaffold from Bundled Template
Copy `assets/template/` into the target order directory:
```bash
cp -R assets/template <order-dir>/squish-pet
cd <order-dir>/squish-pet
npm install
```

### Phase 2: Generate Character Assets (1 Master + 2×2 Multi-Frame Sheets)
1. Generate the pixel-aligned front-facing 1:1 `base.webp` and core Big-Head expressions (`l_left`, `l_right`, `x_cross`, `x_sleepy`, `x_tongue`, `x_shock`, `x_whistle`, `x_smug`, `x_dizzy`, `g_grimace`, `g_ouch`, `g_squish`) into `public/faces/`.
2. Generate clean borderless **2×2 (4-frame)** or **3×3 (9-frame)** sprite sheets on solid `#FFFFFF` background for Living Scenes (`act_coding`, `act_gaming`, `act_sleeping`, `act_hydrate`, `act_dodge`) + 1 `act_lifted` pose.
3. Slice & flood-fill defringe each sheet into transparent horizontal WebP strips:
```bash
uv run --with pillow --with numpy python3 scripts/slice_sheet.py \
  --input <raw-2x2.jpg> \
  --output public/scenes/act_gaming.webp \
  --cols 2 --rows 2 --frame-size 512 --clean-lower-holes
```

### Phase 3: Generate Apple-Style 3D Squircle App Logo
Generate all macOS (`.icns`), Windows (`.ico`), Taskbar/Dock, and System Tray icons from `public/faces/base.webp`:
```bash
uv run --with pillow --with numpy python3 scripts/build_app_icon.py
```

### Phase 4: Customize `public/pet.json` & Private Secret
1. Edit `public/pet.json`:
   - `petName`, `ownerName`, `welcomeMessage`, `defaultPersona`, `customLines`, `authorSignature`
   - `version`: `"0.1.0"`
   - `requireActivation`: `true` (for commercial delivery; `false` for local testing)
   - `updateCheckUrl`: your GitHub Releases API URL
2. Before your first commercial release, replace `LICENSE_SECRET` in BOTH `src-tauri/src/lib.rs` and `scripts/keygen.py` with your own private secret.

### Phase 5: Build macOS & Windows Installers
- **macOS (`.app` / `.dmg`)**:
  ```bash
  npm run tauri build
  ```
  Outputs to `src-tauri/target/release/bundle/macos/` and `src-tauri/target/release/bundle/dmg/`.
- **Windows (`.exe` / `.msi`)**:
  Push to GitHub with tag `v0.1.0` to trigger `.github/workflows/release.yml`, or run `npm run tauri build` on Windows.
- **Buyer Activation (1-Machine-1-Code)**:
  When the buyer sends their 8-character Device Code (e.g. `A7F2-9C4E`), run:
  ```bash
  python3 scripts/keygen.py A7F2-9C4E
  ```
  Send the generated `SP-XXXX-XXXX` code back to unlock permanently on that machine.
