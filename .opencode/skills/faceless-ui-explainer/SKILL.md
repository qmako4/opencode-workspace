---
name: faceless-ui-explainer
description: Build high-retention faceless 2D/UI motion-graphics explainer Reels (1080x1920, 60fps) on a light graph-paper canvas with royal blue (#2563EB) vertical timeline progress, Figma selection-box captions, and interactive UI cards.
compatibility: opencode
---

# Faceless UI Motion-Graphics Explainer

## Visual System & Palette
- **Canvas:** `1080x1920`, `60fps`. Light architectural graph-paper background (`#FAFAFA` with subtle `1px` `#EAEAEA` grid lines).
- **Cards & Surfaces:** Pure white (`#FFFFFF`) UI cards with `1px` `#E5E7EB` borders and soft elevation shadows.
- **Colors:** `#111111` primary ink, `#6B7280` secondary text, and **electric royal blue (`#2563EB`)** as the sole accent for progress lines, active step pills, and UI highlights.

## Layout & Typography Rules
1. **Top-Center Figma Selection Captions (`y: ~12%`):**
   - Clean medium sans-serif (`Inter` / `SF Pro`) with italic serif emphasis on key words.
   - Wrap active keywords in a `1px solid #2563EB` Figma bounding box with 4 corner resize handles synced to speech.
2. **Left-Margin Vertical Timeline Track (`x: ~11%`):**
   - Draw a vertical royal blue (`#2563EB`) progress line down the left margin with numbered step nodes (`01`, `02`, `03`...) and a minimal line-art avatar icon tracking down as each step advances.
3. **Center Interactive UI Stage (`x: 20%–92%, y: 22%–82%`):**
   - Animate clean UI metaphors every 3–5 seconds: live counters, checkout/status badges, folder trees, git-diff code cards, 3D exploded layer stacks, and 50/50 side-by-side comparisons.

## Execution Workflow
1. Transcribe voiceover/audio with word-level timestamps and trim silences > `0.30s`.
2. Map the script into numbered sequential steps (`01` through `N`) tied to the left-margin progress bar.
3. Build and render the complete HTML/CSS/GSAP sequence in HyperFrames (or Remotion) at `1080x1920 60fps`, outputting both `final.mp4` and the editable project files.
