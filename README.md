# Two Frontiers, One New Dimension: Securing 3D Spatial Digital Twins with Post-Quantum Cryptography

> **Quantum-Learn-A-Thon · Track 04: Post-Quantum Cryptography**  
> Interactive, Kaggle-proof 6-Act visual tutorial comparing **Shor's Quantum Fourier Transform (QFT)** against **Lattice-Based PQC (LWE / NIST FIPS 203 ML-KEM)** through a cloud-hosted **Smart Factory 3D Spatial Digital Twin**.

---

## Live Links & Submission Artifacts

| Resource | Link |
|---|---|
| **Primary Public Kaggle Notebook (Full 6-Act Tutorial)** | [Kaggle Notebook — Full 6-Act PQC Visual Tutorial (`notebook575c827110`)](https://www.kaggle.com/code/pragadeeshr25bce5702/notebook575c827110) |
| **Interactive Web App (Vercel)** | [quantum-learnathon-nvp-webapp.vercel.app](https://quantum-learnathon-nvp-webapp.vercel.app/) |
| **Public YouTube Walkthrough (≤ 3 min)** | [YouTube Walkthrough](https://www.youtube.com/watch?v=jwMBkMNy-_k) |
| **GitHub Repository** | [mainvishnuhoon/Quantum-learnathon-NVP](https://github.com/mainvishnuhoon/Quantum-learnathon-NVP) |
| **Secondary Kaggle Verification Notebook** | [Kaggle Static-Viewer Smoke-Test Notebook (`notebook518803c606`)](https://www.kaggle.com/code/pragadeeshr25bce5702/notebook518803c606?scriptVersionId=382651722) *(lightweight Kaggle static-viewer verification / smoke-test)* |
| **Google Colab** | [Open PQC_Visual_Tutorial.ipynb in Colab](https://colab.research.google.com/github/mainvishnuhoon/Quantum-learnathon-NVP/blob/main/PQC_Visual_Tutorial.ipynb) |

---

## Project Overview

Cloud-hosted **3D Spatial Digital Twins** stream live sensor telemetry and predictive AI alerts across public networks. In our Smart Factory scenario (Overhead Conveyor Line `OH2`), an AI thermal model emits the 19-byte alert `"ALERT:OH2_TEMP_HIGH"`, where just **13 minutes of unplanned downtime costs ₹75 Lakhs**.

This project answers two foundational questions for engineers, decision-makers, and beginners:

1. **Why Quantum?** Classical supercomputers require sub-exponential time to factor RSA-2048, whereas Shor's QFT exploits quantum phase interference to extract modular periods in polynomial time—exposing recorded Digital Twin streams to *"Harvest Now, Decrypt Later"* attacks unless upgraded to **Lattice-Based Post-Quantum Cryptography (ML-KEM / Kyber)**.
2. **How Do Beginners Learn It?** **Act 0** opens with a zero-jargon **1-qubit Qiskit 3D Bloch Sphere** (`H -> RZ(φ) -> readout H`) so anyone can visually feel how phase steers constructive vs. destructive interference before seeing a single modular exponentiation equation.

### Six-Act Visual Curriculum

| Act | Focus | Core Interactive Experience |
|---|---|---|
| **Act 0** | Superposition & Phase | 3D Bloch Sphere (`H + RZ(φ)`) + live interference probability bars |
| **Act 1** | Shor's Algorithm & QFT | Modular sequence `a^x mod N`, Qiskit QFT spectrum, Complex Phase Wheel, Continued Fractions retries |
| **Act 2** | Lattice Geometry & LLL | 2D/3D unimodular basis scrambler (`det(U) = ±1`), SVP sphere (`≤ 343` 3D pts), Babai CVP, LLL step slider, ML-KEM-768 scaling |
| **Act 3** | LWE & Mini-Kyber | Goldilocks noise regimes over $\mathbb{F}_{97}$ (`σ = 0` cracked, `σ = 1.5` secure, `σ ≥ q/4` overflow) on `"ALERT:OH2_TEMP_HIGH"` |
| **Act 4** | QFT Grand Showdown | Real 8-qubit Qiskit QFT comparing RSA periodic spikes vs. LWE dissolving into flat white noise |
| **Act 5** | Hands-On Mastery | Inline HTML5 Canvas *"Crack the Lattice"* game + 3-question interactive Knowledge Check |

### Engineering Guardrails

- **Core Qiskit Only (`< 20s` cold boot):** Uses `qiskit.QuantumCircuit` and `qiskit.quantum_info.Statevector` directly (zero `qiskit-aer`), with a pure-NumPy FFT fallback.
- **Kaggle Public-Viewer-Proof Interactivity:** Standard `plotly.graph_objects.Figure` with native `sliders`, `updatemenus`, and `frames` (`redraw=True` for 3D WebGL), rendered via `IPython.display.HTML`, plus IIFE-scoped vanilla JS widgets. **Zero `go.FigureWidget`.**

---

## Repository Architecture

```text
.
├── PQC_Visual_Tutorial.ipynb          # Master interactive 6-Act notebook (2–4 lines/cell)
├── HANDOFF.md                         # Module contracts, math parameters & rubric alignment
├── README.md                          # Project overview, setup, tests & submission links
├── KAGGLE_WRITEUP.md                  # Kaggle Writeup draft (all 7 fields, <= 500 words)
├── requirements.txt                   # Core Python dependencies
├── src/
│   ├── __init__.py
│   ├── math_engine/
│   │   ├── __init__.py
│   │   ├── shor_qft.py                # Act 0 Qiskit Bloch + Act 1 QFT, Phase Wheel & CF factoring
│   │   ├── lattice_svp.py             # Act 2 2D/3D lattices, unimodular U, SVP, Babai CVP, LLL
│   │   └── lwe_kyber.py               # Act 3 F_97 Gaussian elim & Mini-Kyber + Act 4 QFT Showdown
│   ├── visuals/
│   │   ├── __init__.py
│   │   ├── theme.py                   # #05060f dark theme & Kaggle-safe render_plotly()
│   │   ├── shor_views.py              # Act 0 3D Bloch Sphere & Act 1 Phase Wheel figures
│   │   ├── lattice_views.py           # Act 2 2D/3D scrambler, SVP sphere, LLL & scaling charts
│   │   ├── lwe_showdown_views.py      # Act 3 Noise Zones, inline JS Mini-Kyber & Act 4 Showdown
│   │   └── games.py                   # Act 5 HTML5 "Crack the Lattice" game & 3-question quiz
│   └── content/
│       ├── __init__.py
│       └── narrative.py               # Act 0–5 story banners, Digital Twin cards & <details> proofs
└── tests/
    └── test_math_and_perf.py          # Automated pytest suite (math invariants, latency & viewer safety)
```

---

## Local Setup

```bash
# 1. Clone the repository
git clone https://github.com/mainvishnuhoon/Quantum-learnathon-NVP.git
cd Quantum-learnathon-NVP

# 2. Create and activate a virtual environment
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the tutorial notebook
jupyter lab PQC_Visual_Tutorial.ipynb
```

---

## Running Tests

Run the full automated verification suite with `pytest`:

```bash
pytest -q
```

For verbose per-test output and timing:

```bash
pytest -v --durations=5
```

### What `tests/test_math_and_perf.py` Verifies

- **Qiskit Bloch & QFT Accuracy:** Unit Bloch norm (`||bloch_xyz||_2 == 1.0`), `H-RZ(φ)-H` interference probabilities matching `[cos²(φ/2), sin²(φ/2)]`, QFT probabilities summing to `1.0`, and Qiskit `Statevector` parity with `np.fft.ifft(..., norm="ortho")`.
- **Shor Period & Factoring Recovery:** Recovers `(3, 5)` for `(N=15, a=7)` and `(3, 7)` for `(N=21, a=2)`, and emits explicit `"RETRY_K_ZERO"`, `"RETRY_TRIVIAL_ROOT"`, and `"RETRY_ODD_R"` diagnostics.
- **Lattice Invariants & 343-Point Cap:** Verifies `abs(det(U)) == 1`, determinant preservation under unimodular scrambling, Babai CVP succeeding on a Good basis and degrading on a Bad basis, LLL restoring Hadamard ratio `> 0.75`, and 3D point generation clamped to `<= 343` points.
- **LWE & Mini-Kyber Goldilocks Zones:** Verifies $\mathbb{F}_{97}$ Gaussian elimination breaks `sigma = 0.0` (`"ALERT:OH2_TEMP_HIGH"` exposed) and fails for `sigma > 0`, while legitimate decryption recovers `"ALERT:OH2_TEMP_HIGH"` at `sigma = 1.5` and degrades at `sigma = 25.0`.
- **Act 4 QFT Showdown, Performance & Viewer Safety:** Verifies LWE spectral SNR collapse and entropy rise across noise levels, `< 3.0s` full math pipeline runtime, and zero occurrences of `go.FigureWidget` anywhere in `src/visuals/`.
