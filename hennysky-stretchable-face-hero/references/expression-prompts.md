# Pixel-Aligned Expression Prompt Guide

Every expression image must be registered to the **exact same framing** so the 90 ms WebGL2 texture crossfade swaps expressions seamlessly without jumping.

## Step 1: Master `base` Portrait Prompt Template

Replace `{ART_STYLE}` (e.g., `3D Pixar-style`, `2D Japanese anime cel-shaded`, `tactile stop-motion claymation`, `clean editorial vector illustration`) and `{CHARACTER_DESC}` with the user's character details:

> Generate a clean, studio-lit 1:1 square `{ART_STYLE}` front-facing bust portrait (head and shoulders only) of `{CHARACTER_DESC}` (reference image: `{REF_PATH}` if provided).
>
> CRITICAL FRAMING REQUIREMENTS:
> - Centered perfectly horizontally on a 1:1 square canvas with generous solid pure-white (`#FFFFFF`) margins on the left and right sides (character occupies ~66–75% of the width).
> - Hair top sits near 3–10% from the top edge, eyes around 42–44%, nose around 49–51%, chin around 67–70%, and shoulders/collar extend cleanly to the bottom edge (100%).
> - Symmetrical front-facing bust only — NO hands, NO held props, NO text, NO watermarks.
> - Completely uniform flat pure-white (`#FFFFFF`) background with ZERO cast shadows or vignette.
> - Expression: relaxed, friendly neutral closed-mouth smile looking straight at the camera (`base`).

## Step 2: Expression Variant Prompt Template

Always feed the generated `base` image as the direct reference and enforce the **alignment lock**:

> Edit the exact reference portrait `{BASE_PATH}` to create strictly pixel-aligned expression variants (1:1 square, pure white `#FFFFFF` background).
>
> CRITICAL ALIGNMENT RULE: Keep the camera angle, framing, head position, head size, hair silhouette, glasses/accessories, ears, outfit/collar, lighting, and solid `#FFFFFF` pure-white background **100% IDENTICAL and unmoved** from the reference image. ONLY change the facial expression (eyes, eyebrows, cheeks, mouth)!

### All 13 Variant Descriptions

**Eye Tracking & Hover (3)**
1. `l_right`: Eyes glancing sharply to the **viewer's right**, subtle curious closed-mouth smile.
2. `l_left`: Eyes glancing sharply to the **viewer's left**, subtle curious closed-mouth smile. *(Tip: you can skip generating `l_left` and use `scripts/cutout_and_export.py --synthesize-left` to mirror `l_right`'s eyes onto `base` for free with 100% alignment!)*
3. `x_cross`: Funny cross-eyed expression (both pupils turned inward toward the bridge of the nose, slightly scrunched nose, goofy tiny smile).

**Grab-State Expressions (3 — required for zone-specific reactions)**
4. `g_grimace`: Tight squeezed grimace — eyes squeezed tightly shut with scrunched eyelids, furrowed brows, tense clenched-teeth wince.
5. `g_ouch`: Painful "OW!" wince (hair/ear pull) — one eye squeezed tightly shut, the other squinting in shock, brows angled sharply upward, open-mouth "OW!" wince.
6. `g_squish`: Pinched-cheek squishy face — cheeks pressed inward, lips puckered tightly into a funny fish/duck pout, eyes wide and surprised.

**Tap & Low-Patience Reactions (2 — required)**
7. `x_shock`: Startled/shocked face (quick tap) — eyes huge and wide open with small pupils, brows shot high, mouth dropped into a round surprised "O".
8. `x_dizzy`: Exhausted "seeing stars" dizzy face (low patience) — mismatched loopy dizzy eyes under heavy drooping eyelids, dazed crooked wavy mouth, extra-flushed cheeks.

**Random Release Reactions (up to 5 — generate as many as quota allows; minimum 2–3)**
9. `x_tongue`: Playful goofy face sticking a pink tongue out to the side, one eye winking merrily, brows raised.
10. `x_whistle`: Innocent whistling face — eyes glancing up and away innocently, lips pursed into a neat small round whistling "o".
11. `x_smug`: Confident smug grin — half-lidded eyes looking straight ahead, one brow cocked, lopsided closed-mouth smirk.
12. `x_laugh`: Big joyful cackling laugh — eyes crinkled happily shut in crescent arcs, rosy cheeks pushed high, wide open laughing mouth.
13. `x_skeptic`: Unconvinced skeptical face — one brow arched high, the other flat, half-lidded side-eye, flat wry sideways smirk.
