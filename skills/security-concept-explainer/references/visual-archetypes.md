# Cybersecurity Visual Archetypes

Never render a security explainer as generic bullet-point slides. Pick the **1 primary visual archetype** below that matches how the security mechanism actually works, and animate Beat 2 (*How It Works*) and Beat 3 (*Defense*) around that diagram grammar.

---

## 1. Trust Boundary Crossing
- **Best For:** `XSS`, `SQL Injection`, `SSRF`, `Command Injection`, `Prompt Injection`, `Path Traversal`
- **Required Nodes & Arrows:**
  - **Untrusted Zone** (External User / Browser / Untrusted Input Box) in `#38BDF8` or `#F59E0B`
  - **Trust Boundary / Parser** (Server HTML Echo, SQL Query Builder, URL Fetcher, LLM Context) marked with a dashed vertical/horizontal gate
  - **Trusted Execution Zone** (Victim Browser DOM, Database Engine, Internal Metadata Service, Privileged Tool) highlighted in `#F43F5E` when violated
- **Animation Choreography:**
  - Animate a payload packet traveling left-to-right (or top-to-bottom in `9:16`) across the dashed boundary.
  - Flash the boundary in `#F43F5E` when raw data is interpreted as code/instructions.
  - In Beat 3 (*Defense*), replace the broken boundary with an `#10B981` **Sanitizer / Parameterizer / Allowlist** gate that neutralizes or rejects the packet before it crosses.
- **Layout:**
  - `16:9`: 3 horizontal columns separated by animated packet arrows.
  - `9:16`: 3 stacked vertical cards separated by downward chevron arrows.

---

## 2. Handshake / Key Exchange
- **Best For:** `TLS 1.3`, `mTLS`, `OAuth 2.0`, `OIDC`, `SSH`, `Diffie-Hellman`, `Kerberos`
- **Required Nodes & Arrows:**
  - **Client / Requester** on left (`16:9`) or top (`9:16`)
  - **Server / Identity Provider** on right (`16:9`) or bottom (`9:16`)
  - **Numbered Sequence Lanes** (`1 →`, `← 2`, `3 →`) showing certificates, nonces, auth codes, or session keys
- **Animation Choreography:**
  - Draw each sequence arrow sequentially in sync with narration (`0% → 100%` line draw + traveling badge).
  - End with a glowing `#10B981` **Encrypted / Mutually Verified Tunnel** bridging both nodes.
- **Layout:**
  - `16:9`: Wide two-pillar sequence diagram with 3–4 horizontal swimlanes between them.
  - `9:16`: Compact top-and-bottom nodes connected by vertical staggered sequence pills.

---

## 3. Token / Credential Verification
- **Best For:** `JWT`, `Session Cookies`, `Passkeys / WebAuthn`, `API Keys`, `SAML`, `HMAC`
- **Required Nodes & Arrows:**
  - **3-Node Triangle / Triad:** `Issuer` (Auth Server) → `Holder` (Client/Browser) → `Verifier` (API/Resource Server)
  - **Inspection Lens:** Magnified pill displaying token anatomy (`Header . Payload . Signature` or `Public Key + Challenge`)
- **Animation Choreography:**
  - Show the Issuer minting/signing the token (`#38BDF8`), the Holder presenting it, and the Verifier checking the cryptographic signature (`#10B981` pass vs. `#F43F5E` tamper rejection).
- **Layout:**
  - `16:9`: Upper triad flow + bottom magnified token anatomy bar.
  - `9:16`: Vertical flow (`Issuer → Holder → Verifier`) with the magnified token badge centered.

---

## 4. Defense-in-Depth Layers
- **Best For:** `Zero Trust`, `IAM`, `WAF`, `Network Segmentation`, `Cloud Security Posture`, `Container Hardening`
- **Required Nodes & Arrows:**
  - **Incoming Requests** (mixed legitimate cyan + suspicious red packets)
  - **3–4 Concentric Rings or Stacked Security Gates** (e.g., *Identity / MFA → Device Posture → Policy Engine / Least Privilege → Micro-segmented Asset*)
  - **Crown-Jewel Asset** at the center/end protected in `#10B981`
- **Animation Choreography:**
  - Send multiple packets toward the asset; show each layer filtering out a different failure mode (unauthenticated request blocked at Gate 1, compromised device stopped at Gate 2, over-scoped role stopped at Gate 3) while verified traffic reaches the core.
- **Layout:**
  - `16:9`: Left-to-right layered vertical barriers (or `@remotion/three` 3D flythrough planes).
  - `9:16`: Top-to-bottom horizontal security gates narrowing toward the core asset.

---

## 5. Attack Chain / Blast Radius
- **Best For:** `Supply Chain Attack`, `Phishing → Lateral Movement`, `Credential Stuffing`, `Ransomware`, `Privilege Escalation`
- **Required Nodes & Arrows:**
  - **4-Stage Chain:** `Initial Access` → `Execution / Cred Theft` → `Lateral Movement` → `Impact / Exfiltration`
  - **Blast Radius Ring:** Expanding `#F43F5E` halo showing what happens when controls are flat/shared
- **Animation Choreography:**
  - Light up chain links left-to-right in Beat 2 to illustrate escalation.
  - In Beat 3 (*Defense*), insert `#10B981` **Circuit Breakers** (e.g., *MFA / Phishing-Resistant Passkeys*, *Least Privilege*, *Network Segmentation*, *SBOM / Signed Builds*) that snap the chain early and shrink the blast radius.
- **Layout:**
  - `16:9`: Horizontal 4-node timeline with blast radius meter underneath.
  - `9:16`: Vertical 4-step cascade with "Chain Broken Here" shield callouts.

---

## 6. Vulnerable vs. Patched Split-Screen
- **Best For:** `CSRF`, `CORS Misconfiguration`, `Broken Object Level Authorization (BOLA/IDOR)`, `Insecure Deserialization`, `Hardcoded Secrets`, `CVE Walkthroughs`
- **Required Nodes & Arrows:**
  - **Before / Vulnerable Panel** (`#F43F5E` border): Shows the missing check, wildcards (`Access-Control-Allow-Origin: *`), or missing ownership verification.
  - **After / Patched Panel** (`#10B981` border): Shows the exact minimal control (`SameSite=Lax + CSRF Token`, explicit origin allowlist, `user_id === resource.owner_id`).
- **Animation Choreography:**
  - Show the Vulnerable panel first during Beat 2, then slide in or flip to the Patched panel in Beat 3 with the exact protective header/check glowing in `#10B981`.
- **Layout:**
  - `16:9`: Side-by-side left (Vulnerable) vs. right (Patched) comparison cards.
  - `9:16`: Top (Vulnerable) vs. bottom (Patched) stacked comparison cards.
