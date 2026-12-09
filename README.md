# Security Concept Explainer (`security-concept-explainer`)

An open-source AI agent skill (`SKILL.md`) that turns any cybersecurity term, concept, CVE, URL, or Markdown document into a **~60-second educational explainer video** with motion graphics, voiceover narration, and synced word-level captions.

Built for software engineers, product managers, and tech professionals who want clear, jargon-free mental models of cybersecurity concepts.

---

## Three Visual Styles

| Style | Aesthetic | Best For |
|---|---|---|
| **Motion Graphics** *(default)* | Dark-mode kinetic typography, animated packets, trust boundaries, code pills | Protocols, AppSec mechanisms, cloud & auth flows (`XSS`, `OAuth2`, `SSRF`) |
| **Illustrated** | Warm paper canvas, hand-drawn SVG animations, everyday analogies | Cross-functional explanations & intuitive mental models (`JWT`, `Phishing`, `CSRF`) |
| **3D** | Single-take Three.js (`@remotion/three`) camera flythrough & spatial layers | Layered infrastructure & network architecture (`Zero Trust`, `mTLS`, `VPC`) |

---

## Why This Skill Is Built for Cybersecurity
Generic video explainer skills treat every topic as slide bullet points. `security-concept-explainer` encodes domain-specific security pedagogy and diagram grammars:
- **6 Security Visual Archetypes** ([`references/visual-archetypes.md`](./skills/security-concept-explainer/references/visual-archetypes.md)): *Trust Boundary Crossing*, *Handshake / Key Exchange*, *Token Verification*, *Defense-in-Depth Layers*, *Attack Chain / Blast Radius*, and *Vulnerable vs. Patched Split-Screen*.
- **OWASP / CWE / MITRE Accuracy Gate** ([`eval.md`](./skills/security-concept-explainer/eval.md)): Hard pre-render and post-render checks preventing classic misconceptions (*Encoding vs. Encryption vs. Hashing*, *XSS vs. CSRF*, *AuthN vs. AuthZ*, *CORS vs. Auth*) and enforcing defensive-only examples.
- **Curated Security Analogy Bank** ([`references/security-analogies.md`](./skills/security-concept-explainer/references/security-analogies.md)): 16 vetted real-world analogies mapped to archetypes and OWASP/CWE/NIST references.
- **Audience Calibration:** Tailor depth for `engineer` (default), `pm-exec`, or `beginner`.
- **4-Beat 60s Pedagogy:** Hook & Plain-English Definition → Mechanism → Impact & Defense → Golden Rule & Related Terms.
- **Zero-Key Default Narration + Visual QA:** `edge-tts` word timestamps (or macOS `say` in Zero-Install mode) + `qa_filmstrip.py` contact-sheet inspection.

---

## Two Ways to Run

### Mode A: Zero-Install HTML5 Studio *(No Node, Python, or FFmpeg needed)*
Ideal for company-managed laptops without admin rights. Uses macOS built-in `say` + `afconvert` for narration and a self-contained HTML5 `<canvas>` + Web Audio Studio with live style switching (*Motion Graphics*, *Illustrated*, *3D*), `16:9` / `9:16` toggle, synced captions, and one-click browser video export:

```bash
./skills/security-concept-explainer/scripts/build_local_audio.sh examples/xss-motion-graphics/script.txt examples/xss-motion-graphics
open examples/xss-motion-graphics/index.html
```

### Mode B: Full Remotion + `edge-tts` Pipeline *(Local or GitHub Actions)*

#### Prerequisites
- **Node.js** 18+ and `npm`
- **Python** 3.10+ with `edge-tts` (`pip install edge-tts`)
- **FFmpeg** (for audio duration inspection / contact sheet stitching; Remotion also bundles its own FFmpeg for rendering)

Or push to GitHub and trigger `.github/workflows/render.yml` via **Actions → Run workflow** to render Remotion MP4s in the cloud.

---

## Quickstart

### 1. Install dependencies
```bash
# Python narration dependency
pip install edge-tts

# Remotion template dependencies
cd skills/security-concept-explainer/templates/remotion-base && npm install
```

### 2. Install as an AI Agent Skill
```bash
npx skills add splunkersydney-stack/security-concept-explainer --skill security-concept-explainer --global --yes
```

### 3. Prompt your AI Agent
> *"Use `security-concept-explainer` to explain how XSS works in Motion Graphics style."*  
> *"Explain mTLS in 3D style, 9:16 format."*  
> *"Turn this CVE / advisory URL into a 60s Illustrated explainer video."*

---

## Repository Structure
```text
├── README.md
├── LICENSE
├── .github/workflows/
│   └── render.yml                            # Cloud Remotion + edge-tts MP4 renderer
├── examples/
│   └── xss-motion-graphics/                  # Reference 60s build + Zero-Install HTML5 Studio
└── skills/
    └── security-concept-explainer/
        ├── SKILL.md                          # Main AI agent workflow, audience levels & guardrails
        ├── eval.md                           # OWASP/CWE/MITRE accuracy & visual QA gate
        ├── references/
        │   ├── visual-archetypes.md          # 6 reusable cybersecurity diagram blueprints
        │   └── security-analogies.md         # 16 vetted analogies & misconception contrasts
        ├── styles/
        │   ├── motion-graphics.md            # Style 1: Dark-mode kinetic motion graphics spec
        │   ├── illustrated.md                # Style 2: Analogy-first editorial SVG spec
        │   └── 3d-flythrough.md              # Style 3: @remotion/three single-take 3D spec
        ├── templates/
        │   └── remotion-base/                # Starter Remotion + @remotion/three TypeScript project
        └── scripts/
            ├── build_local_audio.sh          # Zero-install macOS narration + narration-data.js
            ├── generate_narration.py         # edge-tts / Gemini / ElevenLabs + word-level captions.json
            └── qa_filmstrip.py               # 8-frame visual QA contact sheet generator
```

## License
MIT — see [LICENSE](./LICENSE).
