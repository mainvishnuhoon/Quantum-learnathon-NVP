# Kaggle Writeup — Quantum-Learn-A-Thon (Track 04)

## 1. Title (10–80 chars)
`<Team Name> - Shielding 3D Digital Twins with Lattice PQC`

## 2. Subtitle (max 140 chars)
`<RegNo1> <Full Name 1>, <RegNo2> <Full Name 2>, <RegNo3> <Full Name 3>`

## 3. Card & Thumbnail Image
Exact `560x280` px PNG (`#05060f` dark theme contrasting Shor's QFT spike vs. a 3D Lattice SVP sphere).

## 4. Track Selected
`Track 04 · Post-Quantum Cryptography`

## 5. Media Gallery
- Screenshots: Act 0 Bloch Sphere, Act 1 Phase Wheel, Act 2 3D Lattice SVP, Act 4 QFT Showdown.
- Public YouTube Walkthrough (`<= 3:00` min): https://www.youtube.com/watch?v=jwMBkMNy-_k

## 6. Project Description

### Why Quantum & Real-World Stakes
Cloud-hosted **3D Spatial Digital Twins** stream live sensor telemetry and predictive **AI** alerts—like Smart Factory alert `"ALERT:OH2_TEMP_HIGH"`, where 13 minutes of downtime costs ₹75 Lakhs. Classical supercomputers require astronomical time to factor RSA-2048, whereas **Quantum Computing** solves modular period finding in polynomial time using Shor's Quantum Fourier Transform (QFT). That exposes recorded factory streams to *"Harvest Now, Decrypt Later"* attacks unless secured by **Lattice-Based Post-Quantum Cryptography (LWE / NIST FIPS 203 ML-KEM)**.

### Beginner-First 3D Bloch Primer (Act 0)
Before any equations appear, **Act 0** gives newcomers an interactive **1-qubit Qiskit 3D Bloch Sphere** (`H -> RZ(φ) -> H`). Dragging the phase slider visually connects phase rotation to constructive and destructive wave interference, building intuition before Shor's QFT.

### 6-Act Interactive Qiskit + Plotly Architecture
- **Act 1 — Shor's QFT & Phase Wheel:** Real Qiskit `Statevector` QFT (`H`, `CP`, `SWAP`), unit-circle phasor alignment, and Continued Fractions factoring (`N=15, 21`) with explicit odd-period and trivial-root retries.
- **Act 2 — 2D/3D Lattices & LLL:** Unimodular scrambling (`|det(U)| = 1`), rotatable `<= 343`-point 3D SVP sphere, Babai CVP failing on skewed bases, interactive LLL step reduction, and complexity scaling to **ML-KEM-768**.
- **Act 3 — Mini-Kyber Goldilocks Zones:** Live LWE over `F_97` protecting `"ALERT:OH2_TEMP_HIGH"`. At `σ = 0`, Gaussian elimination recovers the secret; at `σ = 1.5`, attackers fail while the factory receiver decodes cleanly; at `σ >= q/4`, noise overflows.
- **Act 4 — 8-Qubit QFT Showdown:** Real Qiskit QFT contrasts RSA's unbreakable periodic spikes against LWE melting into flat, high-entropy quantum white noise as `σ` grows.
- **Act 5 — Hands-On Mastery:** Inline HTML5 Canvas *"Crack the Lattice"* game plus a 3-question interactive quiz.

Built with core Qiskit `Statevector`, client-side 60fps `go.Figure` sliders, and inline vanilla JS (zero `qiskit-aer`, zero `go.FigureWidget`, `<20s` boot), verified by `pytest`.

## 7. Required Links & Final State
- **Primary Public Kaggle Notebook (Full 6-Act Tutorial):** https://www.kaggle.com/code/pragadeeshr25bce5702/notebook575c827110
- **Secondary Kaggle Smoke-Test / Verification Notebook:** https://www.kaggle.com/code/pragadeeshr25bce5702/notebook518803c606?scriptVersionId=382651722
- **Interactive Web App (Vercel):** https://quantum-learnathon-nvp-webapp.vercel.app/
- **GitHub Repository:** https://github.com/mainvishnuhoon/Quantum-learnathon-NVP
- **Public YouTube Walkthrough:** https://www.youtube.com/watch?v=jwMBkMNy-_k
- **Final Check:** Verify incognito links and click **Submit** (not Draft).
