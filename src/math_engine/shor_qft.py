"""Act 0 & Act 1 quantum math engine: 1-qubit Bloch primer, Qiskit QFT, Phase Wheel, and Shor factoring."""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np

try:
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector

    HAS_QISKIT: bool = True
except Exception:  # pragma: no cover - triggered only in offline environments without qiskit
    QuantumCircuit = None  # type: ignore[assignment]
    Statevector = None  # type: ignore[assignment]
    HAS_QISKIT = False


def _numpy_bloch_state(phi: float, theta: float, apply_readout_h: bool) -> tuple[np.ndarray, str]:
    """Pure-NumPy 1-qubit fallback for H/RY(theta) -> RZ(phi) [-> H]."""
    h_gate = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=np.complex128) / np.sqrt(2.0)
    rz_gate = np.array(
        [[np.exp(-0.5j * phi), 0.0], [0.0, np.exp(0.5j * phi)]],
        dtype=np.complex128,
    )
    psi = np.array([1.0, 0.0], dtype=np.complex128)
    if np.isclose(theta, np.pi / 2.0, atol=1e-9):
        prep_label = "H"
        psi = h_gate @ psi
    else:
        c = np.cos(0.5 * theta)
        s = np.sin(0.5 * theta)
        ry_gate = np.array([[c, -s], [s, c]], dtype=np.complex128)
        prep_label = f"Ry({theta:.2f})"
        psi = ry_gate @ psi

    psi = rz_gate @ psi
    circuit_text = f"q: ──┤ {prep_label} ├──┤ Rz({phi:.2f}) ├──"
    if apply_readout_h:
        psi = h_gate @ psi
        circuit_text += "┤ H ├──"
    return psi, circuit_text


def _state_to_bloch_xyz(statevector: np.ndarray) -> np.ndarray:
    """Computes Bloch coordinates [2*Re(a* b), 2*Im(a* b), |a|^2 - |b|^2]."""
    a, b = statevector[0], statevector[1]
    coh = np.conj(a) * b
    return np.array(
        [
            float(2.0 * np.real(coh)),
            float(2.0 * np.imag(coh)),
            float(np.abs(a) ** 2 - np.abs(b) ** 2),
        ],
        dtype=np.float64,
    )


def simulate_bloch_qubit(
    phi: float,
    theta: float = np.pi / 2,
    apply_readout_h: bool = False,
) -> dict:
    """
    Act 0 1-qubit Qiskit circuit: H (if theta ~= pi/2 else RY(theta)) -> RZ(phi) [-> optional readout H].
    """
    theta_f = float(theta)
    phi_f = float(phi)
    use_hadamard_prep = bool(np.isclose(theta_f, np.pi / 2.0, atol=1e-9))

    if HAS_QISKIT:
        qc = QuantumCircuit(1)
        if use_hadamard_prep:
            qc.h(0)
        else:
            qc.ry(theta_f, 0)
        qc.rz(phi_f, 0)
        if apply_readout_h:
            qc.h(0)

        sv = np.asarray(Statevector.from_instruction(qc).data, dtype=np.complex128)
        circuit_text = str(qc.draw("text"))

        if apply_readout_h:
            interf_sv = sv
        else:
            qc_interf = qc.copy()
            qc_interf.h(0)
            interf_sv = np.asarray(Statevector.from_instruction(qc_interf).data, dtype=np.complex128)
    else:
        sv, circuit_text = _numpy_bloch_state(phi_f, theta_f, apply_readout_h)
        if apply_readout_h:
            interf_sv = sv
        else:
            h_gate = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=np.complex128) / np.sqrt(2.0)
            interf_sv = h_gate @ sv

    probs = (np.abs(sv) ** 2).astype(np.float64)
    interf_probs = (np.abs(interf_sv) ** 2).astype(np.float64)
    bloch_xyz = _state_to_bloch_xyz(sv)

    return {
        "theta": theta_f,
        "phi": phi_f,
        "statevector": sv,
        "bloch_xyz": bloch_xyz,
        "probs": probs,
        "interf_probs": interf_probs,
        "circuit_text": circuit_text,
        "used_qiskit": HAS_QISKIT,
    }


def precompute_bloch_sweep(n_steps: int = 37, theta: float = np.pi / 2) -> dict:
    """
    Precomputes phi in np.linspace(0, 2*pi, n_steps) for 60fps client-side Plotly 3D Bloch slider.
    """
    if n_steps < 1:
        raise ValueError("n_steps must be >= 1.")
    theta_f = float(theta)
    phis = np.linspace(0.0, 2.0 * np.pi, n_steps, dtype=np.float64)

    bloch_xyz = np.zeros((n_steps, 3), dtype=np.float64)
    statevectors = np.zeros((n_steps, 2), dtype=np.complex128)
    probs = np.zeros((n_steps, 2), dtype=np.float64)
    interf_probs = np.zeros((n_steps, 2), dtype=np.float64)
    sample_circuit_text = ""

    for idx, phi in enumerate(phis):
        res = simulate_bloch_qubit(float(phi), theta=theta_f, apply_readout_h=False)
        bloch_xyz[idx] = res["bloch_xyz"]
        statevectors[idx] = res["statevector"]
        probs[idx] = res["probs"]
        interf_probs[idx] = res["interf_probs"]
        if idx == min(n_steps // 4, n_steps - 1):
            sample_circuit_text = res["circuit_text"]

    return {
        "phis": phis,
        "theta": theta_f,
        "bloch_xyz": bloch_xyz,
        "statevectors": statevectors,
        "probs": probs,
        "interf_probs": interf_probs,
        "sample_circuit_text": sample_circuit_text,
        "used_qiskit": HAS_QISKIT,
    }


def build_qft_circuit(n_qubits: int, inverse: bool = False):
    """Returns explicit core qiskit.QuantumCircuit(n_qubits) using ONLY h, cp, swap (or None if not HAS_QISKIT)."""
    if n_qubits < 1:
        raise ValueError("n_qubits must be >= 1.")
    if not HAS_QISKIT:
        return None

    qc = QuantumCircuit(n_qubits)
    if not inverse:
        for target in range(n_qubits - 1, -1, -1):
            qc.h(target)
            for control in range(target - 1, -1, -1):
                qc.cp(float(np.pi / (2 ** (target - control))), control, target)
        for i in range(n_qubits // 2):
            qc.swap(i, n_qubits - 1 - i)
    else:
        for i in range(n_qubits // 2 - 1, -1, -1):
            qc.swap(i, n_qubits - 1 - i)
        for target in range(n_qubits):
            for control in range(target):
                qc.cp(float(-np.pi / (2 ** (target - control))), control, target)
            qc.h(target)
    return qc


def apply_qft_statevector(amplitudes: np.ndarray, inverse: bool = False) -> dict:
    """
    Evolves normalized complex128 amplitudes of shape (2**n,) through Qiskit Statevector + build_qft_circuit(n).
    """
    psi = np.asarray(amplitudes, dtype=np.complex128).ravel()
    dim = psi.shape[0]
    if dim < 2 or (dim & (dim - 1)) != 0:
        raise ValueError(f"amplitudes length must be a power of 2 (>= 2), got {dim}.")

    norm = float(np.linalg.norm(psi))
    if norm <= 0.0:
        raise ValueError("amplitudes must have positive norm.")
    psi = psi / norm

    n_qubits = dim.bit_length() - 1
    gate_counts = {
        "h": int(n_qubits),
        "cp": int(n_qubits * (n_qubits - 1) // 2),
        "swap": int(n_qubits // 2),
    }

    if HAS_QISKIT:
        qc = build_qft_circuit(n_qubits, inverse=inverse)
        sv = Statevector(psi).evolve(qc)
        qft_statevector = np.asarray(sv.data, dtype=np.complex128)
        circuit_text = str(qc.draw("text"))
        if n_qubits <= 4:
            circuit_preview_text = circuit_text
        else:
            preview_qc = build_qft_circuit(4, inverse=inverse)
            circuit_preview_text = (
                f"{preview_qc.draw('text')}\n"
                f"... ({n_qubits}-qubit QFT: {gate_counts['h']} H, "
                f"{gate_counts['cp']} CP, {gate_counts['swap']} SWAP gates)"
            )
    else:
        qft_statevector = np.asarray(
            np.fft.fft(psi, norm="ortho") if inverse else np.fft.ifft(psi, norm="ortho"),
            dtype=np.complex128,
        )
        mode_str = "IQFT" if inverse else "QFT"
        circuit_text = (
            f"[NumPy Fallback {n_qubits}-qubit {mode_str}: "
            f"{gate_counts['h']} H, {gate_counts['cp']} CP, {gate_counts['swap']} SWAP]"
        )
        circuit_preview_text = circuit_text

    probs = (np.abs(qft_statevector) ** 2).astype(np.float64)
    return {
        "qft_statevector": qft_statevector,
        "probs": probs,
        "circuit_text": circuit_text,
        "circuit_preview_text": circuit_preview_text,
        "gate_counts": gate_counts,
        "used_qiskit": HAS_QISKIT,
    }


def _find_multiplicative_order(a: int, N: int) -> int:
    """Computes exact multiplicative order r > 0 of a mod N."""
    val = a % N
    r = 1
    while val != 1:
        val = (val * a) % N
        r += 1
        if r > N:
            raise ValueError(f"Failed to find order for a={a}, N={N}.")
    return r


def run_shor_qft_spectrum(
    N: int = 15,
    a: int = 7,
    n_count: int = 8,
    x0_offset: int = 0,
) -> dict:
    """
    Runs exact modular exponentiation f(x) = a^x mod N and Qiskit QFT Statevector simulation.
    Requires 1 < a < N and gcd(a, N) == 1. M = 2**n_count.
    """
    N_i = int(N)
    a_i = int(a)
    n_i = int(n_count)
    if N_i < 3:
        raise ValueError("N must be >= 3.")
    if not (1 < a_i < N_i):
        raise ValueError(f"Require 1 < a < N, got a={a_i}, N={N_i}.")
    if math.gcd(a_i, N_i) != 1:
        raise ValueError(f"Require gcd(a, N) == 1, got gcd({a_i}, {N_i})={math.gcd(a_i, N_i)}.")
    if n_i < 1:
        raise ValueError("n_count must be >= 1.")

    M = 2 ** n_i
    x_vals = np.arange(M, dtype=np.int64)
    f_x = np.array([pow(a_i, int(x), N_i) for x in x_vals], dtype=np.int64)
    true_r = _find_multiplicative_order(a_i, N_i)

    target_y = int(f_x[int(x0_offset) % M])
    collapsed_xs = x_vals[f_x == target_y].astype(np.int64)

    psi_in = np.zeros(M, dtype=np.complex128)
    psi_in[collapsed_xs] = 1.0 / np.sqrt(len(collapsed_xs))

    qft_res = apply_qft_statevector(psi_in, inverse=False)
    qft_probs = qft_res["probs"]

    prev_probs = np.roll(qft_probs, 1)
    next_probs = np.roll(qft_probs, -1)
    threshold = max(2.0 / M, 0.25 * float(np.max(qft_probs)))
    is_peak = (qft_probs >= prev_probs) & (qft_probs >= next_probs) & (qft_probs >= threshold)
    peak_ks = np.flatnonzero(is_peak).astype(np.int64)

    return {
        "N": N_i,
        "a": a_i,
        "n_count": n_i,
        "M": M,
        "true_r": int(true_r),
        "x_vals": x_vals,
        "f_x": f_x,
        "target_y": target_y,
        "collapsed_xs": collapsed_xs,
        "psi_in": psi_in,
        "qft_statevector": qft_res["qft_statevector"],
        "qft_probs": qft_probs,
        "peak_ks": peak_ks,
        "circuit_preview_text": qft_res["circuit_preview_text"],
        "gate_counts": qft_res["gate_counts"],
        "used_qiskit": qft_res["used_qiskit"],
    }


def compute_phase_wheel(
    collapsed_xs: np.ndarray,
    M: int,
    k_values: np.ndarray | None = None,
) -> dict:
    """
    Computes unit-circle phasors exp(+2j * pi * x_j * k / M) for k in k_values (default np.arange(M)).
    """
    xs = np.asarray(collapsed_xs, dtype=np.int64).ravel()
    if xs.size == 0:
        raise ValueError("collapsed_xs must be non-empty.")
    M_i = int(M)
    k_arr = (
        np.arange(M_i, dtype=np.int64)
        if k_values is None
        else np.asarray(k_values, dtype=np.int64).ravel()
    )

    angles = (2.0 * np.pi / float(M_i)) * np.outer(k_arr.astype(np.float64), xs.astype(np.float64))
    phasors = np.exp(1j * angles).astype(np.complex128)
    mean_resultant = np.mean(phasors, axis=1).astype(np.complex128)
    alignment_score = np.clip(np.abs(mean_resultant), 0.0, 1.0).astype(np.float64)

    return {
        "k_values": k_arr,
        "phasors": phasors,
        "mean_resultant": mean_resultant,
        "alignment_score": alignment_score,
    }


def _continued_fraction_convergents(num: int, den: int) -> list[tuple[int, int]]:
    """Computes all continued-fraction convergents (p, q) of num / den."""
    if num == 0:
        return [(0, 1)]
    a_terms: list[int] = []
    n, d = num, den
    while d != 0:
        q = n // d
        a_terms.append(q)
        n, d = d, n % d

    convergents: list[tuple[int, int]] = []
    p_prev2, p_prev1 = 0, 1
    q_prev2, q_prev1 = 1, 0
    for term in a_terms:
        p = term * p_prev1 + p_prev2
        q = term * q_prev1 + q_prev2
        convergents.append((int(p), int(q)))
        p_prev2, p_prev1 = p_prev1, p
        q_prev2, q_prev1 = q_prev1, q
    return convergents


def factor_via_continued_fractions(k_measured: int, M: int, N: int, a: int) -> dict:
    """
    Recovers period r & factors of N from k_measured / M convergents, handling retries explicitly.
    """
    k_i = int(k_measured)
    M_i = int(M)
    N_i = int(N)
    a_i = int(a)

    if k_i == 0:
        return {
            "k_measured": k_i,
            "M": M_i,
            "N": N_i,
            "a": a_i,
            "convergents": [(0, 1)],
            "candidate_r": None,
            "factors": None,
            "status": "RETRY_K_ZERO",
            "explanation": "Measured k=0 (DC frequency bin gives no phase period); re-sample.",
        }

    frac = Fraction(k_i, M_i)
    convergents = _continued_fraction_convergents(frac.numerator, frac.denominator)

    candidate_r: int | None = None
    for _, q_conv in convergents:
        if 1 < q_conv < N_i and pow(a_i, q_conv, N_i) == 1:
            candidate_r = q_conv
            break

    if candidate_r is None:
        for _, q_conv in convergents:
            if q_conv <= 1:
                continue
            for mult in (2, 3, 4):
                r_try = mult * q_conv
                if 1 < r_try < N_i and pow(a_i, r_try, N_i) == 1:
                    candidate_r = r_try
                    break
            if candidate_r is not None:
                break

    if candidate_r is None:
        return {
            "k_measured": k_i,
            "M": M_i,
            "N": N_i,
            "a": a_i,
            "convergents": convergents,
            "candidate_r": None,
            "factors": None,
            "status": "RETRY_NO_PERIOD",
            "explanation": (
                f"No convergent denominator of {k_i}/{M_i} satisfied a^r === 1 (mod {N_i}); re-sample."
            ),
        }

    if candidate_r % 2 == 1:
        return {
            "k_measured": k_i,
            "M": M_i,
            "N": N_i,
            "a": a_i,
            "convergents": convergents,
            "candidate_r": candidate_r,
            "factors": None,
            "status": "RETRY_ODD_R",
            "explanation": (
                f"Recovered odd period r={candidate_r}, so a^(r/2) is not an integer; retry with another base a."
            ),
        }

    half_power = pow(a_i, candidate_r // 2, N_i)
    if half_power == 1 or half_power == N_i - 1:
        return {
            "k_measured": k_i,
            "M": M_i,
            "N": N_i,
            "a": a_i,
            "convergents": convergents,
            "candidate_r": candidate_r,
            "factors": None,
            "status": "RETRY_TRIVIAL_ROOT",
            "explanation": (
                f"Even period r={candidate_r} produced trivial root a^(r/2) === {half_power} (mod {N_i}); retry."
            ),
        }

    f1 = math.gcd(half_power - 1, N_i)
    f2 = math.gcd(half_power + 1, N_i)
    non_trivial = [f for f in (f1, f2) if 1 < f < N_i]
    if not non_trivial:
        return {
            "k_measured": k_i,
            "M": M_i,
            "N": N_i,
            "a": a_i,
            "convergents": convergents,
            "candidate_r": candidate_r,
            "factors": None,
            "status": "RETRY_TRIVIAL_ROOT",
            "explanation": f"GCDs for r={candidate_r} yielded only trivial divisors of {N_i}; retry.",
        }

    p_factor = min(non_trivial[0], N_i // non_trivial[0])
    q_factor = N_i // p_factor
    return {
        "k_measured": k_i,
        "M": M_i,
        "N": N_i,
        "a": a_i,
        "convergents": convergents,
        "candidate_r": candidate_r,
        "factors": (int(p_factor), int(q_factor)),
        "status": "SUCCESS",
        "explanation": (
            f"Convergent of {k_i}/{M_i} gave r={candidate_r}; "
            f"gcd({a_i}^({candidate_r}//2) +/- 1, {N_i}) = ({p_factor}, {q_factor})."
        ),
    }


def simulate_shor_shots(
    shor_result: dict,
    max_shots: int = 8,
    seed: int = 42,
) -> list[dict]:
    """Born-rule samples k ~ qft_probs until SUCCESS or max_shots, returning list of CF dicts."""
    probs = np.asarray(shor_result["qft_probs"], dtype=np.float64)
    probs = probs / np.sum(probs)
    M = int(shor_result["M"])
    N = int(shor_result["N"])
    a = int(shor_result["a"])

    rng = np.random.default_rng(seed)
    shots: list[dict] = []
    for _ in range(int(max_shots)):
        k_meas = int(rng.choice(M, p=probs))
        res = factor_via_continued_fractions(k_meas, M, N, a)
        shots.append(res)
        if res["status"] == "SUCCESS":
            break
    return shots
