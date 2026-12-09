# Cybersecurity Explainer Quality & Accuracy Gate (`eval.md`)

Run this checklist **twice** before delivering any explainer:
1. **Pre-Render Gate** (after writing `script.txt` and selecting the visual archetype)
2. **Post-Render Gate** (after inspecting `qa_filmstrip.png` or previewing the HTML5 Studio)

If **any** item fails, fix it before rendering/delivering the final output.

---

## 1. Safety & Defensive Guardrail (Hard Fail)
- [ ] **No weaponized payloads:** Script and visuals use benign conceptual placeholders (`<script>...</script>`, `' OR ...`, `http://169.254...` truncated/conceptual, `example.com`)—never functional exploit chains, bypass payloads, or real targets/credentials.
- [ ] **Defensive balance:** At least 30% of the explainer covers concrete, actionable engineering mitigations or architectural controls (Beat 3).

## 2. Technical Accuracy & OWASP / CWE / MITRE Alignment (Hard Fail)
- [ ] **Accurate mechanism:** The explanation matches standard OWASP / CWE / NIST / MITRE ATT&CK definitions (if a CVE or advisory was supplied, root cause and patched version/mitigation match the source).
- [ ] **Misconception trap checked:** None of these classic confusions appear:
  - *Encoding* (Base64/HTML escaping) called *Encryption*
  - *Hashing* called *Encryption* (or reversible)
  - *XSS* conflated with *CSRF*
  - *Authentication (AuthN)* conflated with *Authorization (AuthZ)*
  - *OAuth 2.0* described as an authentication protocol without mentioning *OIDC*
  - *CORS* described as server-side API authentication
  - *JWT* described as encrypted by default
- [ ] **Defense claims are sound:** Recommended defenses actually mitigate the stated threat (e.g., `HttpOnly` stops JS cookie reads, *not* XSS execution itself—CSP + context-aware output encoding stop execution).

## 3. Audience Calibration
- [ ] **Matches target audience (`engineer` | `pm-exec` | `beginner`):**
  - `engineer` (default): Uses precise developer primitives (`HttpOnly`, parameterized queries, `SameSite`, CSP directives, signature verification).
  - `pm-exec`: Focuses on business blast radius, trust model, and key engineering questions/controls without syntax overload.
  - `beginner`: Leads with a vetted analogy from `references/security-analogies.md` and defines every acronym on first mention.

## 4. Visual Archetype & Craft
- [ ] **Matched Visual Archetype:** Beat 2 & Beat 3 implement one of the 6 diagrams in `references/visual-archetypes.md`—not generic bullet-point cards.
- [ ] **Color Semantics:** System/Trusted = `#38BDF8` (or cobalt `#2563EB`), Threat/Failure = `#F43F5E` (or `#EA580C`), Defense/Verified = `#10B981` (or `#0D9488`).
- [ ] **Layout & Legibility QA:** No clipped text, overlapping cards, cut-off monospace code pills, or collisions with the top `<ProgressBar />` or bottom `<Captions />` safe zones in either `16:9` or `9:16`.

## 5. Pacing & Audio-Caption Sync
- [ ] **Word budget:** Script is ~135–165 words (~50–65 seconds spoken).
- [ ] **All 4 beats present:** Definition (`0–8s`) → Mechanism (`8–28s`) → Impact & Defense (`28–48s`) → Golden Rule + Related Terms (`48–60s`).
- [ ] **Captions synced:** Word-level timings match actual audio duration, chunked cleanly at 4–7 words, with active-word highlight readable against background.
