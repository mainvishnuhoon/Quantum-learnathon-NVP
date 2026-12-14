# HANDOFF.md — Quantum-Learn-A-Thon (Track 04: Post-Quantum Cryptography)

> \\\*\\\*Theme:\\\*\\\* \\\*"Two Frontiers, One New Dimension"\\\* — Securing Cloud-Hosted 3D Spatial Digital Twins from Quantum Decryption
> \\\*\\\*Round 1 Sprint Window:\\\*\\\* 11:00 AM – 4:00 PM IST, 14 Dec 2026 (Kaggle Writeup Window: 4:00 PM – 5:00 PM IST)
> \\\*\\\*Round 2 Offline Finals:\\\*\\\* 15 Dec 2026, 10:00 AM – 2:00 PM IST at VIT Chennai
> \\\*\\\*Sole Contract Editor:\\\*\\\* Member V (`feat/math-v`) at scheduled merge checkpoints only.

\---

## 1\. Judging Rubric \& Intrino CEO Mandate Alignment

### 100-Point Rubric Mapping

|Criterion|Weight|Our Architectural Anchor|
|-|-:|-|
|**Quantum Technical Accuracy**|**25**|Real Qiskit 1.x/2.x `QuantumCircuit` + exact `Statevector` (`H`, `RZ`, `CP`, `SWAP`), exactContinued Fractions with odd-$r$/trivial-root retries, exact unimodular ($\\det(U)=\\pm 1$) SVP/CVP/LLL, exact LWE/Mini-Kyber over $\\mathbb{F}\_{97}$|
|**Visual Clarity \& Storytelling**|**25**|Unified `#05060f` dark space canvas (`quantum-learn-a-thon.github.io` palette), 6-Act story framed around an AI-monitored Smart Factory 3D Spatial Digital Twin (`"ALERT:OH2\\\_TEMP\\\_HIGH"`, where 13 min downtime = ₹75 Lakhs)|
|**Interactivity \& Hands-On Learning**|**25**|**Dual-layer Kaggle-proof interactivity:** 100% client-side 60fps Plotly native `sliders`/`updatemenus`/`frames` + self-contained inline vanilla JS widgets (`IPython.display.HTML`) + live-kernel `ipywidgets` (`continuous\\\_update=False`)|
|**Beginner Accessibility**|**15**|**Act 0 30-second 3D Bloch Sphere primer** teaching Superposition \& Phase Interference *before* Shor's math; plain-English intuition first, collapsible `<details>` LaTeX proofs second|
|**Technical Execution \& Polish**|**10**|`<20s` cold boot on Kaggle \& Colab, zero `qiskit-aer`, zero `go.FigureWidget`, $7^3=343$ 3D point cap, automated `pytest` math + latency suite|

### Intrino CEO Sridhar Shankar's Live Mandate Checklist

* **4 Focus Areas Woven Naturally:** *Digital Twin* (smart factory overhead conveyor line OH2) × *Spatial Technologies* (cloud-streamed 3D spatial twin geometry \& telemetry) × *AI* (predictive thermal anomaly alert `"ALERT:OH2\\\_TEMP\\\_HIGH"`) × *Quantum Computing* (Shor's QFT threat vs. ML-KEM lattice shield).
* **2 Core Questions Answered Explicitly in Act 0 \& `KAGGLE\\\_WRITEUP.md`:**

  1. **Why Quantum?** Classical supercomputers/GPUs require sub-exponential/astronomical time to factor RSA-2048, whereas Shor's Quantum Fourier Transform (QFT) exploits quantum phase interference to extract modular periods in polynomial time—exposing recorded cloud Digital Twin telemetry to *"Harvest Now, Decrypt Later"* attacks unless upgraded to **Lattice-Based PQC (LWE / NIST FIPS 203 ML-KEM Kyber)**.
  2. **Teach Laypeople First:** Act 0 starts with a zero-jargon **1-qubit Qiskit 3D Bloch Sphere** (`H` + `RZ(φ)` + interference readout) so any beginner sees how phase angles steer constructive vs. destructive wave interference before encountering $a^x \\bmod N$.

\---

## 2\. Exact Repository Tree \& Strict File Ownership (Zero Merge Conflicts)

**Golden Rule:** No two members ever edit the same file. Keep all `\\\_\\\_init\\\_\\\_.py` files empty (docstring only) and always import submodules directly (`from src.math\\\_engine.shor\\\_qft import ...`) to prevent `\\\_\\\_init\\\_\\\_.py` merge conflicts.

```text
.
├── PQC\\\_Visual\\\_Tutorial.ipynb          # \\\[Member V | feat/math-v] Sole .ipynb assembler (2–4 lines/cell)
├── HANDOFF.md                         # \\\[Member V | feat/math-v] Sole contract editor at checkpoints
├── README.md                          # \\\[Member P | feat/content-p] Setup, architecture, Colab/Kaggle links
├── KAGGLE\\\_WRITEUP.md                  # \\\[Member P | feat/content-p] <=500 words + all 7 Kaggle checklist items
├── requirements.txt                   # \\\[Member P | feat/content-p] numpy, scipy, plotly, ipywidgets, qiskit, nbformat, pytest
├── src/
│   ├── \\\_\\\_init\\\_\\\_.py                    # \\\[Member V | feat/math-v] Empty package marker
│   ├── math\\\_engine/
│   │   ├── \\\_\\\_init\\\_\\\_.py                # \\\[Member V | feat/math-v] Empty package marker
│   │   ├── shor\\\_qft.py                # \\\[Member V | feat/math-v] Act 0 Qiskit Bloch + Act 1 Shor/QFT/PhaseWheel/CF
│   │   ├── lattice\\\_svp.py             # \\\[Member V | feat/math-v] Act 2 2D/3D Lattices, Unimodular, SVP, Babai, LLL, Escalation
│   │   └── lwe\\\_kyber.py               # \\\[Member V | feat/math-v] Act 3 LWE/Mini-Kyber + Act 4 RSA-vs-LWE Qiskit QFT Showdown
│   ├── visuals/
│   │   ├── \\\_\\\_init\\\_\\\_.py                # \\\[Member N | feat/visuals-n] Empty package marker
│   │   ├── theme.py                   # \\\[Member N | feat/visuals-n] #05060f palette, Plotly dark template, HTML renderer
│   │   ├── shor\\\_views.py              # \\\[Member N | feat/visuals-n] Act 0 3D Bloch Sphere + Act 1 Phase Wheel \\\& QFT Spectrum
│   │   ├── lattice\\\_views.py           # \\\[Member N | feat/visuals-n] Act 2 2D/3D Scrambler, SVP Sphere, Babai, LLL, Escalation
│   │   ├── lwe\\\_showdown\\\_views.py      # \\\[Member N | feat/visuals-n] Act 3 Noise Zones + JS Mini-Kyber + Act 4 QFT Showdown
│   │   └── games.py                   # \\\[Member P | feat/content-p] Act 5 "Crack the Lattice" JS Canvas Game + 3-Q Quiz
│   └── content/
│       ├── \\\_\\\_init\\\_\\\_.py                # \\\[Member P | feat/content-p] Empty package marker
│       └── narrative.py               # \\\[Member P | feat/content-p] Act 0–5 story banners, Digital Twin cards, <details> LaTeX
└── tests/
    └── test\\\_math\\\_and\\\_perf.py          # \\\[Member P | feat/content-p] pytest accuracy, Qiskit parity, 343-pt cap, <20s perf
```

*(Note: Member N exports the exact **`560 × 280` PNG** Kaggle Card Thumbnail and 3D screen-capture clips outside tracked source files or hands them directly to Member P at 2:55 PM for the Kaggle Writeup \& YouTube video.)*

\---

## 3\. Non-Negotiable Technical Guardrails

1. **Qiskit 1.x / 2.x Core Only (`<20s` Boot):**

   * **BANNED:** `qiskit-aer`, `Aer`, ` BasicAer`, `execute()`, `transpile()` onto backends.
   * **REQUIRED:** `from qiskit import QuantumCircuit` and `from qiskit.quantum\\\_info import Statevector`. Build circuits explicitly with `qc.h()`, `qc.ry()`, `qc.rz()`, `qc.cp()`, `qc.swap()`. Evolve via `Statevector.from\\\_instruction(qc)` or `Statevector(psi\\\_in).evolve(qc)` (`<5ms` for 8 qubits). Provide a pure-NumPy fallback (`np.fft.ifft(..., norm="ortho")`) **only** when `HAS\\\_QISKIT == False`.
2. **Kaggle Public-Viewer-Proof Interactivity:**

   * **BANNED:** `plotly.graph\\\_objects.FigureWidget` (freezes blank in Kaggle's static public viewer) and hardcoded `pio.renderers.default = "colab"`.
   * **PRIMARY LAYER (Client-Side 60fps JS):** Every `build\\\_\\\*\\\_figure(...)` returns a standard `go.Figure` configured with native `layout.sliders`, `layout.updatemenus`, and (where animated) `frames`.
   * **CRITICAL 3D PLOTLY RULE:** Whenever `frames` update `go.Scatter3d`, `go.Surface`, or `go.Cone` traces, slider steps and play buttons **MUST** pass `{"frame": {"duration": 0, "redraw": True}, "mode": "immediate"}` (`redraw=False` silently fails on WebGL 3D traces!).
   * **DISPLAY WRAPPER:** Render all Plotly figures in notebook cells via `render\\\_plotly(fig)` from `src/visuals/theme.py`, which wraps `fig.to\\\_html(full\\\_html=False, include\\\_plotlyjs="cdn", config={"responsive": True, "displaylogo": False})` inside `IPython.display.HTML` so Kaggle's saved public view renders 100% interactively without a live kernel.
   * **SECONDARY LAYER (Coordinator Spec + Live Edit / Voila):** Each Act exposes an optional compact `ipywidgets` companion (`continuous\\\_update=False` + `widgets.Output()`) plus self-contained IIFE-scoped vanilla JS `IPython.display.HTML` widgets for Act 3 Mini-Kyber and Act 5 Mini-Games.
3. \*\* Kaggle / Colab Cell 1 Bootstrap Snippet (`PQC\\\_Visual\\\_Tutorial.ipynb`):\*\*

```python
# Cell 1: Zero-Friction Bootstrap (<20s on Kaggle \\\& Colab; graceful offline check)
import os, sys, subprocess, importlib.util
REPO\\\_URL = "https://github.com/<ORG\\\_OR\\\_USER>/<REGISTERED\\\_REPO>.git"  # V sets exact registered URL
if importlib.util.find\\\_spec("qiskit") is None:
    try: subprocess.check\\\_call(\\\[sys.executable, "-m", "pip", "install", "-q", "qiskit"], timeout=60)
    except Exception: print("Offline mode detected: enable Kaggle 'Internet ON' for Qiskit (using NumPy fallback).")
if not os.path.isdir("src") and os.path.isdir("/kaggle/working"):
    clone\\\_dir = "/kaggle/working/repo\\\_src"
    if not os.path.isdir(clone\\\_dir):
        subprocess.run(\\\["git", "clone", "--depth", "1", REPO\\\_URL, clone\\\_dir], check=False)
    if os.path.isdir(clone\\\_dir) and clone\\\_dir not in sys.path:
        sys.path.insert(0, clone\\\_dir)
```

\---

## 4\. Tuned \& Verified Toy-Kyber Parameters (`"ALERT:OH2\\\_TEMP\\\_HIGH"`)

Mathematically verified to guarantee deterministic behavior across all 3 Goldilocks Noise regimes:

|Parameter|Value|Mathematical \& Pedagogical Verification|
|-|-|-|
|`DEFAULT\\\_ALERT\\\_MSG`|`"ALERT:OH2\\\_TEMP\\\_HIGH"`|Exact 19 ASCII bytes = **152 bits** (Smart Factory Overhead Line 2 thermal alert; 13 min downtime = ₹75 Lakhs).|
|`TOY\\\_KYBER\\\_Q` ($q$)|**`97`** (Prime)|$\\mathbb{Z}*{97} = \\mathbb{F}*{97}$ is a prime field: every non-zero pivot has an exact inverse $p^{95} \\bmod 97$ for clean Gaussian Elimination. Half-modulus $\\lfloor q/2 \\rfloor = 48$; decision threshold $q/4 = 24.25$ (`\|d\\\_centered\| <= 24 -> 0`, `>= 25 -> 1`). Guaranteed 0 bit flips whenever total decryption noise $\|\\Delta\| \\le 23$.|
|`TOY\\\_KYBER\\\_N` ($n$)|**`8`**|Secret vector $\\mathbf{s} \\in {-1, 0, 1}^8$ ($2 \\le \|\\mathbf{s}\|\_1 \\le 4$). Compact enough to display exact $8 \\times 8$ Gaussian elimination matrices cleanly.|
|`TOY\\\_KYBER\\\_M` ($m$)|**`12`**|Public LWE matrix $\\mathbf{A} \\in \\mathbb{Z}*{97}^{12 \\times 8}$ with $\\det(\\mathbf{A}*{\[:8, :8]}) \\not\\equiv 0 \\pmod{97}$ enforced at keygen. Ephemeral per-bit $\\mathbf{r}\_j \\in {-1, 0, 1}^{12}$ has Hamming weight $3$ ($\|\\mathbf{r}\_j\|\_2^2 = 3$).|
|**Zone 1: Zero Noise**|**`sigma = 0.0`**|$\\mathbf{e} = \\mathbf{0} \\implies \\Delta = 0$. Receiver decrypts `"ALERT:OH2\\\_TEMP\\\_HIGH"` (`0/152` bit errors), **AND** Attacker's Gaussian Elimination mod $97$ recovers $\\hat{\\mathbf{s}} = \\mathbf{s}$ (`0/152` attacker bit errors — **BREACHED**).|
|**Zone 2: Goldilocks**|**`sigma = 1.5`** *(range `1.0–2.5`)*|$\\Delta = \\mathbf{e}^T\\mathbf{r} - \\mathbf{s}^T\\mathbf{e}*1 + e\_2$ has $\\text{SD}(\\Delta) = \\sqrt{3 + 4 + 1},\\sigma \\approx 4.24$, placing the failure wall $23$ at \*\*$5.42\\sigma*\\Delta$\*\* (`0/152` receiver bit errors: `"ALERT:OH2\\\_TEMP\\\_HIGH"` intact). Meanwhile $\\mathbf{e}*{\[:8]} \\neq \\mathbf{0}$ scrambles $\\mathbf{A}*{\[:8]}^{-1}\\mathbf{e}*{\[:8]} \\bmod 97$ across $\\mathbb{Z}*{97}^8$ (\~50% attacker bit errors — **QUANTUM/CLASSICAL SAFE**).|
|**Zone 3: Noise Overflow**|**`sigma = 12.0` to `25.0`** *($\\ge q/4$)*|$\\text{SD}(\\Delta) \\in \[33.9, 70.7] \\gg 24.25$. Noise crosses $\\pm q/4$, flipping 40%–50% of the 152 bits into garbled text (**DECRYPTION FAILURE**).|

\---

## 5\. Strict Module Interfaces, Signatures \& Return Dict Contracts

### 5.1 `src/visuals/theme.py` — Member N (`feat/visuals-n`)

```python
import plotly.graph\\\_objects as go
from IPython.display import HTML

PALETTE: dict\\\[str, str] = {
    "bg\\\_canvas": "#05060f",      # Matches quantum-learn-a-thon.github.io
    "bg\\\_card": "#0b0e1e",
    "bg\\\_panel": "#111633",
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

def apply\\\_quantum\\\_dark\\\_theme(fig: go.Figure, title: str = "", height: int = 520) -> go.Figure:
    """Applies plotly\\\_dark + #05060f canvas, clean margins, and unified fonts. Must NOT return FigureWidget."""

def render\\\_plotly(fig: go.Figure) -> HTML:
    """Returns IPython.display.HTML(fig.to\\\_html(full\\\_html=False, include\\\_plotlyjs='cdn', config={...}))."""
```

\---

### 5.2 `src/math\\\_engine/shor\\\_qft.py` — Member V (`feat/math-v`)

**Endianness Contract:** Qiskit `QuantumCircuit(n)` uses little-endian bit ordering (`q\\\[0]` = LSB $2^0$, `q\\\[n-1]` = MSB $2^{n-1}$). Standard QFT maps $|x\\rangle \\mapsto \\frac{1}{\\sqrt{M}} \\sum\_{k=0}^{M-1} e^{+2\\pi i x k / M}|k\\rangle$: loop `target` from `n-1` down to `0` (`qc.h(target)`, then `qc.cp(np.pi / 2\\\*\\\*(target - control), control, target)` for `control` from `target-1` down to `0`), followed by `qc.swap(i, n - 1 - i)` for `i in range(n // 2)`. Pure-NumPy fallback uses `np.fft.ifft(psi, norm="ortho")` (agrees with Qiskit `Statevector` to `<1e-12`).

```python
import numpy as np

HAS\\\_QISKIT: bool  # True if qiskit imports cleanly

def simulate\\\_bloch\\\_qubit(
    phi: float,
    theta: float = np.pi / 2,
    apply\\\_readout\\\_h: bool = False,
) -> dict:
    """
    Act 0 1-qubit Qiskit circuit: H (if theta \\\~= pi/2 else RY(theta)) -> RZ(phi) \\\[-> optional readout H].
    Returns:
    {
        "theta": float,
        "phi": float,
        "statevector": np.ndarray,      # complex128, shape (2,)
        "bloch\\\_xyz": np.ndarray,        # float64, shape (3,) -> \\\[2\\\*Re(a\\\* b), 2\\\*Im(a\\\* b), |a|^2 - |b|^2]
        "probs": np.ndarray,            # float64, shape (2,) -> \\\[P(0), P(1)]
        "interf\\\_probs": np.ndarray,     # float64, shape (2,) -> \\\[P(0), P(1)] AFTER second Hadamard (H-RZ(phi)-H)
        "circuit\\\_text": str,            # str(qc.draw("text"))
        "used\\\_qiskit": bool,
    }
    """

def precompute\\\_bloch\\\_sweep(n\\\_steps: int = 37, theta: float = np.pi / 2) -> dict:
    """
    Precomputes phi in np.linspace(0, 2\\\*pi, n\\\_steps) for 60fps client-side Plotly 3D Bloch slider.
    Returns:
    {
        "phis": np.ndarray,                 # float64, shape (n\\\_steps,)
        "theta": float,
        "bloch\\\_xyz": np.ndarray,            # float64, shape (n\\\_steps, 3)
        "statevectors": np.ndarray,         # complex128, shape (n\\\_steps, 2)
        "probs": np.ndarray,                # float64, shape (n\\\_steps, 2)
        "interf\\\_probs": np.ndarray,         # float64, shape (n\\\_steps, 2)
        "sample\\\_circuit\\\_text": str,
        "used\\\_qiskit": bool,
    }
    """

def build\\\_qft\\\_circuit(n\\\_qubits: int, inverse: bool = False):
    """Returns explicit core qiskit.QuantumCircuit(n\\\_qubits) using ONLY h, cp, swap (or None if not HAS\\\_QISKIT)."""

def apply\\\_qft\\\_statevector(amplitudes: np.ndarray, inverse: bool = False) -> dict:
    """
    Evolves normalized complex128 amplitudes of shape (2\\\*\\\*n,) through Qiskit Statevector + build\\\_qft\\\_circuit(n).
    Returns:
    {
        "qft\\\_statevector": np.ndarray,      # complex128, shape (2\\\*\\\*n,)
        "probs": np.ndarray,                # float64, shape (2\\\*\\\*n,)
        "circuit\\\_text": str,                # Full text drawing
        "circuit\\\_preview\\\_text": str,        # Compact 4-qubit QFT diagram + n-qubit gate summary
        "gate\\\_counts": dict\\\[str, int],      # {"h": int, "cp": int, "swap": int}
        "used\\\_qiskit": bool,
    }
    """

def run\\\_shor\\\_qft\\\_spectrum(N: int = 15, a: int = 7, n\\\_count: int = 8, x0\\\_offset: int = 0) -> dict:
    """
    Requires 1 < a < N and gcd(a, N) == 1. M = 2\\\*\\\*n\\\_count.
    Returns:
    {
        "N": int, "a": int, "n\\\_count": int, "M": int, "true\\\_r": int,
        "x\\\_vals": np.ndarray,               # int64, shape (M,)
        "f\\\_x": np.ndarray,                  # int64, shape (M,) -> a^x mod N
        "target\\\_y": int,                    # f\\\_x\\\[x0\\\_offset]
        "collapsed\\\_xs": np.ndarray,         # int64, shape (L,)
        "psi\\\_in": np.ndarray,               # complex128, shape (M,)
        "qft\\\_statevector": np.ndarray,      # complex128, shape (M,)
        "qft\\\_probs": np.ndarray,            # float64, shape (M,)
        "peak\\\_ks": np.ndarray,              # int64, shape (K\\\_peaks,)
        "circuit\\\_preview\\\_text": str,
        "gate\\\_counts": dict\\\[str, int],
        "used\\\_qiskit": bool,
    }
    """

def compute\\\_phase\\\_wheel(collapsed\\\_xs: np.ndarray, M: int, k\\\_values: np.ndarray | None = None) -> dict:
    """
    Computes unit-circle phasors exp(+2j \\\* pi \\\* x\\\_j \\\* k / M) for k in k\\\_values (default np.arange(M)).
    Returns:
    {
        "k\\\_values": np.ndarray,             # int64, shape (K,)
        "phasors": np.ndarray,              # complex128, shape (K, L)
        "mean\\\_resultant": np.ndarray,       # complex128, shape (K,)
        "alignment\\\_score": np.ndarray,      # float64, shape (K,) in \\\[0.0, 1.0]
    }
    """

def factor\\\_via\\\_continued\\\_fractions(k\\\_measured: int, M: int, N: int, a: int) -> dict:
    """
    Recovers period r \\\& factors of N from k\\\_measured / M convergents, handling retries explicitly.
    Returns:
    {
        "k\\\_measured": int, "M": int, "N": int, "a": int,
        "convergents": list\\\[tuple\\\[int, int]],
        "candidate\\\_r": int | None,
        "factors": tuple\\\[int, int] | None,
        "status": str,  # "SUCCESS" | "RETRY\\\_K\\\_ZERO" | "RETRY\\\_ODD\\\_R" | "RETRY\\\_TRIVIAL\\\_ROOT" | "RETRY\\\_NO\\\_PERIOD"
        "explanation": str,
    }
    """

def simulate\\\_shor\\\_shots(shor\\\_result: dict, max\\\_shots: int = 8, seed: int = 42) -> list\\\[dict]:
    """Born-rule samples k \\\~ qft\\\_probs until SUCCESS or max\\\_shots, returning list of factor\\\_via\\\_continued\\\_fractions dicts."""
```

\---

### 5.3 `src/math\\\_engine/lattice\\\_svp.py` — Member V (`feat/math-v`)

**Matrix Convention:** Basis vectors are **ROWS** of `basis` (`shape (dim, dim)`). Lattice points are `Z @ basis` (`shape (K, dim)`). Left-multiplication `U @ good\\\_basis` with integer unimodular `det(U) == ±1` preserves the exact lattice and `|det(basis)|`. Default 2D CVP target MUST be `np.array(\\\[6.8, 5.1])` (verified: Good Basis `\\\[\\\[4,1],\\\[1,4]]` succeeds at `\\\[5, 5]` with dist `1.803`; Bad Basis `s=3` `\\\[\\\[43,22],\\\[13,7]]` fails at `\\\[22, 13]` with dist `17.13`).

```python
import numpy as np

def get\\\_preset\\\_good\\\_basis(dim: int = 2) -> np.ndarray:
    """dim=2 -> \\\[\\\[4,1],\\\[1,4]] (int64, det=15); dim=3 -> \\\[\\\[4,1,0],\\\[1,4,1],\\\[0,1,4]] (int64, det=56)."""

def make\\\_unimodular\\\_matrix(dim: int = 2, scramble\\\_level: int = 3) -> np.ndarray:
    """Returns int64 U of shape (dim, dim) with exact det(U) == +1 (s=0 -> Identity)."""

def compute\\\_hadamard\\\_ratio(basis: np.ndarray) -> float:
    """Returns float in (0.0, 1.0]: (|det(B)| / prod(||b\\\_i||\\\_2))\\\*\\\*(1/dim)."""

def scramble\\\_basis(good\\\_basis: np.ndarray, scramble\\\_level: int = 3) -> dict:
    """
    Returns:
    {
        "good\\\_basis": np.ndarray,           # int64, shape (dim, dim)
        "bad\\\_basis": np.ndarray,            # int64, shape (dim, dim) -> U @ good\\\_basis
        "unimodular\\\_U": np.ndarray,         # int64, shape (dim, dim)
        "det\\\_good": float, "det\\\_bad": float, "det\\\_U": int,
        "hadamard\\\_good": float, "hadamard\\\_bad": float,
        "scramble\\\_level": int,
    }
    """

def generate\\\_lattice\\\_points(basis: np.ndarray, coord\\\_range: int = 3) -> dict:
    """
    HARD CAP: if basis.shape\\\[0] == 3, clamps coord\\\_range = min(coord\\\_range, 3) (<= 7^3 = 343 points).
    Returns:
    {
        "coords\\\_int": np.ndarray,           # int64, shape (K, dim)
        "points": np.ndarray,               # float64, shape (K, dim)
        "norms": np.ndarray,                # float64, shape (K,)
    }
    """

def solve\\\_exact\\\_svp(good\\\_basis: np.ndarray, search\\\_range: int = 4) -> dict:
    """
    Returns:
    {
        "shortest\\\_vector": np.ndarray,      # float64, shape (dim,)
        "lambda\\\_1": float,
        "all\\\_shortest": np.ndarray,         # float64, shape (M\\\_min, dim)
    }
    """

def babai\\\_cvp(
    basis: np.ndarray,
    target: np.ndarray,
    reference\\\_good\\\_basis: np.ndarray | None = None,
) -> dict:
    """
    Returns:
    {
        "target": np.ndarray,               # float64, shape (dim,)
        "babai\\\_point": np.ndarray,          # float64, shape (dim,)
        "babai\\\_coeffs": np.ndarray,         # int64, shape (dim,)
        "exact\\\_coords": np.ndarray,         # float64, shape (dim,)
        "babai\\\_distance": float,
        "true\\\_closest\\\_point": np.ndarray,   # float64, shape (dim,)
        "true\\\_distance": float,
        "succeeded": bool,
    }
    """

def lll\\\_reduce\\\_with\\\_steps(basis: np.ndarray, delta: float = 0.75, max\\\_steps: int = 50) -> dict:
    """
    Runs LLL reduction on row-basis, recording snapshots for Plotly step slider.
    Returns:
    {
        "reduced\\\_basis": np.ndarray,        # int64, shape (dim, dim)
        "steps": list\\\[dict],                # \\\[{"step\\\_idx": int, "action": str, "basis": ndarray, "hadamard\\\_ratio": float, "max\\\_norm": float, "det": float}]
        "hadamard\\\_initial": float,
        "hadamard\\\_final": float,
    }
    """

def compute\\\_dimension\\\_escalation() -> dict:
    """
    Returns:
    {
        "dims": np.ndarray,                 # int64, shape (13,) -> \\\[2, 3, 16, ..., 512, 768, 1024]
        "classical\\\_log2\\\_ops": np.ndarray,   # float64, shape (13,) -> 0.292 \\\* dims
        "quantum\\\_log2\\\_ops": np.ndarray,     # float64, shape (13,) -> 0.265 \\\* dims
        "milestones": list\\\[dict],           # \\\[{"dim": int, "label": str, "classical\\\_bits": float, "quantum\\\_bits": float}]
    }
    """
```

\---

### 5.4 `src/math\\\_engine/lwe\\\_kyber.py` — Member V (`feat/math-v`)

```python
import numpy as np

DEFAULT\\\_ALERT\\\_MSG: str = "ALERT:OH2\\\_TEMP\\\_HIGH"
TOY\\\_KYBER\\\_Q: int = 97
TOY\\\_KYBER\\\_N: int = 8
TOY\\\_KYBER\\\_M: int = 12
TOY\\\_KYBER\\\_SIGMA\\\_IDEAL: float = 1.5

def ascii\\\_to\\\_bits(text: str) -> np.ndarray:
    """Returns int64 array of shape (8 \\\* len(text),) with big-endian bits in {0, 1}."""

def bits\\\_to\\\_ascii\\\_safe(bits: np.ndarray) -> str:
    """Maps 8-bit chunks to printable ASCII (32..126) or '' (preserves exact character length)."""

def keygen\\\_lwe(n: int = 8, m: int = 12, q: int = 97, sigma: float = 1.5, seed: int = 42) -> dict:
    """
    Ensures A\\\[:n, :n] is invertible mod q, s in {-1,0,1}^n (2 <= ||s||\\\_1 <= 4), and e\\\[:n] != 0 whenever sigma > 0.
    Returns:
    {
        "A": np.ndarray,                    # int64, shape (m, n)
        "s": np.ndarray,                    # int64, shape (n,) centered in {-1, 0, 1}
        "s\\\_mod\\\_q": np.ndarray,              # int64, shape (n,) in \\\[0, q-1]
        "e": np.ndarray,                    # int64, shape (m,) centered noise
        "t": np.ndarray,                    # int64, shape (m,) -> (A @ s + e) mod q
        "q": int, "n": int, "m": int, "sigma": float,
    }
    """

def gaussian\\\_elimination\\\_mod\\\_q(A: np.ndarray, t: np.ndarray, q: int = 97) -> dict:
    """
    Solves A\\\[:n] @ s\\\_hat = t\\\[:n] (mod q) over F\\\_q via pow(pivot, q-2, q).
    Returns:
    {
        "s\\\_hat\\\_mod\\\_q": np.ndarray,          # int64, shape (n,)
        "s\\\_hat\\\_centered": np.ndarray,       # int64, shape (n,)
        "rank": int,
        "pivot\\\_steps": list\\\[str],
    }
    """

def encrypt\\\_mini\\\_kyber(
    plaintext: str, A: np.ndarray, t: np.ndarray, q: int = 97, sigma: float = 1.5, seed: int = 101
) -> dict:
    """
    Bitwise LWE encryption: u\\\[j] = (A.T @ r + e1) mod q, v\\\[j] = (t @ r + e2 + mu\\\*(q//2)) mod q.
    Returns:
    {
        "u": np.ndarray,                    # int64, shape (L\\\_bits, n)
        "v": np.ndarray,                    # int64, shape (L\\\_bits,)
        "noise\\\_deltas": np.ndarray,         # int64, shape (L\\\_bits,) exact (e.T r - s.T e1 + e2) if tracked or None
        "bits\\\_orig": np.ndarray,            # int64, shape (L\\\_bits,)
        "plaintext\\\_orig": str,
        "q": int, "sigma": float,
    }
    """

def decrypt\\\_mini\\\_kyber(u: np.ndarray, v: np.ndarray, s\\\_key: np.ndarray, q: int = 97) -> dict:
    """
    Computes d\\\_centered in \\\[-(q//2), q//2]; decodes bit = 0 if abs(d\\\_centered) < q/4.0 else 1.
    Returns:
    {
        "bits\\\_dec": np.ndarray,             # int64, shape (L\\\_bits,)
        "text\\\_dec": str,
        "d\\\_centered": np.ndarray,           # int64, shape (L\\\_bits,)
    }
    """

def run\\\_goldilocks\\\_telemetry\\\_demo(
    plaintext: str = DEFAULT\\\_ALERT\\\_MSG,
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
        "plaintext": str, "sigma": float, "q": int, "quarter\\\_q": float,
        "keygen": dict, "attack": dict,
        "legit\\\_text": str, "attacker\\\_text": str,
        "legit\\\_ber": float, "attacker\\\_ber": float,
        "noise\\\_residuals": np.ndarray,      # int64, shape (L\\\_bits,) -> centered (d - mu\\\*(q//2)) mod q
        "zone\\\_label": str,                  # "CRACKED\\\_ZERO\\\_NOISE" | "GOLDILOCKS\\\_SECURE" | "DECRYPTION\\\_FAILURE"
    }
    """

def sweep\\\_mini\\\_kyber\\\_noise(
    sigmas: np.ndarray | None = None,
    plaintext: str = DEFAULT\\\_ALERT\\\_MSG,
    q: int = 97,
) -> dict:
    """
    Sweeps sigmas (default \\\[0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 8.0, 12.0, 18.0, 25.0]).
    Returns:
    {
        "sigmas": np.ndarray,               # float64, shape (S,)
        "demos": list\\\[dict],                # list of S run\\\_goldilocks\\\_telemetry\\\_demo dicts
        "legit\\\_bers": np.ndarray,           # float64, shape (S,)
        "attacker\\\_bers": np.ndarray,        # float64, shape (S,)
    }
    """

def run\\\_qft\\\_showdown(
    N\\\_rsa: int = 15,
    a\\\_rsa: int = 7,
    n\\\_qubits: int = 8,
    q\\\_lwe: int = 97,
    sigmas: np.ndarray | None = None,
    seed: int = 42,
) -> dict:
    """
    Act 4 Differentiator: Runs REAL n\\\_qubits Qiskit QFT Statevector on RSA (a^x mod N) vs LWE phase-kickback
    signal exp(-2j\\\*pi\\\*((a(x).s + e\\\_x) mod q)/q) across sigmas (default \\\[0, 2, 4, 7, 10, 14, 19, 25, 35]).
    Returns:
    {
        "n\\\_qubits": int, "M": int, "q\\\_lwe": int,
        "freqs": np.ndarray,                # int64, shape (M,)
        "rsa\\\_probs": np.ndarray,            # float64, shape (M,)
        "rsa\\\_snr": float,
        "rsa\\\_entropy\\\_norm": float,
        "sigmas": np.ndarray,               # float64, shape (S,)
        "lwe\\\_probs": np.ndarray,            # float64, shape (S, M)
        "lwe\\\_snrs": np.ndarray,             # float64, shape (S,)
        "lwe\\\_entropies\\\_norm": np.ndarray,   # float64, shape (S,)
        "used\\\_qiskit": bool,
    }
    """
```

\---

### 5.5 Visuals, Games \& Narrative Modules — Members N \& P

#### `src/visuals/shor\\\_views.py` — Member N (`feat/visuals-n`)

* `build\\\_bloch\\\_sphere\\\_figure(bloch\\\_sweep: dict) -> go.Figure`:
2-panel Plotly figure (`\\\[{"type": "scene"}, {"type": "xy"}]`): Left = rotatable **3D Bloch Sphere** wireframe + glowing state vector arrow + equator trajectory; Right = live wave-interference readout bars $P\_{\\text{interf}}(0)=\\cos^2(\\phi/2)$ vs. $P\_{\\text{interf}}(1)=\\sin^2(\\phi/2)$. Native Plotly slider over $\\phi \\in \[0, 2\\pi]$ using `frames` with `redraw=True`.
* `build\\\_shor\\\_phase\\\_wheel\\\_figure(shor\\\_result: dict, phase\\\_wheel: dict, k\\\_step: int = 4) -> go.Figure`:
2-panel figure: Left = modular sequence $a^x \\bmod N$ \& Qiskit QFT probability spectrum with moving cursor at $k$; Right = **Complex Unit-Circle Phase Wheel** showing individual phasors $e^{2\\pi i x\_j k / M}$ snapping into constructive alignment at $k \\approx m \\cdot M / r$ + resultant vector $|\\bar{z}(k)|$. Includes `updatemenus` preset buttons for peak $k$ vs. destructive $k$.
* `build\\\_act0\\\_act1\\\_live\\\_widget() -> "ipywidgets.Widget"`:
Live-kernel `ipywidgets` control (`IntSlider`/`FloatSlider` with `continuous\\\_update=False` + `Dropdown` for $(N, a) \\in {(15, 7), (15, 2), (15, 14\\text{ trivial}), (21, 2), (21, 4\\text{ odd-}r)}$ + `widgets.Output()`) displaying live Qiskit circuit text \& Continued Fractions retry table.

#### `src/visuals/lattice\\\_views.py` — Member N (`feat/visuals-n`)

* `build\\\_2d\\\_lattice\\\_scrambler\\\_figure(good\\\_basis: np.ndarray | None = None, target: np.ndarray | None = None, max\\\_scramble: int = 5) -> go.Figure`:
Plotly native slider over unimodular scramble level $s \\in {0, \\dots, 5}$ showing invariant-area fundamental parallelogram, basis vectors, **SVP circle of radius $\\lambda\_1$**, Hadamard ratio gauge readout, and **Babai CVP** rounding vector (succeeding at $s=0$ on `\\\[6.8, 5.1]`, failing dramatically at $s \\ge 2$).
* `build\\\_3d\\\_svp\\\_lattice\\\_figure(scramble\\\_level: int = 2) -> go.Figure`:
Rotatable **3D Lattice (`<= 343` points)** with `updatemenus` toggle between **Good Basis** and **Unimodular Bad Basis** + translucent **3D SVP Sphere ($\\lambda\_1$)** + 3D parallelepiped edges.
* `build\\\_lll\\\_steps\\\_figure(lll\\\_result: dict) -> go.Figure`:
Plotly native step slider scrubbing every Size-Reduction and Lovász-Swap snapshot of `lll\\\_reduce\\\_with\\\_steps`, plotting the basis vectors un-skewing alongside the rising Hadamard ratio curve.
* `build\\\_dimension\\\_escalation\\\_figure(esc\\\_data: dict) -> go.Figure`:
Log-scale hardness chart ($\\log\_2$ classical vs. quantum SVP operations across $d = 2 \\dots 1024$) highlighting why 2D/3D lattices are visual toys while **ML-KEM-768 ($d=768$)** resists both classical supercomputers and quantum computers ($2^{203}$ quantum ops).
* `build\\\_act2\\\_live\\\_widget() -> "ipywidgets.Widget"`:
`ipywidgets` (`continuous\\\_update=False` + `widgets.Output()`) custom CVP target $(w\_x, w\_y)$ tester.

#### `src/visuals/lwe\\\_showdown\\\_views.py` — Member N (`feat/visuals-n`)

* `build\\\_lwe\\\_noise\\\_zones\\\_figure(sweep\\\_data: dict) -> go.Figure`:
2-panel Plotly native $\\sigma$-slider figure: Left = 152-bit decryption residual scatter $\\Delta\_j$ bounded by the $\\pm q/4 = \\pm 24.25$ red failure walls; Right = Legitimate Receiver vs. Gaussian-Elimination Attacker Bit-Accuracy curves across all 3 Goldilocks zones.
* `build\\\_mini\\\_kyber\\\_encryptor\\\_html(sweep\\\_data: dict | None = None) -> str`:
Self-contained IIFE-scoped inline vanilla JS `HTML` widget (`id="kyber-act3-\\\*"`) seeded with `"ALERT:OH2\\\_TEMP\\\_HIGH"` (plus editable 19-char telemetry input, continuous $\\sigma$ slider, live $\\mathbf{A}\\mathbf{s}+\\mathbf{e} \\pmod{97}$ matrix inspector, Attacker $\\mathbb{F}\_{97}$ Gaussian Elimination view vs. Receiver Decryption view, and ₹75-Lakh factory downtime status badge).
* `build\\\_qft\\\_showdown\\\_figure(showdown\\\_data: dict) -> go.Figure`:
**Act 4 Grand Showdown:** Side-by-side real 8-qubit Qiskit QFT spectrum — Left: RSA ($7^x \\bmod 15$) unbreakable periodic spikes; Right: LWE ($\\mathbf{A}\\mathbf{s}+\\mathbf{e} \\bmod 97$) where the $\\sigma=0$ spike **melts into flat quantum white noise** as the learner drags the native Plotly $\\sigma$ slider, updating live **Peak-to-Noise (SNR)** and **Normalized Spectral Entropy** indicators.
* `build\\\_act3\\\_act4\\\_live\\\_widget() -> "ipywidgets.Widget"`:
`ipywidgets` (`continuous\\\_update=False` + `widgets.Output()`) live Python kernel Mini-Kyber message encryptor.

#### `src/visuals/games.py` — Member P (`feat/content-p`)

* `build\\\_crack\\\_the\\\_lattice\\\_html() -> str`:
Self-contained IIFE-scoped inline HTML5 `<canvas>` + vanilla JS game (`id="game-lattice-act5-\\\*"`): player adjusts integer coefficients $(z\_1, z\_2)$ on a unimodular-scrambled Bad Basis to land inside the $\\lambda\_1 = \\sqrt{17} \\approx 4.123$ SVP target ring, with live Euclidean norm meter, step counter, and "Run LLL Hint" toggle.
* `build\\\_knowledge\\\_check\\\_html() -> str`:
Self-contained IIFE-scoped inline vanilla JS 3-question interactive quiz (`id="quiz-act5-\\\*"`) testing: (Q1) Quantum Phase Interference \& Shor's QFT on RSA, (Q2) Good vs. Bad Lattice Basis \& ML-KEM-768 dimension scaling, (Q3) Goldilocks LWE Noise ($\\sigma=0$ vs. ideal $\\sigma$ vs. $\\ge q/4$) protecting `"ALERT:OH2\\\_TEMP\\\_HIGH"`.

#### `src/content/narrative.py` — Member P (`feat/content-p`)

* `get\\\_hero\\\_header\\\_html() -> str`: Title banner, Intrino *"Two Frontiers, One New Dimension"* framing card (3D Spatial Digital Twin + AI thermal alert `"ALERT:OH2\\\_TEMP\\\_HIGH"` + ₹75 Lakhs / 13-min downtime stakes), and executive answers to CEO Sridhar Shankar's 2 Core Questions.
* `get\\\_act\\\_intro\\\_html(act\\\_num: int) -> str`: Styled dark-card narrative for `act\\\_num in {0, 1, 2, 3, 4, 5}` (beginner analogy first + what to scrub/click in the visual below).
* `get\\\_act\\\_math\\\_dropdown\\\_html(act\\\_num: int) -> str`: Collapsible `<details><summary>Deep-Dive Mathematical Proof (Click to Expand)</summary>...</details>` block for `act\\\_num in {0, 1, 2, 3, 4}` so advanced judges see rigorous equations without overwhelming beginners.
* `get\\\_closing\\\_summary\\\_html() -> str`: Classical vs. Quantum vs. Lattice PQC comparison matrix + NIST FIPS 203 (ML-KEM) migration takeaway for Industry 4.0 Cloud Digital Twins.

\---

### 5.6 `PQC\\\_Visual\\\_Tutorial.ipynb` Blueprint — Member V (`feat/math-v`)

Keep every code cell to **2–4 lines** with crisp Markdown Act headers:

1. **Cell 1 (Code):** Kaggle/Colab `<20s` bootstrap (`qiskit` check + `git clone` fallback).
2. **Cell 2 (Code):** Imports + `HTML(get\\\_hero\\\_header\\\_html())`.
3. **Act 0 (Cells 3–5):** `HTML(get\\\_act\\\_intro\\\_html(0))` → `render\\\_plotly(build\\\_bloch\\\_sphere\\\_figure(precompute\\\_bloch\\\_sweep()))` + Qiskit `H + RZ(φ)` circuit printout → `HTML(get\\\_act\\\_math\\\_dropdown\\\_html(0))`.
4. **Act 1 (Cells 6–9):** `HTML(get\\\_act\\\_intro\\\_html(1))` → `render\\\_plotly(build\\\_shor\\\_phase\\\_wheel\\\_figure(...))` → `build\\\_act0\\\_act1\\\_live\\\_widget()` (live Qiskit circuit + Continued Fractions retry table) → `HTML(get\\\_act\\\_math\\\_dropdown\\\_html(1))`.
5. **Act 2 (Cells 10–14):** `HTML(get\\\_act\\\_intro\\\_html(2))` → `render\\\_plotly(build\\\_2d\\\_lattice\\\_scrambler\\\_figure())` → `render\\\_plotly(build\\\_3d\\\_svp\\\_lattice\\\_figure())` → `render\\\_plotly(build\\\_lll\\\_steps\\\_figure(...))` \& `render\\\_plotly(build\\\_dimension\\\_escalation\\\_figure(...))` → `build\\\_act2\\\_live\\\_widget()` + `HTML(get\\\_act\\\_math\\\_dropdown\\\_html(2))`.
6. **Act 3 (Cells 15–18):** `HTML(get\\\_act\\\_intro\\\_html(3))` → `render\\\_plotly(build\\\_lwe\\\_noise\\\_zones\\\_figure(sweep\\\_mini\\\_kyber\\\_noise()))` → `HTML(build\\\_mini\\\_kyber\\\_encryptor\\\_html())` → `HTML(get\\\_act\\\_math\\\_dropdown\\\_html(3))`.
7. **Act 4 (Cells 19–21):** `HTML(get\\\_act\\\_intro\\\_html(4))` → `render\\\_plotly(build\\\_qft\\\_showdown\\\_figure(run\\\_qft\\\_showdown()))` + `build\\\_act3\\\_act4\\\_live\\\_widget()` → `HTML(get\\\_act\\\_math\\\_dropdown\\\_html(4))`.
8. **Act 5 (Cells 22–24):** `HTML(get\\\_act\\\_intro\\\_html(5))` → `HTML(build\\\_crack\\\_the\\\_lattice\\\_html())` → `HTML(build\\\_knowledge\\\_check\\\_html())` + `HTML(get\\\_closing\\\_summary\\\_html())`.

\---

## 6\. Automated QA Suite (`tests/test\\\_math\\\_and\\\_perf.py`) — Member P (`feat/content-p`)

`pytest -q` MUST pass 100% of these checks in `<5 seconds`:

1. **Qiskit Bloch \& QFT Accuracy:** `simulate\\\_bloch\\\_qubit(phi)` satisfies `||bloch\\\_xyz||\\\_2 == 1.0`, `interf\\\_probs` matches `\\\[cos²(phi/2), sin²(phi/2)]` within `1e-9`, `used\\\_qiskit is True`, and `apply\\\_qft\\\_statevector` matches `np.fft.ifft(..., norm="ortho")` within `1e-11`.
2. **Shor Factoring \& Retries:** `(N=15, a=7)` recovers `(3, 5)`; `(N=21, a=2)` recovers `(3, 7)` via Continued Fractions convergent `1/6`; `k=0`, `(N=15, a=14)`, and `(N=21, a=4)` emit `"RETRY\\\_K\\\_ZERO"`, `"RETRY\\\_TRIVIAL\\\_ROOT"`, and `"RETRY\\\_ODD\\\_R"`.
3. **Lattice Invariants \& 343-Point Cap:** `abs(det\\\_good) == abs(det\\\_bad)` for $s \\in {0..6}$; `babai\\\_cvp` on `\\\[6.8, 5.1]` succeeds at $s=0$ and fails (`succeeded is False`) at $s=3$; `lll\\\_reduce\\\_with\\\_steps` restores Hadamard ratio $> 0.75$; 3D `generate\\\_lattice\\\_points(..., coord\\\_range=9)` clamps to `<= 343` points.
4. **Goldilocks Mini-Kyber (`"ALERT:OH2\\\_TEMP\\\_HIGH"`):**

   * `sigma = 0.0` $\\implies$ `legit\\\_text == "ALERT:OH2\\\_TEMP\\\_HIGH"` AND `attacker\\\_text == "ALERT:OH2\\\_TEMP\\\_HIGH"` (`zone\\\_label == "CRACKED\\\_ZERO\\\_NOISE"`).
   * `sigma = 1.5` $\\implies$ `legit\\\_text == "ALERT:OH2\\\_TEMP\\\_HIGH"` (`legit\\\_ber == 0.0`) AND `attacker\\\_text != "ALERT:OH2\\\_TEMP\\\_HIGH"` (`attacker\\\_ber > 0.25`, `zone\\\_label == "GOLDILOCKS\\\_SECURE"`).
   * `sigma = 25.0` $\\implies$ `legit\\\_ber > 0.20` (`zone\\\_label == "DECRYPTION\\\_FAILURE"`).
5. **Act 4 Showdown \& Viewer Safety:** `lwe\\\_snrs\\\[0] > 5.0 \\\* lwe\\\_snrs\\\[-1]` and `lwe\\\_entropies\\\_norm\\\[-1] > lwe\\\_entropies\\\_norm\\\[0]`; no `build\\\_\\\*\\\_figure` returns `go.FigureWidget`; full pipeline executes in `<3.0s`.

\---

## 7\. Parallel Task Board, Model Routing \& 5-Hour Checkpoint Schedule

### Git Workflow Rule

Commit continuously (every 20–30 min) on your assigned branch (`feat/visuals-n`, `feat/math-v`, `feat/content-p`) with descriptive messages—judges audit commit history! At each checkpoint, open/merge clean fast-forward PRs into `main` (zero overlapping files = zero conflicts), then `git pull origin main` into your feature branch.

### Parallel Task Board by Member + Branch + Model

|Time (IST)|Member N (`feat/visuals-n` · 40%)|Member V (`feat/math-v` · 35%)|Member P (`feat/content-p` · 25%)|
|-|-|-|-|
|**11:00 – 11:20** *Smoke Test*|**\[Local Qwen 4 35B Basalt / Gemini 4 Neon]** Build `src/visuals/theme.py` (`#05060f`, `render\\\_plotly`) + rapid 3D Bloch prototype.|**\[Gemini AI Pro Carbon]** Commit `HANDOFF.md` + empty `\\\_\\\_init\\\_\\\_.py` scaffold to `main`; start `shor\\\_qft.py`.|**\[Codex Plus]** Run **Kaggle Public-Viewer Smoke Test**: verify Internet ON, `!pip install -q qiskit`, `git clone`, Plotly 3D `redraw=True` slider, and inline `<script>` HTML in Kaggle's **logged-out/read-only view**.|
|**11:20 – 12:35** *Acts 0–2 MVP*|**\[Gemini 4 Carbon + Local Qwen 4 35B]** Implement `shor\\\_views.py` (Act 0 3D Bloch + Act 1 Phase Wheel) \& `lattice\\\_views.py` (2D Scrambler, 3D SVP Sphere `<=343` pts, LLL slider, Escalation chart).|**\[Gemini AI Pro Carbon / Neon]** Finish `shor\\\_qft.py` \& `lattice\\\_svp.py`; verify exact dict keys against §5.2–5.3; scaffold Acts 0–2 in `PQC\\\_Visual\\\_Tutorial.ipynb`.|**\[Codex Plus]** Write Act 0–2 cards \& `<details>` LaTeX in `narrative.py`; write Acts 0–2 unit tests in `tests/test\\\_math\\\_and\\\_perf.py`; commit `requirements.txt`.|
|**12:35 PM**|**CHECKPOINT 1 MERGE:** Merge `feat/math-v`, `feat/visuals-n`, `feat/content-p` → `main`. Run `pytest -q`.|||
|**12:35 – 1:50** *Acts 3–5 + Games*|**\[Gemini 4 Carbon + Local Qwen 4 35B]** Implement `lwe\\\_showdown\\\_views.py` (Act 3 Noise Zones slider, inline JS Mini-Kyber widget, Act 4 RSA-vs-LWE QFT Showdown).|**\[Gemini AI Pro Carbon]** Implement `lwe\\\_kyber.py` ($\\mathbb{F}\_{97}$ Gaussian elim, `"ALERT:OH2\\\_TEMP\\\_HIGH"` Goldilocks demo, 8-qubit Qiskit QFT showdown); assemble full Acts 0–5 `PQC\\\_Visual\\\_Tutorial.ipynb`.|**\[Codex Plus / OpenCode]** Implement `src/visuals/games.py` ("Crack the Lattice" canvas game + 3-Q Quiz), finish Acts 3–5 `narrative.py`, complete `test\\\_math\\\_and\\\_perf.py`.|
|**1:50 PM**|**CHECKPOINT 2 MERGE:** Merge all 3 branches → `main`. Full `pytest` + end-to-end local notebook `Run All` (`<20s`).|||
|**1:50 – 2:25** *1M Audit \& Thumbnail*|**\[AI Studio Pro / AGY Argon 1M-Context]** Run full-repo cross-file audit (endianness, Plotly 3D `redraw=True`, dark contrast, mobile/viewer width); render **`560 × 280` PNG** Card Thumbnail + 3D screen clips.|**\[Gemini AI Pro / ChatGPT Go]** Fix any audit findings in `src/math\\\_engine/\\\*` \& `PQC\\\_Visual\\\_Tutorial.ipynb`; verify clean cell outputs \& 2–4 line cell discipline.|**\[Codex Plus]** Draft `README.md` \& `KAGGLE\\\_WRITEUP.md` ($\\le 500$ words, answering CEO Sridhar Shankar's 2 questions); run Google Colab `Run All` QA.|
|**2:25 PM**|**CHECKPOINT 3 (FEATURE FREEZE):** Merge audit polish → `main`. Zero new features after 2:25 PM.|||
|**2:25 – 2:55** *Hard Freeze Prep*|**\[Local Qwen 4 35B / UI]** Export high-res gallery screenshots + hand `560 × 280` PNG \& 3D clips to Member P.|**\[Gemini AI Pro]** Final `nbformat` + clean execution check on `PQC\\\_Visual\\\_Tutorial.ipynb`; update `HANDOFF.md` status to `FROZEN`.|**\[Browser + Recorder]** Import `PQC\\\_Visual\\\_Tutorial.ipynb` on Kaggle, run `"Save \\\& Run All (Commit)"`, verify public saved viewer interactivity.|
|**2:55 – 3:50** *Media \& Writeup*|Review YouTube link, thumbnail crop (`560 × 280`), and public GitHub commit graph across all 3 member branches.|Standby hotfix guard only; verify public repo visibility \& Colab/Kaggle links in `README.md`.|Record \& upload **$\\le 3$-min Public YouTube Video** (Act 0 Bloch + Digital Twin hook → Shor QFT → Lattice SVP/LLL → Goldilocks `"ALERT:OH2\\\_TEMP\\\_HIGH"` + Act 4 Showdown); populate all **7 Kaggle Writeup items**.|
|**3:50 – 4:05** *Final Submit*|Final verification check on live GitHub + Kaggle links in incognito window.|**Before 4:00 PM IST:** Final clean `git push origin main` on registered GitHub repo.|**4:00 – 4:05 PM IST:** Click **"Submit"** (NOT Draft!) on `kaggle.com/competitions/quantum-learn-a-thon`.|

\---

## 8\. Mandatory 7-Item Kaggle Writeup Submission Checklist (4:00 PM – 5:00 PM IST)

Member P verifies every single box before clicking **Submit**:

* \[ ] **1. Title (`10–80 chars`):** `<Team Name> - Shielding 3D Digital Twins with Lattice PQC` *(verify exact char count `<= 80`)*
* \[ ] **2. Subtitle (`max 140 chars`):** `<RegNo1> <Full Name 1>, <RegNo2> <Full Name 2>, <RegNo3> <Full Name 3>` *(verify `<= 140` chars)*
* \[ ] **3. Card \& Thumbnail Image:** Exact **`560 × 280` px PNG** (`file` / `identify` verified; dark `#05060f` theme contrasting QFT spike vs. 3D Lattice SVP sphere)
* \[ ] **4. Track Selected:** `Track 04 · Post-Quantum Cryptography`
* \[ ] **5. Media Gallery:** High-res visual screenshots (Act 0 Bloch, Act 1 Phase Wheel, Act 2 3D Lattice, Act 4 QFT Showdown) + **Public YouTube Video ($\\le 3:00$ min, verified playable in incognito)**
* \[ ] **6. Project Description ($\\le 500$ words):** Explicitly weaves *Digital Twin, Quantum Computing, Spatial Technologies, AI*, answers *Why Quantum?* + *Beginner Bloch Primer*, and highlights the 6-Act interactive Qiskit + Plotly architecture
* \[ ] **7. Required Links \& Final State:** Public Kaggle Notebook URL (tested in incognito saved viewer) + Exact Registered Public GitHub Repo URL + Clicked **"Submit"** (confirmed **Submitted**, NOT Draft!)



