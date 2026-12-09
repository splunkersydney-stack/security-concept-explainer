# Style 2: Illustrated (Analogy-First Editorial / Whiteboard)

Warm, approachable hand-drawn/editorial SVG illustrations and real-world analogies—ideal for demystifying abstract security concepts for cross-functional teams.

## Color Palette
- **Paper Background:** `#FAF8F5` (warm off-white) with subtle dot-grid (`rgba(30, 41, 59, 0.08)`)
- **Primary Ink:** `#1E293B` (deep charcoal slate)
- **Sketch Accent / Highlight:** `#2563EB` (cobalt marker)
- **Threat / Alert Accent:** `#EA580C` (warm vermilion)
- **Defense / Verified Accent:** `#0D9488` (teal marker)
- **Sticky Note / Callout Fill:** `#FEF3C7` (soft yellow) with `#D97706` border

## Visual & Pedagogical Rules
- **Analogy-First Framing:** Pair every technical concept with an everyday physical metaphor (e.g., an ID badge / VIP stamp for JWTs, a locked mailbox for asymmetric encryption, a confused mailroom clerk for XSS/injection).
- **Hand-Drawn SVG Linework:** Use `strokeLinecap="round"`, `strokeLinejoin="round"`, and slightly organic `2.5px–3.5px` strokes.
- **Reveal by Drawing:** Animate SVG paths with `strokeDasharray` + `strokeDashoffset` interpolated across `20–35 frames` so diagrams appear sketched live as the narrator speaks.
- **Offset Paper Cards:** Layer clean rounded cards with subtle hard offset shadows (`4px 4px 0 #1E293B`) for an editorial sketchbook aesthetic.

## Safe Zones & Captions
- Reserve top `84px` for `<ProgressBar />` and bottom `170px` (`16:9`) or `260px` (`9:16`) for `<Captions />`.
- Captions use a high-contrast dark ink pill (`rgba(30, 41, 59, 0.92)`) with crisp `#FAF8F5` text and `#FBBF24` active-word highlight so captions pop cleanly over the light paper canvas.
