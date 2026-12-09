---
name: security-concept-explainer
description: Turn any cybersecurity concept, term, CVE, URL, or Markdown doc into a ~60-second educational explainer video in Motion Graphics, Illustrated, or 3D style with voiceover narration and word-level captions.
---

# Security Concept Explainer Skill

Generate a crisp, ~60-second educational cybersecurity explainer video (MP4) with motion graphics, voiceover narration, and synced word-level captions.

## Supported Inputs
- **Any cybersecurity term or concept** (e.g., `how XSS works`, `Zero Trust`, `mTLS`, `SSRF`, `CSRF`, `Supply Chain Attack`)
- **Optional source material**: a **CVE ID**, **security advisory/blog URL**, or **local Markdown document**

## Visual Styles (Choose One)
1. **Motion Graphics** (`styles/motion-graphics.md`) — Default. High-contrast dark-mode kinetic typography, animated network packets, trust boundaries, and shields.
2. **Illustrated** (`styles/illustrated.md`) — Warm editorial / whiteboard SVG illustrations and everyday analogies that demystify abstract concepts.
3. **3D** (`styles/3d-flythrough.md`) — Single-take Three.js (`@remotion/three` + `@react-three/fiber`) camera flythrough with studio lighting, bloom, and spatial security architecture.

## Aspect Ratios
- **`16:9` (`1920x1080`, 30fps)** — Default (YouTube, talks, slides, docs)
- **`9:16` (`1080x1920`, 30fps)** — Shorts, Reels, LinkedIn mobile

## Audience Levels (Optional — Default: `engineer`)
- **`engineer` (default):** Concrete mechanisms and developer defenses (`HttpOnly`, parameterized queries, `SameSite`, CSP directives, signature verification).
- **`pm-exec`:** Focuses on mental model, business blast radius, and the key architectural controls to verify with engineering.
- **`beginner`:** Analogy-first framing from `references/security-analogies.md`, defining every acronym on first mention.

---

## Educational & Defensive Guardrail (Mandatory)
- Explain **what the concept is, how it works conceptually, why it matters, and how teams defend against it**.
- Use **conceptual placeholders only** (e.g., `<script>...</script>`, `example.com`, `session_token`)—**never** include weaponized exploit payloads, real targets, bypass chains, or real credentials.

---

## Execution Modes

Choose the rendering mode based on what tools are available on the machine:

- **Mode A — Zero-Install HTML5 Studio** *(Works on locked-down/managed Macs with no Node, Python, or FFmpeg)*:
  1. Generate narration audio + embedded `narration-data.js` using built-in macOS tools:
     ```bash
     ./scripts/build_local_audio.sh <path/to/script.txt> <out-dir>
     ```
  2. Build a self-contained `index.html` HTML5 `<canvas>` + Web Audio Studio (see `examples/xss-motion-graphics/index.html` in the repository root as the reference) supporting live playback, style switching (*Motion Graphics*, *Illustrated*, *3D*), `16:9` / `9:16` toggle, synced word-level captions, and one-click `MediaRecorder` video export.
- **Mode B — Remotion + `edge-tts` / GitHub Actions** *(Full deterministic MP4 rendering)*:
  Follow Steps 3–6 below locally when Node.js 18+, Python 3.10+, and FFmpeg are installed, or trigger `.github/workflows/render.yml` on GitHub.

---

## 6-Step Agent Workflow

### Step 1: Parse Input & Verify Technical Accuracy
- Identify the target concept, **style** (`motion-graphics`, `illustrated`, or `3d`), **aspect ratio** (`16:9` or `9:16`), and **audience level** (`engineer`, `pm-exec`, or `beginner`).
- If a CVE ID, URL, or Markdown doc is provided, extract the root cause, impact, and remediation cleanly.
- Consult `references/security-analogies.md` for vetted analogies and *"Don't confuse with"* distinctions, and pick the best matching diagram from `references/visual-archetypes.md`.

### Step 2: Write the 4-Beat Narration Script (~140–160 words)
Write `script.txt` targeting ~55–60 seconds of spoken narration (~140–160 words total):
1. **Beat 1 — Hook & Plain-English Definition (`0–8s`, ~20–25 words)**: One clear sentence explaining what it is without acronym soup (incorporate a vetted analogy for `beginner` / `pm-exec` or *Illustrated* style).
2. **Beat 2 — Mental Model / How It Works (`8–28s`, ~45–55 words)**: Concrete visual walkthrough following the chosen archetype from `references/visual-archetypes.md`.
3. **Beat 3 — Impact & Defense (`28–48s`, ~45–55 words)**: Why it matters and the core engineering defenses/mitigations calibrated to the audience level.
4. **Beat 4 — Takeaway Card (`48–60s`, ~20–25 words)**: One memorable rule of thumb + 2–3 related security terms to explore next.

*Pre-render check:* Run the **Pre-Render Gate** in `eval.md` (OWASP/CWE/MITRE accuracy + defensive guardrail) before generating audio.

### Step 3: Generate Voiceover & Word-Level Timestamps
Run `scripts/generate_narration.py`:
```bash
python3 scripts/generate_narration.py \
  --script <path/to/script.txt> \
  --out-dir templates/remotion-base/public/<slug> \
  --provider edge
```
- **Default (`edge`)**: Uses `edge-tts` (`en-US-AndrewNeural`) with zero API keys required and extracts `WordBoundary` timestamps.
- **Optional upgrades**: `--provider gemini` (`GEMINI_API_KEY`) or `--provider elevenlabs` (`ELEVENLABS_API_KEY`).
- Inspect the generated `captions.json` (`durationSec` and `words` array) to note the exact timestamps where Beats 1–4 begin and end.

### Step 4: Build the Remotion Composition (or HTML5 Studio)
1. Read the matching style guide in `styles/` (`motion-graphics.md`, `illustrated.md`, or `3d-flythrough.md`) **and** the chosen diagram blueprint in `references/visual-archetypes.md`.
2. Build or copy from `templates/remotion-base/`:
   - Compute `durationInFrames = Math.ceil((captionsData.durationSec + 1.0) * 30)` in `src/Root.tsx`.
   - Lock scene transitions (`Sequence` / `interpolate` / `spring`) directly to the measured beat timestamps from `captions.json`.
   - Layer `<Audio src={staticFile('<slug>/narration.mp3')} />`, `<ProgressBar />`, and `<Captions />` cleanly on top of the scene layers.
   - Ensure safe margins (`16:9` vs `9:16` via `<Layout>`) so visuals never collide with the top progress bar or bottom caption pill.

### Step 5: Type-Check, Visual QA, & `eval.md` Gate
1. Run TypeScript check:
   ```bash
   cd templates/remotion-base && npx tsc --noEmit
   ```
2. Generate an 8-frame contact sheet across the full duration:
   ```bash
   python3 scripts/qa_filmstrip.py \
     --project-dir templates/remotion-base \
     --composition <CompositionId> \
     --frames <totalFrames> \
     --out <out-dir>/qa_filmstrip.png
   ```
3. **Inspect `qa_filmstrip.png`** visually and run the full **`eval.md` Post-Render Gate** (OWASP/CWE/MITRE accuracy, audience fit, archetype fidelity, legibility, and caption sync) before rendering the final video.

### Step 6: Render Final MP4
```bash
cd templates/remotion-base && npx remotion render <CompositionId> <output.mp4>
```
Verify the output MP4 exists, is non-empty, and matches the expected duration and resolution.
