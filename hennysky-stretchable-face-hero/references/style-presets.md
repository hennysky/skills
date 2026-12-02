# Visual Style Presets (Engine-Agnostic Skins)

The WebGL2 face engine (`engine.ts` + `FaceCanvas.tsx`) is 100% style-agnostic. To completely change the visual identity of the hero without touching physics or shaders, swap the CSS tokens in `src/index.css`, update `<FaceCanvas discColor="..." />`, and match the typography.

## 1. Gallery Pop (Default Light / Crisp Studio)
Best for: Product designers, indie makers, playful AI engineers.
- **Light**: `--page: #e8ebf1`, `--ink: #12141b`, `--mute: #12141b99`, `--line: #12141b1f`, `--field: #f6f7fa`, `--disc: #2f4bf0`, `--sun: #f2b31b`
- **Dark**: `--page: #0e1015`, `--ink: #eef0f5`, `--mute: #eef0f599`, `--line: #eef0f526`, `--field: #171a21`, `--disc: #2f4bf0`, `--sun: #f2b31b`
- **Fonts**: Satoshi (Display 900) + Inter + Instrument Serif (hint) + JetBrains Mono.
- **Pairs well with**: 3D Pixar characters wearing warm colors (orange, mustard, terracotta) for blue-orange contrast.

## 2. Obsidian Terminal (Industrial Geek / Dark-First)
Best for: Backend/infra engineers, FDEs, AI agent builders, cybersecurity, Web3.
- **Default Dark**: `--page: #0b0c0f`, `--ink: #f2f3f5`, `--mute: #8e95a3`, `--line: #ffffff1a`, `--field: #14161c`, `--disc: #e8412c` (Vermilion) or `#1e222b` (Gunmetal), `--sun: #ff5b2e`
- **Light toggle**: `--page: #f4f4f2`, `--ink: #111215`, `--mute: #5c616d`, `--line: #1112151a`, `--field: #ffffff`, `--disc: #e8412c`, `--sun: #ff5b2e`
- **Fonts**: Space Grotesk / Unbounded + JetBrains Mono (heavy mono labels & coordinates).
- **Tip**: Set `<html data-theme="dark">` as initial default in `useTheme()`.

## 3. Warm Editorial (Swiss Magazine / Paper & Ink)
Best for: Writers, founders, brand strategists, creative directors, architects.
- **Light**: `--page: #f5f1e8`, `--ink: #1c1917`, `--mute: #1c191799`, `--line: #1c191722`, `--field: #fbf9f4`, `--disc: #1f4d3a` (Forest Green) or `#b84a27` (Rust), `--sun: #e3b23c`
- **Dark**: `--page: #181614`, `--ink: #f3ede2`, `--mute: #f3ede299`, `--line: #f3ede224`, `--field: #221f1c`, `--disc: #2c6e52`, `--sun: #e3b23c`
- **Fonts**: Instrument Serif / Playfair Display (headline in editorial italic or high-contrast serif!) + Inter + IBM Plex Mono.
- **Pairs well with**: Claymation, hand-painted gouache, or warm studio photo cutouts.

## 4. Cyber Pop / Acid Toy (Streetwear & Creative Coding)
Best for: Motion designers, game devs, creative technologists, Gen-Z founders.
- **Default Dark**: `--page: #09090b`, `--ink: #fafafa`, `--mute: #a1a1aa`, `--line: #27272a`, `--field: #18181b`, `--disc: #b4ff29` (Acid Lime) or `#7c3aed` (Electric Violet), `--sun: #ff2e93`
- **Fonts**: Syne / Unbounded (extra wide display) + JetBrains Mono.
- **Pairs well with**: Anime cel-shaded characters, stylized 3D vinyl toys, or bold comic outlines.

## 5. Soft Pastel Studio (Gentle / Japanese Minimal)
Best for: Illustrators, UI designers, educators, indie app makers.
- **Light**: `--page: #faf7f5`, `--ink: #2b2726`, `--mute: #2b27268c`, `--line: #2b272618`, `--field: #ffffff`, `--disc: #ff8c69` (Coral) or `#6b8afd` (Periwinkle), `--sun: #ffd166`
- **Dark**: `--page: #19181d`, `--ink: #f5f2f0`, `--mute: #f5f2f08c`, `--line: #f5f2f020`, `--field: #24222a`, `--disc: #ff8c69`, `--sun: #ffd166`
- **Fonts**: Plus Jakarta Sans / Nunito + Instrument Serif.

## Character Art-Style Independence
You do NOT have to use 3D Pixar! Any bust style works identically in WebGL2:
- **2D Anime / Cel-Shaded**: Works great; clean black lineart makes white-background cutout razor sharp.
- **Claymation / Plasticine**: Tactile clay texture makes the taffy stretch feel physically uncanny and hilarious.
- **Retro Print / Risograph / Comic**: Bold halftone shading on a neutral disc.
- **Real Studio Photo**: Works too! Shoot/generate 8–12 aligned frontal expressions on a solid white backdrop; keep shoulders framed to the bottom edge.
