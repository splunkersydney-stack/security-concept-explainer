# Style 3: 3D Flythrough (Three.js Single-Take Spatial)

Single-take Three.js (`@remotion/three` + `@react-three/fiber`) 3D camera flythrough with studio lighting, emissive accents, and floating HUD callouts—ideal for layered architectures like Zero Trust, mTLS, VPC boundaries, and defense-in-depth.

## Color Palette & Lighting
- **Void / Stage Background:** `#060913` with subtle exponential fog (`#060913`)
- **3D Material Base:** Dark metallic/glass planes (`#111827`, `metalness: 0.6`, `roughness: 0.25`)
- **Emissive Cyan (Trusted Channel):** `#38BDF8`
- **Emissive Rose (Blocked / Threat):** `#F43F5E`
- **Emissive Emerald (Verified / Enclave):** `#10B981`
- **Lighting Rig:** Soft cool ambient (`#94A3B8`, intensity `0.5`) + key directional light (`#F8FAFC`) + rim point lights matching zone colors.

## Camera & Spatial Choreography
- **Single Continuous Camera Path:** Interpolate camera `position` and `lookAt` smoothly across the 4 beats (`useCurrentFrame()` + `interpolate` with cubic ease) so the viewer glides from macro overview → through security layers/nodes → into the defense gateway → pullback summary.
- **Deterministic Rendering:** Drive **all** animations (camera, rotating shields, pulsing packets, floating nodes) strictly from `useCurrentFrame()` and `useVideoConfig().fps`—never `useFrame` clock deltas.
- **2D HUD Overlay:** Render crisp 2D HTML/SVG title badges, zone labels, and `<Captions />` in a standard `<AbsoluteFill>` layered *above* `<ThreeCanvas>` so text stays razor-sharp at any camera angle.

## Safe Zones & Captions
- Keep 3D focal geometry centered in the middle 65% of the viewport so top `<ProgressBar />` and bottom `<Captions />` never obscure key 3D nodes.
- Captions use `#0B1020` translucent pill (`rgba(11, 16, 32, 0.88)`) with `#38BDF8` active-word highlight.
