# HANDOFF.md — Quantum-Learn-A-Thon (Track 04: Post-Quantum Cryptography)

> **Theme:** *"Two Frontiers, One New Dimension"* — Securing Cloud-Hosted 3D Spatial Digital Twins from Quantum Decryption
> **Round 1 Sprint Window:** 11:00 AM – 4:00 PM IST, 14 Dec 2026 (Kaggle Writeup Window: 4:00 PM – 5:00 PM IST)
> **Round 2 Offline Finals:** 15 Dec 2026, 10:00 AM – 2:00 PM IST at VIT Chennai
> **Sole Contract Editor:** Member V (`feat/math-v`) at scheduled merge checkpoints only.

---

## 1. Judging Rubric & Intrino CEO Mandate Alignment

### 100-Point Rubric Mapping
| Criterion | Weight | Our Architectural Anchor |
|---|---:|---|
| **Quantum Technical Accuracy** | **25** | Real Qiskit 1.x/2.x `QuantumCircuit` + exact `Statevector` (`H`, `RZ`, `CP`, `SWAP`), exactContinued Fractions with odd-$r$/trivial-root retries, exact unimodular ($\det(U)=\pm 1$) SVP/CVP/LLL, exact LWE/Mini-Kyber over $\mathbb{F}_{97}$ |
| **Visual Clarity & Storytelling** | **25** | Unified `#05060f` dark space canvas (`quantum-learn-a-thon.github.io` palette), 6-Act story framed around an AI-monitored Smart Factory 3D Spatial Digital Twin (`"ALERT:OH2_TEMP_HIGH"`, where 13 min downtime = ₹75 Lakhs) |
| **Interactivity & Hands-On Learning** | **25** | **Dual-layer Kaggle-proof interactivity:** 100% client-side 60fps Plotly native `sliders`/`updatemenus`/`frames` + self-contained inline vanilla JS widgets (`IPython.display.HTML`) + live-kernel `ipywidgets` (`continuous_update=False`) |
| **Beginner Accessibility** | **15** | **Act 0 30-second 3D Bloch Sphere primer** teaching Superposition & Phase Interference *before* Shor's math; plain-English intuition first, collapsible `<details>` LaTeX proofs second |
| **Technical Execution & Polish** | **10** | `<20s` cold boot on Kaggle & Colab, zero `qiskit-aer`, zero `go.FigureWidget`, $7^3=343$ 3D point cap, automated `pytest` math + latency suite |

### Intrino CEO Sridhar Shankar's Live Mandate Checklist
- **4 Focus Areas Woven Naturally:** *Digital Twin* (smart factory overhead conveyor line OH2) × *Spatial Technologies* (cloud-streamed 3D spatial twin geometry & telemetry) × *AI* (predictive thermal anomaly alert `"ALERT:OH2_TEMP_HIGH"`) × *Quantum Computing* (Shor's QFT threat vs. ML-KEM lattice shield).
- **2 Core Questions Answered Explicitly in Act 0 & `KAGGLE_WRITEUP.md`:**
  1. **Why Quantum?** Classical supercomputers/GPUs require sub-exponential/astronomical time to factor RSA-2048, whereas Shor's Quantum Fourier Transform (QFT) exploits quantum phase interference to extract modular periods in polynomial time—exposing recorded cloud Digital Twin telemetry to *"Harvest Now, Decrypt Later"* attacks unless upgraded to **Lattice-Based PQC (LWE / NIST FIPS 203 ML-KEM Kyber)**.
  2. **Teach Laypeople First:** Act 0 starts with a zero-jargon **1-qubit Qiskit 3D Bloch Sphere** (`H` + `RZ(φ)` + interference readout) so any beginner sees how phase angles steer constructive vs. destructive wave interference before encountering $a^x \bmod N$.

---

## 2. Exact Repository Tree & Strict File Ownership (Zero Merge Conflicts)

**Golden Rule:** No two members ever edit the same file. Keep all `__init__.py` files empty (docstring only) and always import submodules directly (`from src.math_engine.shor_qft import ...`) to prevent `__init__.py` merge conflicts.

```text
.
├── PQC_Visual_Tutorial.ipynb          # [Member V | feat/math-v] Sole .ipynb assembler (2–4 lines/cell)
├── HANDOFF.md                         # [Member V | feat/math-v] Sole contract editor at checkpoints
├── README.md                          # [Member P | feat/content-p] Setup, architecture, Colab/Kaggle links
├── KAGGLE_WRITEUP.md                  # [Member P | feat/content-p] <=500 words + all 7 Kaggle checklist items
├── requirements.txt                   # [Member P | feat/content-p] numpy, scipy, plotly, ipywidgets, qiskit, nbformat, pytest
├── src/
│   ├── __init__.py                    # [Member V | feat/math-v] Empty package marker
│   ├── math_engine/
│   │   ├── __init__.py                # [Member V | feat/math-v] Empty package marker
│   │   ├── shor_qft.py                # [Member V | feat/math-v] Act 0 Qiskit Bloch + Act 1 Shor/QFT/PhaseWheel/CF
│   │   ├── lattice_svp.py             # [Member V | feat/math-v] Act 2 2D/3D Lattices, Unimodular, SVP, Babai, LLL, Escalation
│   │   └── lwe_kyber.py               # [Member V | feat/math-v] Act 3 LWE/Mini-Kyber + Act 4 RSA-vs-LWE Qiskit QFT Showdown
│   ├── visuals/
│   │   ├── __init__.py                # [Member N | feat/visuals-n] Empty package marker
│   │   ├── theme.py                   # [Member N | feat/visuals-n] #05060f palette, Plotly dark template, HTML renderer
│   │   ├── shor_views.py              # [Member N | feat/visuals-n] Act 0 3D Bloch Sphere + Act 1 Phase Wheel & QFT Spectrum
│   │   ├── lattice_views.py           # [Member N | feat/visuals-n] Act 2 2D/3D Scrambler, SVP Sphere, Babai, LLL, Escalation
│   │   ├── lwe_showdown_views.py      # [Member N | feat/visuals-n] Act 3 Noise Zones + JS Mini-Kyber + Act 4 QFT Showdown
│   │   └── games.py                   # [Member P | feat/content-p] Act 5 "Crack the Lattice" JS Canvas Game + 3-Q Quiz
│   └── content/
│       ├── __init__.py                # [Member P | feat/content-p] Empty package marker
│       └── narrative.py               # [Member P | feat/content-p] Act 0–5 story banners, Digital Twin cards, <details> LaTeX
└── tests/
    └── test_math_and_perf.py          # [Member P | feat/content-p] pytest accuracy, Qiskit parity, 343-pt cap, <20s perf
```

*(Note: Member N exports the exact **`560 × 280` PNG** Kaggle Card Thumbnail and 3D screen-capture clips outside tracked source files or hands them directly to Member P at 2:55 PM for the Kaggle Writeup & YouTube video.)*

---

## 3. Non-Negotiable Technical Guardrails

1. **Qiskit 1.x / 2.x Core Only (`<20s` Boot):**
   - **BANNED:** `qiskit-aer`, `Aer`, ` BasicAer`, `execute()`, `transpile()` onto backends.
   - **REQUIRED:** `from qiskit import QuantumCircuit` and `from qiskit.quantum_info import Statevector`. Build circuits explicitly with `qc.h()`, `qc.ry()`, `qc.rz()`, `qc.cp()`, `qc.swap()`. Evolve via `Statevector.from_instruction(qc)` or `Statevector(psi_in).evolve(qc)` (`<5ms` for 8 qubits). Provide a pure-NumPy fallback (`np.fft.ifft(..., norm="ortho")`) **only** when `HAS_QISKIT == False`.
2. **Kaggle Public-Viewer-Proof Interactivity:**
   - **BANNED:** `plotly.graph_objects.FigureWidget` (freezes blank in Kaggle's static public viewer) and hardcoded `pio.renderers.default = "colab"`.
   - **PRIMARY LAYER (Client-Side 60fps JS):** Every `build_*_figure(...)` returns a standard `go.Figure` configured with native `layout.sliders`, `layout.updatemenus`, and (where animated) `frames`.
   - **CRITICAL 3D PLOTLY RULE:** Whenever `frames` update `go.Scatter3d`, `go.Surface`, or `go.Cone` traces, slider steps and play buttons **MUST** pass `{"frame": {"duration": 0, "redraw": True}, "mode": "immediate"}` (`redraw=False` silently fails on WebGL 3D traces!).
   - **DISPLAY WRAPPER:** Render all Plotly figures in notebook cells via `render_plotly(fig)` from `src/visuals/theme.py`, which wraps `fig.to_html(full_html=False, include_plotlyjs="cdn", config={"responsive": True, "displaylogo": False})` inside `IPython.display.HTML` so Kaggle's saved public view renders 100% interactively without a live kernel.
   - **SECONDARY LAYER (Coordinator Spec + Live Edit / Voila):** Each Act exposes an optional compact `ipywidgets` companion (`continuous_update=False` + `widgets.Output()`) plus self-contained IIFE-scoped vanilla JS `IPython.display.HTML` widgets for Act 3 Mini-Kyber and Act 5 Mini-Games.
3. ** Kaggle / Colab Cell 1 Bootstrap Snippet (`PQC_Visual_Tutorial.ipynb`):**

```python
# Cell 1: Zero-Friction Bootstrap (<20s on Kaggle & Colab; graceful offline check)
import os, sys, subprocess, importlib.util
REPO_URL = "https://github.com/<ORG_OR_USER>/<REGISTERED_REPO>.git"  # V sets exact registered URL
if importlib.util.find_spec("qiskit") is None:
    try: subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "qiskit"], timeout=60)
    except Exception: print("Offline mode detected: enable Kaggle 'Internet ON' for Qiskit (using NumPy fallback).")
if not os.path.isdir("src") and os.path.isdir("/kaggle/working"):
    clone_dir = "/kaggle/working/repo_src"
    if not os.path.isdir(clone_dir):
        subprocess.run(["git", "clone", "--depth", "1", REPO_URL, clone_dir], check=False)
    if os.path.isdir(clone_dir) and clone_dir not in sys.path:
        sys.path.insert(0, clone_dir)
```

---

## 4. Tuned & Verified Toy-Kyber Parameters (`"ALERT:OH2_TEMP_HIGH"`)

Mathematically verified to guarantee deterministic behavior across all 3 Goldilocks Noise regimes:

| Parameter | Value | Mathematical & Pedagogical Verification |
|---|---|---|
| `DEFAULT_ALERT_MSG` | `"ALERT:OH2_TEMP_HIGH"` | Exact 19 ASCII bytes = **152 bits** (Smart Factory Overhead Line 2 thermal alert; 13 min downtime = ₹75 Lakhs). |
| `TOY_KYBER_Q` ($q$) | **`97`** (Prime) | $\mathbb{Z}_{97} = \mathbb{F}_{97}$ is a prime field: every non-zero pivot has an exact inverse $p^{95} \bmod 97$ for clean Gaussian Elimination. Half-modulus $\lfloor q/2 \rfloor = 48$; decision threshold $q/4 = 24.25$ (`\|d_centered\| <= 24 -> 0`, `>= 25 -> 1`). Guaranteed 0 bit flips whenever total decryption noise $\|\Delta\| \le 23$. |
| `TOY_KYBER_N` ($n$) | **`8`** | Secret vector $\mathbf{s} \in \{-1, 0, 1\}^8$ ($2 \le \|\mathbf{s}\|_1 \le 4$). Compact enough to display exact $8 \times 8$ Gaussian elimination matrices cleanly. |
| `TOY_KYBER_M` ($m$) | **`12`** | Public LWE matrix $\mathbf{A} \in \mathbb{Z}_{97}^{12 \times 8}$ with $\det(\mathbf{A}_{[:8, :8]}) \not\equiv 0 \pmod{97}$ enforced at keygen. Ephemeral per-bit $\mathbf{r}_j \in \{-1, 0, 1\}^{12}$ has Hamming weight $3$ ($\|\mathbf{r}_j\|_2^2 = 3$). |
| **Zone 1: Zero Noise** | **`sigma = 0.0`** | $\mathbf{e} = \mathbf{0} \implies \Delta = 0$. Receiver decrypts `"ALERT:OH2_TEMP_HIGH"` (`0/152` bit errors), **AND** Attacker's Gaussian Elimination mod $97$ recovers $\hat{\mathbf{s}} = \mathbf{s}$ (`0/152` attacker bit errors — **BREACHED**). |
| **Zone 2: Goldilocks** | **`sigma = 1.5`** *(range `1.0–2.5`)* | $\Delta = \mathbf{e}^T\mathbf{r} - \mathbf{s}^T\mathbf{e}_1 + e_2$ has $\text{SD}(\Delta) = \sqrt{3 + 4 + 1}\,\sigma \approx 4.24$, placing the failure wall $23$ at **$5.42\sigma_\Delta$** (`0/152` receiver bit errors: `"ALERT:OH2_TEMP_HIGH"` intact). Meanwhile $\mathbf{e}_{[:8]} \neq \mathbf{0}$ scrambles $\mathbf{A}_{[:8]}^{-1}\mathbf{e}_{[:8]} \bmod 97$ across $\mathbb{Z}_{97}^8$ (~50% attacker bit errors — **QUANTUM/CLASSICAL SAFE**). |
| **Zone 3: Noise Overflow** | **`sigma = 12.0` to `25.0`** *($\ge q/4$)* | $\text{SD}(\Delta) \in [33.9, 70.7] \gg 24.25$. Noise crosses $\pm q/4$, flipping 40%–50% of the 152 bits into garbled text (**DECRYPTION FAILURE**). |

---

## 5. Strict Module Interfaces, Signatures & Return Dict Contracts

### 5.1 `src/visuals/theme.py` — Member N (`feat/visuals-n`)

```python
import plotly.graph_objects as go
from IPython.display import HTML

PALETTE: dict[str, str] = {
    "bg_canvas": "#05060f",      # Matches quantum-learn-a-thon.github.io
    "bg_card": "#0b0e1e",
    "bg_panel": "#111633",
    "grid": "#1e264a",
    "text": "#f1f5f9",
    "muted": "#94a3b8",
    "cyan": "#22d3ee",           # Quantum / Qiskit / Good Basis / Constructive
    "violet": "#a855f7",         # Phase / QFT / Lattice Shield
    "fuchsia": "#ec4899",        # Secondary gradient accent
    "amber": "#f59e0b",          # Goldilocks Noise / Warning / Target CVP
    "rose": "#f43f5e",           # RSA Breach / Bad Basis / Overflow Error
    "emerald": "#10b981",        # Verified PQC Safe / Decryption Success
}

def apply_quantum_dark_theme(fig: go.Figure, title: str = "", height: int = 520) -> go.Figure:
    """Applies plotly_dark + #05060f canvas, clean margins, and unified fonts. Must NOT return FigureWidget."""

def render_plotly(fig: go.Figure) -> HTML:
    """Returns IPython.display.HTML(fig.to_html(full_html=False, include_plotlyjs='cdn', config={...}))."""
```

---

### 5.2 `src/math_engine/shor_qft.py` — Member V (`feat/math-v`)

**Endianness Contract:** Qiskit `QuantumCircuit(n)` uses little-endian bit ordering (`q[0]` = LSB $2^0$, `q[n-1]` = MSB $2^{n-1}$). Standard QFT maps $|x\rangle \mapsto \frac{1}{\sqrt{M}} \sum_{k=0}^{M-1} e^{+2\pi i x k / M}|k\rangle$: loop `target` from `n-1` down to `0` (`qc.h(target)`, then `qc.cp(np.pi / 2**(target - control), control, target)` for `control` from `target-1` down to `0`), followed by `qc.swap(i, n - 1 - i)` for `i in range(n // 2)`. Pure-NumPy fallback uses `np.fft.ifft(psi, norm="ortho")` (agrees with Qiskit `Statevector` to `<1e-12`).

```python
import numpy as np

HAS_QISKIT: bool  # True if qiskit imports cleanly

def simulate_bloch_qubit(
    phi: float,
    theta: float = np.pi / 2,
    apply_readout_h: bool = False,
) -> dict:
    """
    Act 0 1-qubit Qiskit circuit: H (if theta ~= pi/2 else RY(theta)) -> RZ(phi) [-> optional readout H].
    Returns:
    {
        "theta": float,
        "phi": float,
        "statevector": np.ndarray,      # complex128, shape (2,)
        "bloch_xyz": np.ndarray,        # float64, shape (3,) -> [2*Re(a* b), 2*Im(a* b), |a|^2 - |b|^2]
        "probs": np.ndarray,            # float64, shape (2,) -> [P(0), P(1)]
        "interf_probs": np.ndarray,     # float64, shape (2,) -> [P(0), P(1)] AFTER second Hadamard (H-RZ(phi)-H)
        "circuit_text": str,            # str(qc.draw("text"))
        "used_qiskit": bool,
    }
    """

def precompute_bloch_sweep(n_steps: int = 37, theta: float = np.pi / 2) -> dict:
    """
    Precomputes phi in np.linspace(0, 2*pi, n_steps) for 60fps client-side Plotly 3D Bloch slider.
    Returns:
    {
        "phis": np.ndarray,                 # float64, shape (n_steps,)
        "theta": float,
        "bloch_xyz": np.ndarray,            # float64, shape (n_steps, 3)
        "statevectors": np.ndarray,         # complex128, shape (n_steps, 2)
        "probs": np.ndarray,                # float64, shape (n_steps, 2)
        "interf_probs": np.ndarray,         # float64, shape (n_steps, 2)
        "sample_circuit_text": str,
        "used_qiskit": bool,
    }
    """

def build_qft_circuit(n_qubits: int, inverse: bool = False):
    """Returns explicit core qiskit.QuantumCircuit(n_qubits) using ONLY h, cp, swap (or None if not HAS_QISKIT)."""

def apply_qft_statevector(amplitudes: np.ndarray, inverse: bool = False) -> dict:
    """
    Evolves normalized complex128 amplitudes of shape (2**n,) through Qiskit Statevector + build_qft_circuit(n).
    Returns:
    {
        "qft_statevector": np.ndarray,      # complex128, shape (2**n,)
        "probs": np.ndarray,                # float64, shape (2**n,)
        "circuit_text": str,                # Full text drawing
        "circuit_preview_text": str,        # Compact 4-qubit QFT diagram + n-qubit gate summary
        "gate_counts": dict[str, int],      # {"h": int, "cp": int, "swap": int}
        "used_qiskit": bool,
    }
    """

def run_shor_qft_spectrum(N: int = 15, a: int = 7, n_count: int = 8, x0_offset: int = 0) -> dict:
    """
    Requires 1 < a < N and gcd(a, N) == 1. M = 2**n_count.
    Returns:
    {
        "N": int, "a": int, "n_count": int, "M": int, "true_r": int,
        "x_vals": np.ndarray,               # int64, shape (M,)
        "f_x": np.ndarray,                  # int64, shape (M,) -> a^x mod N
        "target_y": int,                    # f_x[x0_offset]
        "collapsed_xs": np.ndarray,         # int64, shape (L,)
        "psi_in": np.ndarray,               # complex128, shape (M,)
        "qft_statevector": np.ndarray,      # complex128, shape (M,)
        "qft_probs": np.ndarray,            # float64, shape (M,)
        "peak_ks": np.ndarray,              # int64, shape (K_peaks,)
        "circuit_preview_text": str,
        "gate_counts": dict[str, int],
        "used_qiskit": bool,
    }
    """

def compute_phase_wheel(collapsed_xs: np.ndarray, M: int, k_values: np.ndarray | None = None) -> dict:
    """
    Computes unit-circle phasors exp(+2j * pi * x_j * k / M) for k in k_values (default np.arange(M)).
    Returns:
    {
        "k_values": np.ndarray,             # int64, shape (K,)
        "phasors": np.ndarray,              # complex128, shape (K, L)
        "mean_resultant": np.ndarray,       # complex128, shape (K,)
        "alignment_score": np.ndarray,      # float64, shape (K,) in [0.0, 1.0]
    }
    """

def factor_via_continued_fractions(k_measured: int, M: int, N: int, a: int) -> dict:
    """
    Recovers period r & factors of N from k_measured / M convergents, handling retries explicitly.
    Returns:
    {
        "k_measured": int, "M": int, "N": int, "a": int,
        "convergents": list[tuple[int, int]],
        "candidate_r": int | None,
        "factors": tuple[int, int] | None,
        "status": str,  # "SUCCESS" | "RETRY_K_ZERO" | "RETRY_ODD_R" | "RETRY_TRIVIAL_ROOT" | "RETRY_NO_PERIOD"
        "explanation": str,
    }
    """

def simulate_shor_shots(shor_result: dict, max_shots: int = 8, seed: int = 42) -> list[dict]:
    """Born-rule samples k ~ qft_probs until SUCCESS or max_shots, returning list of factor_via_continued_fractions dicts."""
```

---

### 5.3 `src/math_engine/lattice_svp.py` — Member V (`feat/math-v`)

**Matrix Convention:** Basis vectors are **ROWS** of `basis` (`shape (dim, dim)`). Lattice points are `Z @ basis` (`shape (K, dim)`). Left-multiplication `U @ good_basis` with integer unimodular `det(U) == ±1` preserves the exact lattice and `|det(basis)|`. Default 2D CVP target MUST be `np.array([6.8, 5.1])` (verified: Good Basis `[[4,1],[1,4]]` succeeds at `[5, 5]` with dist `1.803`; Bad Basis `s=3` `[[43,22],[13,7]]` fails at `[22, 13]` with dist `17.13`).

```python
import numpy as np

def get_preset_good_basis(dim: int = 2) -> np.ndarray:
    """dim=2 -> [[4,1],[1,4]] (int64, det=15); dim=3 -> [[4,1,0],[1,4,1],[0,1,4]] (int64, det=56)."""

def make_unimodular_matrix(dim: int = 2, scramble_level: int = 3) -> np.ndarray:
    """Returns int64 U of shape (dim, dim) with exact det(U) == +1 (s=0 -> Identity)."""

def compute_hadamard_ratio(basis: np.ndarray) -> float:
    """Returns float in (0.0, 1.0]: (|det(B)| / prod(||b_i||_2))**(1/dim)."""

def scramble_basis(good_basis: np.ndarray, scramble_level: int = 3) -> dict:
    """
    Returns:
    {
        "good_basis": np.ndarray,           # int64, shape (dim, dim)
        "bad_basis": np.ndarray,            # int64, shape (dim, dim) -> U @ good_basis
        "unimodular_U": np.ndarray,         # int64, shape (dim, dim)
        "det_good": float, "det_bad": float, "det_U": int,
        "hadamard_good": float, "hadamard_bad": float,
        "scramble_level": int,
    }
    """

def generate_lattice_points(basis: np.ndarray, coord_range: int = 3) -> dict:
    """
    HARD CAP: if basis.shape[0] == 3, clamps coord_range = min(coord_range, 3) (<= 7^3 = 343 points).
    Returns:
    {
        "coords_int": np.ndarray,           # int64, shape (K, dim)
        "points": np.ndarray,               # float64, shape (K, dim)
        "norms": np.ndarray,                # float64, shape (K,)
    }
    """

def solve_exact_svp(good_basis: np.ndarray, search_range: int = 4) -> dict:
    """
    Returns:
    {
        "shortest_vector": np.ndarray,      # float64, shape (dim,)
        "lambda_1": float,
        "all_shortest": np.ndarray,         # float64, shape (M_min, dim)
    }
    """

def babai_cvp(
    basis: np.ndarray,
    target: np.ndarray,
    reference_good_basis: np.ndarray | None = None,
) -> dict:
    """
    Returns:
    {
        "target": np.ndarray,               # float64, shape (dim,)
        "babai_point": np.ndarray,          # float64, shape (dim,)
        "babai_coeffs": np.ndarray,         # int64, shape (dim,)
        "exact_coords": np.ndarray,         # float64, shape (dim,)
        "babai_distance": float,
        "true_closest_point": np.ndarray,   # float64, shape (dim,)
        "true_distance": float,
        "succeeded": bool,
    }
    """

def lll_reduce_with_steps(basis: np.ndarray, delta: float = 0.75, max_steps: int = 50) -> dict:
    """
    Runs LLL reduction on row-basis, recording snapshots for Plotly step slider.
    Returns:
    {
        "reduced_basis": np.ndarray,        # int64, shape (dim, dim)
        "steps": list[dict],                # [{"step_idx": int, "action": str, "basis": ndarray, "hadamard_ratio": float, "max_norm": float, "det": float}]
        "hadamard_initial": float,
        "hadamard_final": float,
    }
    """

def compute_dimension_escalation() -> dict:
    """
    Returns:
    {
        "dims": np.ndarray,                 # int64, shape (13,) -> [2, 3, 16, ..., 512, 768, 1024]
        "classical_log2_ops": np.ndarray,   # float64, shape (13,) -> 0.292 * dims
        "quantum_log2_ops": np.ndarray,     # float64, shape (13,) -> 0.265 * dims
        "milestones": list[dict],           # [{"dim": int, "label": str, "classical_bits": float, "quantum_bits": float}]
    }
    """
```

---

### 5.4 `src/math_engine/lwe_kyber.py` — Member V (`feat/math-v`)

```python
import numpy as np

DEFAULT_ALERT_MSG: str = "ALERT:OH2_TEMP_HIGH"
TOY_KYBER_Q: int = 97
TOY_KYBER_N: int = 8
TOY_KYBER_M: int = 12
TOY_KYBER_SIGMA_IDEAL: float = 1.5

def ascii_to_bits(text: str) -> np.ndarray:
    """Returns int64 array of shape (8 * len(text),) with big-endian bits in {0, 1}."""

def bits_to_ascii_safe(bits: np.ndarray) -> str:
    """Maps 8-bit chunks to printable ASCII (32..126) or '' (preserves exact character length)."""

def keygen_lwe(n: int = 8, m: int = 12, q: int = 97, sigma: float = 1.5, seed: int = 42) -> dict:
    """
    Ensures A[:n, :n] is invertible mod q, s in {-1,0,1}^n (2 <= ||s||_1 <= 4), and e[:n] != 0 whenever sigma > 0.
    Returns:
    {
        "A": np.ndarray,                    # int64, shape (m, n)
        "s": np.ndarray,                    # int64, shape (n,) centered in {-1, 0, 1}
        "s_mod_q": np.ndarray,              # int64, shape (n,) in [0, q-1]
        "e": np.ndarray,                    # int64, shape (m,) centered noise
        "t": np.ndarray,                    # int64, shape (m,) -> (A @ s + e) mod q
        "q": int, "n": int, "m": int, "sigma": float,
    }
    """

def gaussian_elimination_mod_q(A: np.ndarray, t: np.ndarray, q: int = 97) -> dict:
    """
    Solves A[:n] @ s_hat = t[:n] (mod q) over F_q via pow(pivot, q-2, q).
    Returns:
    {
        "s_hat_mod_q": np.ndarray,          # int64, shape (n,)
        "s_hat_centered": np.ndarray,       # int64, shape (n,)
        "rank": int,
        "pivot_steps": list[str],
    }
    """

def encrypt_mini_kyber(
    plaintext: str, A: np.ndarray, t: np.ndarray, q: int = 97, sigma: float = 1.5, seed: int = 101
) -> dict:
    """
    Bitwise LWE encryption: u[j] = (A.T @ r + e1) mod q, v[j] = (t @ r + e2 + mu*(q//2)) mod q.
    Returns:
    {
        "u": np.ndarray,                    # int64, shape (L_bits, n)
        "v": np.ndarray,                    # int64, shape (L_bits,)
        "noise_deltas": np.ndarray,         # int64, shape (L_bits,) exact (e.T r - s.T e1 + e2) if tracked or None
        "bits_orig": np.ndarray,            # int64, shape (L_bits,)
        "plaintext_orig": str,
        "q": int, "sigma": float,
    }
    """

def decrypt_mini_kyber(u: np.ndarray, v: np.ndarray, s_key: np.ndarray, q: int = 97) -> dict:
    """
    Computes d_centered in [-(q//2), q//2]; decodes bit = 0 if abs(d_centered) < q/4.0 else 1.
    Returns:
    {
        "bits_dec": np.ndarray,             # int64, shape (L_bits,)
        "text_dec": str,
        "d_centered": np.ndarray,           # int64, shape (L_bits,)
    }
    """

def run_goldilocks_telemetry_demo(
    plaintext: str = DEFAULT_ALERT_MSG,
    sigma: float = 1.5,
    q: int = 97,
    n: int = 8,
    m: int = 12,
    seed: int = 42,
) -> dict:
    """
    Runs keygen + encrypt + legit decrypt + Gaussian-elimination attacker decrypt.
    Returns:
    {
        "plaintext": str, "sigma": float, "q": int, "quarter_q": float,
        "keygen": dict, "attack": dict,
        "legit_text": str, "attacker_text": str,
        "legit_ber": float, "attacker_ber": float,
        "noise_residuals": np.ndarray,      # int64, shape (L_bits,) -> centered (d - mu*(q//2)) mod q
        "zone_label": str,                  # "CRACKED_ZERO_NOISE" | "GOLDILOCKS_SECURE" | "DECRYPTION_FAILURE"
    }
    """

def sweep_mini_kyber_noise(
    sigmas: np.ndarray | None = None,
    plaintext: str = DEFAULT_ALERT_MSG,
    q: int = 97,
) -> dict:
    """
    Sweeps sigmas (default [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 8.0, 12.0, 18.0, 25.0]).
    Returns:
    {
        "sigmas": np.ndarray,               # float64, shape (S,)
        "demos": list[dict],                # list of S run_goldilocks_telemetry_demo dicts
        "legit_bers": np.ndarray,           # float64, shape (S,)
        "attacker_bers": np.ndarray,        # float64, shape (S,)
    }
    """

def run_qft_showdown(
    N_rsa: int = 15,
    a_rsa: int = 7,
    n_qubits: int = 8,
    q_lwe: int = 97,
    sigmas: np.ndarray | None = None,
    seed: int = 42,
) -> dict:
    """
    Act 4 Differentiator: Runs REAL n_qubits Qiskit QFT Statevector on RSA (a^x mod N) vs LWE phase-kickback
    signal exp(-2j*pi*((a(x).s + e_x) mod q)/q) across sigmas (default [0, 2, 4, 7, 10, 14, 19, 25, 35]).
    Returns:
    {
        "n_qubits": int, "M": int, "q_lwe": int,
        "freqs": np.ndarray,                # int64, shape (M,)
        "rsa_probs": np.ndarray,            # float64, shape (M,)
        "rsa_snr": float,
        "rsa_entropy_norm": float,
        "sigmas": np.ndarray,               # float64, shape (S,)
        "lwe_probs": np.ndarray,            # float64, shape (S, M)
        "lwe_snrs": np.ndarray,             # float64, shape (S,)
        "lwe_entropies_norm": np.ndarray,   # float64, shape (S,)
        "used_qiskit": bool,
    }
    """
```

---

### 5.5 Visuals, Games & Narrative Modules — Members N & P

#### `src/visuals/shor_views.py` — Member N (`feat/visuals-n`)
- `build_bloch_sphere_figure(bloch_sweep: dict) -> go.Figure`:
  2-panel Plotly figure (`[{"type": "scene"}, {"type": "xy"}]`): Left = rotatable **3D Bloch Sphere** wireframe + glowing state vector arrow + equator trajectory; Right = live wave-interference readout bars $P_{\text{interf}}(0)=\cos^2(\phi/2)$ vs. $P_{\text{interf}}(1)=\sin^2(\phi/2)$. Native Plotly slider over $\phi \in [0, 2\pi]$ using `frames` with `redraw=True`.
- `build_shor_phase_wheel_figure(shor_result: dict, phase_wheel: dict, k_step: int = 4) -> go.Figure`:
  2-panel figure: Left = modular sequence $a^x \bmod N$ & Qiskit QFT probability spectrum with moving cursor at $k$; Right = **Complex Unit-Circle Phase Wheel** showing individual phasors $e^{2\pi i x_j k / M}$ snapping into constructive alignment at $k \approx m \cdot M / r$ + resultant vector $|\bar{z}(k)|$. Includes `updatemenus` preset buttons for peak $k$ vs. destructive $k$.
- `build_act0_act1_live_widget() -> "ipywidgets.Widget"`:
  Live-kernel `ipywidgets` control (`IntSlider`/`FloatSlider` with `continuous_update=False` + `Dropdown` for $(N, a) \in \{(15, 7), (15, 2), (15, 14\text{ trivial}), (21, 2), (21, 4\text{ odd-}r)\}$ + `widgets.Output()`) displaying live Qiskit circuit text & Continued Fractions retry table.

#### `src/visuals/lattice_views.py` — Member N (`feat/visuals-n`)
- `build_2d_lattice_scrambler_figure(good_basis: np.ndarray | None = None, target: np.ndarray | None = None, max_scramble: int = 5) -> go.Figure`:
  Plotly native slider over unimodular scramble level $s \in \{0, \dots, 5\}$ showing invariant-area fundamental parallelogram, basis vectors, **SVP circle of radius $\lambda_1$**, Hadamard ratio gauge readout, and **Babai CVP** rounding vector (succeeding at $s=0$ on `[6.8, 5.1]`, failing dramatically at $s \ge 2$).
- `build_3d_svp_lattice_figure(scramble_level: int = 2) -> go.Figure`:
  Rotatable **3D Lattice (`<= 343` points)** with `updatemenus` toggle between **Good Basis** and **Unimodular Bad Basis** + translucent **3D SVP Sphere ($\lambda_1$)** + 3D parallelepiped edges.
- `build_lll_steps_figure(lll_result: dict) -> go.Figure`:
  Plotly native step slider scrubbing every Size-Reduction and Lovász-Swap snapshot of `lll_reduce_with_steps`, plotting the basis vectors un-skewing alongside the rising Hadamard ratio curve.
- `build_dimension_escalation_figure(esc_data: dict) -> go.Figure`:
  Log-scale hardness chart ($\log_2$ classical vs. quantum SVP operations across $d = 2 \dots 1024$) highlighting why 2D/3D lattices are visual toys while **ML-KEM-768 ($d=768$)** resists both classical supercomputers and quantum computers ($2^{203}$ quantum ops).
- `build_act2_live_widget() -> "ipywidgets.Widget"`:
  `ipywidgets` (`continuous_update=False` + `widgets.Output()`) custom CVP target $(w_x, w_y)$ tester.

#### `src/visuals/lwe_showdown_views.py` — Member N (`feat/visuals-n`)
- `build_lwe_noise_zones_figure(sweep_data: dict) -> go.Figure`:
  2-panel Plotly native $\sigma$-slider figure: Left = 152-bit decryption residual scatter $\Delta_j$ bounded by the $\pm q/4 = \pm 24.25$ red failure walls; Right = Legitimate Receiver vs. Gaussian-Elimination Attacker Bit-Accuracy curves across all 3 Goldilocks zones.
- `build_mini_kyber_encryptor_html(sweep_data: dict | None = None) -> str`:
  Self-contained IIFE-scoped inline vanilla JS `HTML` widget (`id="kyber-act3-*"`) seeded with `"ALERT:OH2_TEMP_HIGH"` (plus editable 19-char telemetry input, continuous $\sigma$ slider, live $\mathbf{A}\mathbf{s}+\mathbf{e} \pmod{97}$ matrix inspector, Attacker $\mathbb{F}_{97}$ Gaussian Elimination view vs. Receiver Decryption view, and ₹75-Lakh factory downtime status badge).
- `build_qft_showdown_figure(showdown_data: dict) -> go.Figure`:
  **Act 4 Grand Showdown:** Side-by-side real 8-qubit Qiskit QFT spectrum — Left: RSA ($7^x \bmod 15$) unbreakable periodic spikes; Right: LWE ($\mathbf{A}\mathbf{s}+\mathbf{e} \bmod 97$) where the $\sigma=0$ spike **melts into flat quantum white noise** as the learner drags the native Plotly $\sigma$ slider, updating live **Peak-to-Noise (SNR)** and **Normalized Spectral Entropy** indicators.
- `build_act3_act4_live_widget() -> "ipywidgets.Widget"`:
  `ipywidgets` (`continuous_update=False` + `widgets.Output()`) live Python kernel Mini-Kyber message encryptor.

#### `src/visuals/games.py` — Member P (`feat/content-p`)
- `build_crack_the_lattice_html() -> str`:
  Self-contained IIFE-scoped inline HTML5 `<canvas>` + vanilla JS game (`id="game-lattice-act5-*"`): player adjusts integer coefficients $(z_1, z_2)$ on a unimodular-scrambled Bad Basis to land inside the $\lambda_1 = \sqrt{17} \approx 4.123$ SVP target ring, with live Euclidean norm meter, step counter, and "Run LLL Hint" toggle.
- `build_knowledge_check_html() -> str`:
  Self-contained IIFE-scoped inline vanilla JS 3-question interactive quiz (`id="quiz-act5-*"`) testing: (Q1) Quantum Phase Interference & Shor's QFT on RSA, (Q2) Good vs. Bad Lattice Basis & ML-KEM-768 dimension scaling, (Q3) Goldilocks LWE Noise ($\sigma=0$ vs. ideal $\sigma$ vs. $\ge q/4$) protecting `"ALERT:OH2_TEMP_HIGH"`.

#### `src/content/narrative.py` — Member P (`feat/content-p`)
- `get_hero_header_html() -> str`: Title banner, Intrino *"Two Frontiers, One New Dimension"* framing card (3D Spatial Digital Twin + AI thermal alert `"ALERT:OH2_TEMP_HIGH"` + ₹75 Lakhs / 13-min downtime stakes), and executive answers to CEO Sridhar Shankar's 2 Core Questions.
- `get_act_intro_html(act_num: int) -> str`: Styled dark-card narrative for `act_num in {0, 1, 2, 3, 4, 5}` (beginner analogy first + what to scrub/click in the visual below).
- `get_act_math_dropdown_html(act_num: int) -> str`: Collapsible `<details><summary>Deep-Dive Mathematical Proof (Click to Expand)</summary>...</details>` block for `act_num in {0, 1, 2, 3, 4}` so advanced judges see rigorous equations without overwhelming beginners.
- `get_closing_summary_html() -> str`: Classical vs. Quantum vs. Lattice PQC comparison matrix + NIST FIPS 203 (ML-KEM) migration takeaway for Industry 4.0 Cloud Digital Twins.

---

### 5.6 `PQC_Visual_Tutorial.ipynb` Blueprint — Member V (`feat/math-v`)

Keep every code cell to **2–4 lines** with crisp Markdown Act headers:
1. **Cell 1 (Code):** Kaggle/Colab `<20s` bootstrap (`qiskit` check + `git clone` fallback).
2. **Cell 2 (Code):** Imports + `HTML(get_hero_header_html())`.
3. **Act 0 (Cells 3–5):** `HTML(get_act_intro_html(0))` → `render_plotly(build_bloch_sphere_figure(precompute_bloch_sweep()))` + Qiskit `H + RZ(φ)` circuit printout → `HTML(get_act_math_dropdown_html(0))`.
4. **Act 1 (Cells 6–9):** `HTML(get_act_intro_html(1))` → `render_plotly(build_shor_phase_wheel_figure(...))` → `build_act0_act1_live_widget()` (live Qiskit circuit + Continued Fractions retry table) → `HTML(get_act_math_dropdown_html(1))`.
5. **Act 2 (Cells 10–14):** `HTML(get_act_intro_html(2))` → `render_plotly(build_2d_lattice_scrambler_figure())` → `render_plotly(build_3d_svp_lattice_figure())` → `render_plotly(build_lll_steps_figure(...))` & `render_plotly(build_dimension_escalation_figure(...))` → `build_act2_live_widget()` + `HTML(get_act_math_dropdown_html(2))`.
6. **Act 3 (Cells 15–18):** `HTML(get_act_intro_html(3))` → `render_plotly(build_lwe_noise_zones_figure(sweep_mini_kyber_noise()))` → `HTML(build_mini_kyber_encryptor_html())` → `HTML(get_act_math_dropdown_html(3))`.
7. **Act 4 (Cells 19–21):** `HTML(get_act_intro_html(4))` → `render_plotly(build_qft_showdown_figure(run_qft_showdown()))` + `build_act3_act4_live_widget()` → `HTML(get_act_math_dropdown_html(4))`.
8. **Act 5 (Cells 22–24):** `HTML(get_act_intro_html(5))` → `HTML(build_crack_the_lattice_html())` → `HTML(build_knowledge_check_html())` + `HTML(get_closing_summary_html())`.

---

## 6. Automated QA Suite (`tests/test_math_and_perf.py`) — Member P (`feat/content-p`)

`pytest -q` MUST pass 100% of these checks in `<5 seconds`:
1. **Qiskit Bloch & QFT Accuracy:** `simulate_bloch_qubit(phi)` satisfies `||bloch_xyz||_2 == 1.0`, `interf_probs` matches `[cos²(phi/2), sin²(phi/2)]` within `1e-9`, `used_qiskit is True`, and `apply_qft_statevector` matches `np.fft.ifft(..., norm="ortho")` within `1e-11`.
2. **Shor Factoring & Retries:** `(N=15, a=7)` recovers `(3, 5)`; `(N=21, a=2)` recovers `(3, 7)` via Continued Fractions convergent `1/6`; `k=0`, `(N=15, a=14)`, and `(N=21, a=4)` emit `"RETRY_K_ZERO"`, `"RETRY_TRIVIAL_ROOT"`, and `"RETRY_ODD_R"`.
3. **Lattice Invariants & 343-Point Cap:** `abs(det_good) == abs(det_bad)` for $s \in \{0..6\}$; `babai_cvp` on `[6.8, 5.1]` succeeds at $s=0$ and fails (`succeeded is False`) at $s=3$; `lll_reduce_with_steps` restores Hadamard ratio $> 0.75$; 3D `generate_lattice_points(..., coord_range=9)` clamps to `<= 343` points.
4. **Goldilocks Mini-Kyber (`"ALERT:OH2_TEMP_HIGH"`):**
   - `sigma = 0.0` $\implies$ `legit_text == "ALERT:OH2_TEMP_HIGH"` AND `attacker_text == "ALERT:OH2_TEMP_HIGH"` (`zone_label == "CRACKED_ZERO_NOISE"`).
   - `sigma = 1.5` $\implies$ `legit_text == "ALERT:OH2_TEMP_HIGH"` (`legit_ber == 0.0`) AND `attacker_text != "ALERT:OH2_TEMP_HIGH"` (`attacker_ber > 0.25`, `zone_label == "GOLDILOCKS_SECURE"`).
   - `sigma = 25.0` $\implies$ `legit_ber > 0.20` (`zone_label == "DECRYPTION_FAILURE"`).
5. **Act 4 Showdown & Viewer Safety:** `lwe_snrs[0] > 5.0 * lwe_snrs[-1]` and `lwe_entropies_norm[-1] > lwe_entropies_norm[0]`; no `build_*_figure` returns `go.FigureWidget`; full pipeline executes in `<3.0s`.

---

## 7. Parallel Task Board, Model Routing & 5-Hour Checkpoint Schedule

### Git Workflow Rule
Commit continuously (every 20–30 min) on your assigned branch (`feat/visuals-n`, `feat/math-v`, `feat/content-p`) with descriptive messages—judges audit commit history! At each checkpoint, open/merge clean fast-forward PRs into `main` (zero overlapping files = zero conflicts), then `git pull origin main` into your feature branch.

### Parallel Task Board by Member + Branch + Model
| Time (IST) | Member N (`feat/visuals-n` · 40%) | Member V (`feat/math-v` · 35%) | Member P (`feat/content-p` · 25%) |
|---|---|---|---|
| **11:00 – 11:20** *Smoke Test* | **[Local Qwen 4 35B Basalt / Gemini 4 Neon]** Build `src/visuals/theme.py` (`#05060f`, `render_plotly`) + rapid 3D Bloch prototype. | **[Gemini AI Pro Carbon]** Commit `HANDOFF.md` + empty `__init__.py` scaffold to `main`; start `shor_qft.py`. | **[Codex Plus]** Run **Kaggle Public-Viewer Smoke Test**: verify Internet ON, `!pip install -q qiskit`, `git clone`, Plotly 3D `redraw=True` slider, and inline `<script>` HTML in Kaggle's **logged-out/read-only view**. |
| **11:20 – 12:35** *Acts 0–2 MVP* | **[Gemini 4 Carbon + Local Qwen 4 35B]** Implement `shor_views.py` (Act 0 3D Bloch + Act 1 Phase Wheel) & `lattice_views.py` (2D Scrambler, 3D SVP Sphere `<=343` pts, LLL slider, Escalation chart). | **[Gemini AI Pro Carbon / Neon]** Finish `shor_qft.py` & `lattice_svp.py`; verify exact dict keys against §5.2–5.3; scaffold Acts 0–2 in `PQC_Visual_Tutorial.ipynb`. | **[Codex Plus]** Write Act 0–2 cards & `<details>` LaTeX in `narrative.py`; write Acts 0–2 unit tests in `tests/test_math_and_perf.py`; commit `requirements.txt`. |
| **12:35 PM** | **CHECKPOINT 1 MERGE:** Merge `feat/math-v`, `feat/visuals-n`, `feat/content-p` → `main`. Run `pytest -q`. | | |
| **12:35 – 1:50** *Acts 3–5 + Games* | **[Gemini 4 Carbon + Local Qwen 4 35B]** Implement `lwe_showdown_views.py` (Act 3 Noise Zones slider, inline JS Mini-Kyber widget, Act 4 RSA-vs-LWE QFT Showdown). | **[Gemini AI Pro Carbon]** Implement `lwe_kyber.py` ($\mathbb{F}_{97}$ Gaussian elim, `"ALERT:OH2_TEMP_HIGH"` Goldilocks demo, 8-qubit Qiskit QFT showdown); assemble full Acts 0–5 `PQC_Visual_Tutorial.ipynb`. | **[Codex Plus / OpenCode]** Implement `src/visuals/games.py` ("Crack the Lattice" canvas game + 3-Q Quiz), finish Acts 3–5 `narrative.py`, complete `test_math_and_perf.py`. |
| **1:50 PM** | **CHECKPOINT 2 MERGE:** Merge all 3 branches → `main`. Full `pytest` + end-to-end local notebook `Run All` (`<20s`). | | |
| **1:50 – 2:25** *1M Audit & Thumbnail* | **[AI Studio Pro / AGY Argon 1M-Context]** Run full-repo cross-file audit (endianness, Plotly 3D `redraw=True`, dark contrast, mobile/viewer width); render **`560 × 280` PNG** Card Thumbnail + 3D screen clips. | **[Gemini AI Pro / ChatGPT Go]** Fix any audit findings in `src/math_engine/*` & `PQC_Visual_Tutorial.ipynb`; verify clean cell outputs & 2–4 line cell discipline. | **[Codex Plus]** Draft `README.md` & `KAGGLE_WRITEUP.md` ($\le 500$ words, answering CEO Sridhar Shankar's 2 questions); run Google Colab `Run All` QA. |
| **2:25 PM** | **CHECKPOINT 3 (FEATURE FREEZE):** Merge audit polish → `main`. Zero new features after 2:25 PM. | | |
| **2:25 – 2:55** *Hard Freeze Prep* | **[Local Qwen 4 35B / UI]** Export high-res gallery screenshots + hand `560 × 280` PNG & 3D clips to Member P. | **[Gemini AI Pro]** Final `nbformat` + clean execution check on `PQC_Visual_Tutorial.ipynb`; update `HANDOFF.md` status to `FROZEN`. | **[Browser + Recorder]** Import `PQC_Visual_Tutorial.ipynb` on Kaggle, run `"Save & Run All (Commit)"`, verify public saved viewer interactivity. |
| **2:55 – 3:50** *Media & Writeup* | Review YouTube link, thumbnail crop (`560 × 280`), and public GitHub commit graph across all 3 member branches. | Standby hotfix guard only; verify public repo visibility & Colab/Kaggle links in `README.md`. | Record & upload **$\le 3$-min Public YouTube Video** (Act 0 Bloch + Digital Twin hook → Shor QFT → Lattice SVP/LLL → Goldilocks `"ALERT:OH2_TEMP_HIGH"` + Act 4 Showdown); populate all **7 Kaggle Writeup items**. |
| **3:50 – 4:05** *Final Submit* | Final verification check on live GitHub + Kaggle links in incognito window. | **Before 4:00 PM IST:** Final clean `git push origin main` on registered GitHub repo. | **4:00 – 4:05 PM IST:** Click **"Submit"** (NOT Draft!) on `kaggle.com/competitions/quantum-learn-a-thon`. |

---

## 8. Mandatory 7-Item Kaggle Writeup Submission Checklist (4:00 PM – 5:00 PM IST)

Member P verifies every single box before clicking **Submit**:
- [ ] **1. Title (`10–80 chars`):** `<Team Name> - Shielding 3D Digital Twins with Lattice PQC` *(verify exact char count `<= 80`)*
- [ ] **2. Subtitle (`max 140 chars`):** `<RegNo1> <Full Name 1>, <RegNo2> <Full Name 2>, <RegNo3> <Full Name 3>` *(verify `<= 140` chars)*
- [ ] **3. Card & Thumbnail Image:** Exact **`560 × 280` px PNG** (`file` / `identify` verified; dark `#05060f` theme contrasting QFT spike vs. 3D Lattice SVP sphere)
- [ ] **4. Track Selected:** `Track 04 · Post-Quantum Cryptography`
- [ ] **5. Media Gallery:** High-res visual screenshots (Act 0 Bloch, Act 1 Phase Wheel, Act 2 3D Lattice, Act 4 QFT Showdown) + **Public YouTube Video ($\le 3:00$ min, verified playable in incognito)**
- [ ] **6. Project Description ($\le 500$ words):** Explicitly weaves *Digital Twin, Quantum Computing, Spatial Technologies, AI*, answers *Why Quantum?* + *Beginner Bloch Primer*, and highlights the 6-Act interactive Qiskit + Plotly architecture
- [ ] **7. Required Links & Final State:** Public Kaggle Notebook URL (tested in incognito saved viewer) + Exact Registered Public GitHub Repo URL + Clicked **"Submit"** (confirmed **Submitted**, NOT Draft!)
