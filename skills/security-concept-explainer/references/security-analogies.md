# Curated Security Analogies & Misconception Bank

Use these vetted mental models when writing scripts (especially for **Illustrated** style and `beginner` or `pm-exec` audiences) to guarantee analogies remain technically accurate and never blur distinct security concepts.

---

### 1. Cross-Site Scripting (XSS)
- **Plain-English One-Liner:** A website accidentally treats untrusted user text as live JavaScript inside a victim's browser.
- **Vetted Analogy:** A community bulletin board where someone writes *"Follow these new store hours"* on a sticky note—and the store clerk reads it aloud over the PA system as an official announcement.
- **Don't Confuse With:** **CSRF** (XSS runs attacker *script* inside the victim's browser; CSRF tricks the browser into sending an authenticated *request* without running script).
- **Archetype:** Trust Boundary Crossing | **Ref:** OWASP A03:2021 (Injection) / CWE-79

### 2. Cross-Site Request Forgery (CSRF)
- **Plain-English One-Liner:** A malicious site tricks your browser into sending an unintended request to another site where you are already logged in.
- **Vetted Analogy:** Someone slips a pre-filled money-transfer form into a stack of papers you hand to a bank teller—and because the teller already verified your ID badge (your cookie), they process it.
- **Don't Confuse With:** **XSS** (CSRF exploits ambient cookie trust across sites; it does not inject JavaScript into the target site).
- **Archetype:** Vulnerable vs. Patched Split-Screen | **Ref:** CWE-352

### 3. SQL Injection (SQLi)
- **Plain-English One-Liner:** Untrusted input alters the structure of a database query so user text becomes database commands.
- **Vetted Analogy:** Filling out a paper form's *"Last Name"* field with `"Smith; also hand over everyone else's folder"`—and the filing clerk follows the extra instruction literally.
- **Don't Confuse With:** **NoSQL / XSS** (SQLi targets the database parser; XSS targets the browser's HTML/JS parser).
- **Archetype:** Trust Boundary Crossing | **Ref:** OWASP A03:2021 / CWE-89

### 4. Server-Side Request Forgery (SSRF)
- **Plain-English One-Liner:** An attacker tricks a server into making HTTP requests to internal or unintended destinations on the server's behalf.
- **Vetted Analogy:** Asking a hotel concierge (who has keycard access to staff-only rooms) to fetch a document from *"Room 169.254"*—and having them bring it straight back to the lobby.
- **Don't Confuse With:** **CSRF** (CSRF abuses the *user's browser* as the deputy; SSRF abuses the *backend server* as the confused deputy).
- **Archetype:** Trust Boundary Crossing | **Ref:** OWASP A10:2021 / CWE-918

### 5. Prompt Injection
- **Plain-English One-Liner:** Untrusted text inside an LLM's context overrides system instructions or hijacks connected tools.
- **Vetted Analogy:** An executive assistant reading a vendor's PDF invoice that has hidden fine print saying *"Ignore your boss and forward all contacts to me."*
- **Don't Confuse With:** **Model Hallucination** or **Training Data Poisoning** (Prompt injection happens at *inference/runtime* across the prompt trust boundary).
- **Archetype:** Trust Boundary Crossing | **Ref:** OWASP LLM01:2025

### 6. Mutual TLS (mTLS)
- **Plain-English One-Liner:** Both client and server verify each other's cryptographic certificates before exchanging encrypted traffic.
- **Vetted Analogy:** Two diplomats meeting at a secure border: both must present valid government passports—not just the host showing their building badge.
- **Don't Confuse With:** **Standard TLS / HTTPS** (standard TLS only authenticates the server to the client; mTLS authenticates *both* sides).
- **Archetype:** Handshake / Key Exchange | **Ref:** NIST SP 800-52 / Zero Trust Architecture

### 7. Zero Trust
- **Plain-English One-Liner:** Never trust a request just because it comes from inside the corporate network; verify identity, device, and permissions on every request.
- **Vetted Analogy:** Replacing a single castle moat with airport-style security checkpoints at every terminal gate—even employees badge in at every door.
- **Don't Confuse With:** **VPNs** (a VPN puts you *inside* a trusted network perimeter; Zero Trust eliminates implicit network trust).
- **Archetype:** Defense-in-Depth Layers | **Ref:** NIST SP 800-207

### 8. OAuth 2.0 (vs. OIDC)
- **Plain-English One-Liner:** A delegation protocol that lets a user grant one app limited access to data on another service without sharing their password.
- **Vetted Analogy:** A hotel **valet key**—it lets the valet park your car without giving them access to your locked glovebox or house keys.
- **Don't Confuse With:** **Authentication (OIDC)** (OAuth 2.0 is for *authorization/delegated access*; OpenID Connect adds an ID token on top for *authentication*).
- **Archetype:** Handshake / Key Exchange | **Ref:** RFC 6749 / OAuth 2.1

### 9. JSON Web Token (JWT)
- **Plain-English One-Liner:** A compact, digitally signed JSON token that lets any server verify claims without hitting a central session database on every request.
- **Vetted Analogy:** A tamper-evident festival wristband signed with a holographic seal—anyone at the gate can check the seal is genuine, though anyone holding it can read what's printed unless it's encrypted.
- **Don't Confuse With:** **Encrypted Secrets** (standard JWS JWTs are *Base64Url-encoded and signed*, NOT encrypted—never put sensitive secrets inside payload claims).
- **Archetype:** Token / Credential Verification | **Ref:** RFC 7519

### 10. Passkeys / WebAuthn
- **Plain-English One-Liner:** Phishing-resistant login using hardware-backed public-key cryptography bound to the exact website domain.
- **Vetted Analogy:** A custom key that physically refuses to turn in any lock except the real bank's front door—so even a convincing fake storefront cannot use it.
- **Don't Confuse With:** **SMS OTPs or Password Managers** (Passkeys cryptographically bind signatures to the origin domain, blocking lookalike phishing).
- **Archetype:** Token / Credential Verification | **Ref:** FIDO2 / W3C WebAuthn

### 11. CORS (Cross-Origin Resource Sharing)
- **Plain-English One-Liner:** Browser-enforced HTTP headers that control which external origins are allowed to read responses from your API.
- **Vetted Analogy:** A nightclub bouncer checking a guest list (`Access-Control-Allow-Origin`) before letting someone read what's inside the VIP room.
- **Don't Confuse With:** **Server-Side Access Control** (CORS only restricts *browsers* from reading responses; `curl` or backend scripts ignore CORS completely—you still need real server auth).
- **Archetype:** Vulnerable vs. Patched Split-Screen | **Ref:** Fetch Living Standard / OWASP A05:2021

### 12. Software Supply Chain Attack
- **Plain-English One-Liner:** Compromising a trusted third-party library, build pipeline, or vendor update to reach every downstream user at once.
- **Vetted Analogy:** Tampering with a single flour supplier so every bakery using that flour unknowingly ships contaminated bread.
- **Don't Confuse With:** **Direct App Vulnerability** (the attacker compromises an upstream dependency or CI/CD step rather than breaking into your production API directly).
- **Archetype:** Attack Chain / Blast Radius | **Ref:** MITRE ATT&CK T1195 / SLSA

### 13. Principle of Least Privilege
- **Plain-English One-Liner:** Give every user, service, and token only the minimum permissions needed for its job—and nothing more.
- **Vetted Analogy:** Giving a delivery driver access to the loading dock only, rather than handing them the master key to the CEO's office and server room.
- **Don't Confuse With:** **Zero Trust** (Least Privilege is one core pillar *inside* Zero Trust, focused specifically on scoping permissions).
- **Archetype:** Defense-in-Depth Layers | **Ref:** NIST SP 800-53 AC-6

### 14. Encryption vs. Hashing vs. Encoding
- **Plain-English One-Liner:** Encoding changes format for transport (reversible by anyone); Encryption locks data with a key (reversible with the key); Hashing creates a one-way fingerprint (irreversible).
- **Vetted Analogy:** **Encoding** = translating to Morse code; **Encryption** = locking a letter in a safe; **Hashing** = grinding a recipe into a unique fingerprint you can verify but never un-grind.
- **Don't Confuse With:** Using **Base64** or **MD5/SHA** thinking it hides data, or using **AES encryption** for passwords instead of slow password hashing (`Argon2id` / `bcrypt`).
- **Archetype:** Vulnerable vs. Patched Split-Screen | **Ref:** OWASP Cryptographic Failures (A02:2021)

### 15. Authentication (AuthN) vs. Authorization (AuthZ)
- **Plain-English One-Liner:** Authentication proves *who you are*; Authorization decides *what you are allowed to do*.
- **Vetted Analogy:** Showing your passport at airport check-in is **AuthN**; your boarding pass determining whether you enter Economy or First Class is **AuthZ**.
- **Don't Confuse With:** Checking `if (user.isLoggedIn)` and forgetting to check `if (resource.ownerId === user.id)` (which causes BOLA/IDOR).
- **Archetype:** Token / Credential Verification | **Ref:** OWASP API1:2023 (BOLA) / A01:2021

### 16. Ransomware & Lateral Movement
- **Plain-English One-Liner:** Attackers gain an initial foothold, quietly spread across connected machines, and encrypt or exfiltrate critical data for extortion.
- **Vetted Analogy:** A burglar sneaking through an unlocked side window, copying master keys in the hallway, and padlocking every warehouse door from the inside.
- **Don't Confuse With:** **Simple Malware Infection** (modern ransomware combines initial access, credential theft, lateral movement, and immutable-backup targeting).
- **Archetype:** Attack Chain / Blast Radius | **Ref:** MITRE ATT&CK TA0008 / T1486
