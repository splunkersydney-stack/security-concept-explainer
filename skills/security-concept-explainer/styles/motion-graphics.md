# Style 1: Motion Graphics (Dark-Mode Kinetic)

High-energy, crisp 2D kinetic graphics on a deep dark canvas—ideal for protocols, cloud architecture, auth flows, and conceptual data pipelines.

## Color Palette
- **Canvas Background:** `#0B1020` (deep slate-navy) with subtle `#131B33` grid lines
- **Surface / Card:** `#141C34` with `1px solid rgba(148, 163, 184, 0.22)`
- **Primary Accent (System / Safe Flow):** `#38BDF8` (sky cyan)
- **Threat / Attack Highlight:** `#F43F5E` (rose red)
- **Defense / Mitigation Highlight:** `#10B981` (emerald green)
- **Warning / Caution:** `#F59E0B` (amber)
- **Primary Text:** `#F8FAFC`
- **Muted Text:** `#94A3B8`

## Typography & Hierarchy
- **Display / Headings:** Clean sans-serif (`Inter, system-ui, sans-serif`), weight `700–800`, tight tracking (`-0.02em`).
- **Code / Tokens / Headers:** Monospace (`JetBrains Mono, ui-monospace, SFMono-Regular, monospace`) inside dark code pills (`#070B16`).
- **Keyword Emphasis:** Highlight 1–2 focal words per card in `#38BDF8`, `#F43F5E`, or `#10B981`.

## Motion & Choreography Rules
- **Springs over linear eases:** Use `spring({ frame, fps, config: { damping: 14, stiffness: 120 } })` for card entrances and icon pops.
- **Kinetic Flow:** Animate packets, tokens, or payloads traveling along SVG paths (`stroke-dashoffset` or interpolated `(x, y)` coordinates) to make invisible network/browser behavior visible.
- **Scene Transitions:** Smooth cross-fades + slight vertical slide (`16px → 0`) over `12–15 frames` (`0.4–0.5s`), timed strictly to the beat timestamps in `captions.json`.
- **Visual Rhythm:** Never leave a static frame for more than ~2.5 seconds; pulse active nodes, step through cards sequentially, or highlight code tokens in sync with narration.

## Safe Zones & Captions
- Reserve the top `84px` for `<ProgressBar />` and the bottom `170px` (`16:9`) or `260px` (`9:16`) for `<Captions />`.
- Captions render as a sleek dark translucent pill (`rgba(11, 16, 32, 0.85)`) with subtle border and active-word highlighting in `#38BDF8`.
