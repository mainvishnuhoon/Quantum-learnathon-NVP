"""Act 3 & Act 4 LWE / Mini-Kyber math engine and RSA-vs-LWE QFT showdown."""

from __future__ import annotations

import numpy as np

from src.math_engine.shor_qft import apply_qft_statevector, run_shor_qft_spectrum

DEFAULT_ALERT_MSG: str = "ALERT:OH2_TEMP_HIGH"
TOY_KYBER_Q: int = 97
TOY_KYBER_N: int = 8
TOY_KYBER_M: int = 12
TOY_KYBER_SIGMA_IDEAL: float = 1.5


def _center_mod_q(x: np.ndarray, q: int) -> np.ndarray:
    """Maps integer array mod q into symmetric interval [-(q // 2), q // 2]."""
    arr = np.asarray(x, dtype=np.int64) % int(q)
    half = int(q) // 2
    return np.where(arr > half, arr - int(q), arr).astype(np.int64)


def ascii_to_bits(text: str) -> np.ndarray:
    """Returns int64 array of shape (8 * len(text),) with big-endian bits in {0, 1}."""
    bits = []
    for ch in text:
        code = ord(ch) & 0xFF
        for shift in range(7, -1, -1):
            bits.append((code >> shift) & 1)
    return np.array(bits, dtype=np.int64)


def bits_to_ascii_safe(bits: np.ndarray) -> str:
    """Maps 8-bit chunks to printable ASCII (32..126) or '?' (preserves exact character length)."""
    arr = np.asarray(bits, dtype=np.int64).ravel()
    n_chars = arr.size // 8
    chars: list[str] = []
    for idx in range(n_chars):
        byte_bits = arr[idx * 8 : (idx + 1) * 8]
        val = 0
        for b in byte_bits:
            val = (val << 1) | (int(b) & 1)
        chars.append(chr(val) if 32 <= val <= 126 else "?")
    return "".join(chars)


def gaussian_elimination_mod_q(A: np.ndarray, t: np.ndarray, q: int = 97) -> dict:
    """
    Solves A[:n] @ s_hat = t[:n] (mod q) over F_q via pow(pivot, q-2, q).
    """
    q_i = int(q)
    A_arr = np.asarray(A, dtype=np.int64)
    t_arr = np.asarray(t, dtype=np.int64).ravel()
    n = int(A_arr.shape[1])
    if A_arr.shape[0] < n or t_arr.shape[0] < n:
        raise ValueError(f"Need at least n={n} rows in A and t, got {A_arr.shape}, {t_arr.shape}.")

    aug = np.zeros((n, n + 1), dtype=np.int64)
    aug[:, :n] = A_arr[:n, :n] % q_i
    aug[:, n] = t_arr[:n] % q_i

    pivot_steps: list[str] = []
    rank = 0
    for col in range(n):
        pivot_row = None
        for r in range(rank, n):
            if aug[r, col] % q_i != 0:
                pivot_row = r
                break
        if pivot_row is None:
            pivot_steps.append(f"Col {col}: zero column (singular)")
            continue

        if pivot_row != rank:
            aug[[rank, pivot_row]] = aug[[pivot_row, rank]]
            pivot_steps.append(f"Swap R{rank} <-> R{pivot_row}")

        pivot_val = int(aug[rank, col] % q_i)
        inv_pivot = pow(pivot_val, q_i - 2, q_i)
        aug[rank] = (aug[rank] * inv_pivot) % q_i
        pivot_steps.append(f"Norm R{rank} by inv({pivot_val})={inv_pivot} mod {q_i}")

        for r in range(n):
            if r != rank and aug[r, col] != 0:
                factor = int(aug[r, col] % q_i)
                aug[r] = (aug[r] - factor * aug[rank]) % q_i
        rank += 1

    s_hat_mod_q = (aug[:, n] % q_i).astype(np.int64)
    s_hat_centered = _center_mod_q(s_hat_mod_q, q_i)
    return {
        "s_hat_mod_q": s_hat_mod_q,
        "s_hat_centered": s_hat_centered,
        "rank": int(rank),
        "pivot_steps": pivot_steps,
    }


def keygen_lwe(
    n: int = 8,
    m: int = 12,
    q: int = 97,
    sigma: float = 1.5,
    seed: int = 42,
) -> dict:
    """
    Ensures A[:n, :n] is invertible mod q, s in {-1,0,1}^n (2 <= ||s||_1 <= 4),
    and e[:n] != 0 whenever sigma > 0.
    """
    n_i, m_i, q_i = int(n), int(m), int(q)
    sigma_f = float(sigma)
    rng = np.random.default_rng(seed)

    A = np.zeros((m_i, n_i), dtype=np.int64)
    dummy_t = np.zeros(m_i, dtype=np.int64)
    for _ in range(128):
        cand = rng.integers(0, q_i, size=(m_i, n_i), dtype=np.int64)
        if gaussian_elimination_mod_q(cand, dummy_t, q_i)["rank"] == n_i:
            A = cand
            break
    else:
        raise RuntimeError("Failed to sample an invertible A[:n, :n] mod q.")

    while True:
        s = rng.choice(np.array([-1, 0, 1], dtype=np.int64), size=n_i, p=[0.2, 0.6, 0.2])
        l1_norm = int(np.sum(np.abs(s)))
        if 2 <= l1_norm <= min(4, n_i):
            break
    s_mod_q = (s % q_i).astype(np.int64)

    if sigma_f <= 0.0:
        e = np.zeros(m_i, dtype=np.int64)
    else:
        e = np.rint(rng.normal(0.0, sigma_f, size=m_i)).astype(np.int64)
        if not np.any(e[:n_i] != 0):
            e[0] = 1

    t = ((A @ s + e) % q_i).astype(np.int64)
    return {
        "A": A,
        "s": s.astype(np.int64),
        "s_mod_q": s_mod_q,
        "e": e,
        "t": t,
        "q": q_i,
        "n": n_i,
        "m": m_i,
        "sigma": sigma_f,
    }


def encrypt_mini_kyber(
    plaintext: str,
    A: np.ndarray,
    t: np.ndarray,
    q: int = 97,
    sigma: float = 1.5,
    seed: int = 101,
) -> dict:
    """
    Bitwise LWE encryption: u[j] = (A.T @ r + e1) mod q, v[j] = (t @ r + e2 + mu*(q//2)) mod q.
    """
    A_arr = np.asarray(A, dtype=np.int64)
    t_arr = np.asarray(t, dtype=np.int64).ravel()
    m_i, n_i = A_arr.shape
    q_i = int(q)
    sigma_f = float(sigma)
    rng = np.random.default_rng(seed)

    bits_orig = ascii_to_bits(plaintext)
    L_bits = int(bits_orig.shape[0])

    weight = min(3, m_i)
    R = np.zeros((L_bits, m_i), dtype=np.int64)
    for j in range(L_bits):
        chosen = rng.choice(m_i, size=weight, replace=False)
        signs = rng.choice(np.array([-1, 1], dtype=np.int64), size=weight)
        R[j, chosen] = signs

    if sigma_f <= 0.0:
        e1 = np.zeros((L_bits, n_i), dtype=np.int64)
        e2 = np.zeros(L_bits, dtype=np.int64)
    else:
        e1 = np.rint(rng.normal(0.0, sigma_f, size=(L_bits, n_i))).astype(np.int64)
        e2 = np.rint(rng.normal(0.0, sigma_f, size=L_bits)).astype(np.int64)

    u = ((R @ A_arr + e1) % q_i).astype(np.int64)
    v = ((R @ t_arr + e2 + bits_orig * (q_i // 2)) % q_i).astype(np.int64)

    return {
        "u": u,
        "v": v,
        "noise_deltas": None,
        "bits_orig": bits_orig,
        "plaintext_orig": plaintext,
        "q": q_i,
        "sigma": sigma_f,
    }


def decrypt_mini_kyber(u: np.ndarray, v: np.ndarray, s_key: np.ndarray, q: int = 97) -> dict:
    """
    Computes d_centered in [-(q//2), q//2]; decodes bit = 0 if abs(d_centered) < q/4.0 else 1.
    """
    q_i = int(q)
    u_arr = np.asarray(u, dtype=np.int64)
    v_arr = np.asarray(v, dtype=np.int64).ravel()
    s_arr = np.asarray(s_key, dtype=np.int64).ravel()

    d_raw = (v_arr - (u_arr @ s_arr)) % q_i
    d_centered = _center_mod_q(d_raw, q_i)
    bits_dec = (np.abs(d_centered) >= (q_i / 4.0)).astype(np.int64)
    text_dec = bits_to_ascii_safe(bits_dec)

    return {
        "bits_dec": bits_dec,
        "text_dec": text_dec,
        "d_centered": d_centered,
    }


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
    """
    q_i = int(q)
    sigma_f = float(sigma)
    kg = keygen_lwe(n=n, m=m, q=q_i, sigma=sigma_f, seed=seed)
    ct = encrypt_mini_kyber(plaintext, kg["A"], kg["t"], q=q_i, sigma=sigma_f, seed=seed + 59)

    legit = decrypt_mini_kyber(ct["u"], ct["v"], kg["s_mod_q"], q=q_i)
    attack = gaussian_elimination_mod_q(kg["A"], kg["t"], q=q_i)
    attacker_dec = decrypt_mini_kyber(ct["u"], ct["v"], attack["s_hat_mod_q"], q=q_i)

    bits_orig = ct["bits_orig"]
    legit_ber = float(np.mean(legit["bits_dec"] != bits_orig))
    attacker_ber = float(np.mean(attacker_dec["bits_dec"] != bits_orig))
    noise_residuals = _center_mod_q(legit["d_centered"] - bits_orig * (q_i // 2), q_i)

    if sigma_f <= 0.0 or attacker_ber < 0.05:
        zone_label = "CRACKED_ZERO_NOISE"
    elif legit_ber > 0.05:
        zone_label = "DECRYPTION_FAILURE"
    else:
        zone_label = "GOLDILOCKS_SECURE"

    return {
        "plaintext": plaintext,
        "sigma": sigma_f,
        "q": q_i,
        "quarter_q": float(q_i / 4.0),
        "keygen": kg,
        "attack": attack,
        "legit_text": legit["text_dec"],
        "attacker_text": attacker_dec["text_dec"],
        "legit_ber": legit_ber,
        "attacker_ber": attacker_ber,
        "noise_residuals": noise_residuals,
        "zone_label": zone_label,
    }


def sweep_mini_kyber_noise(
    sigmas: np.ndarray | None = None,
    plaintext: str = DEFAULT_ALERT_MSG,
    q: int = 97,
) -> dict:
    """
    Sweeps sigmas (default [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 8.0, 12.0, 18.0, 25.0]).
    """
    if sigmas is None:
        sigma_arr = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 8.0, 12.0, 18.0, 25.0], dtype=np.float64)
    else:
        sigma_arr = np.asarray(sigmas, dtype=np.float64).ravel()

    demos: list[dict] = []
    legit_bers = np.zeros(sigma_arr.shape[0], dtype=np.float64)
    attacker_bers = np.zeros(sigma_arr.shape[0], dtype=np.float64)

    for idx, sig in enumerate(sigma_arr):
        demo = run_goldilocks_telemetry_demo(plaintext=plaintext, sigma=float(sig), q=q)
        demos.append(demo)
        legit_bers[idx] = demo["legit_ber"]
        attacker_bers[idx] = demo["attacker_ber"]

    return {
        "sigmas": sigma_arr,
        "demos": demos,
        "legit_bers": legit_bers,
        "attacker_bers": attacker_bers,
    }


def _spectral_metrics(probs: np.ndarray) -> tuple[float, float]:
    """Computes Peak-to-Noise SNR and normalized Shannon spectral entropy in [0, 1]."""
    p = np.asarray(probs, dtype=np.float64)
    p = p / np.sum(p)
    mean_p = float(np.mean(p))
    snr = float(np.max(p) / mean_p) if mean_p > 0.0 else 0.0
    nz = p[p > 1e-15]
    entropy = float(-np.sum(nz * np.log2(nz)))
    entropy_norm = float(entropy / np.log2(float(p.size)))
    return snr, entropy_norm


def run_qft_showdown(
    N_rsa: int = 15,
    a_rsa: int = 7,
    n_qubits: int = 8,
    q_lwe: int = 97,
    sigmas: np.ndarray | None = None,
    seed: int = 42,
) -> dict:
    """
    Act 4 Differentiator: Runs real n_qubits Qiskit QFT Statevector on RSA (a^x mod N) vs
    LWE phase-kickback signal exp(-2j*pi*((a(x).s + e_x) mod q)/q) across sigmas.
    """
    rsa_res = run_shor_qft_spectrum(N=N_rsa, a=a_rsa, n_count=n_qubits)
    M = int(rsa_res["M"])
    freqs = np.arange(M, dtype=np.int64)
    rsa_probs = np.asarray(rsa_res["qft_probs"], dtype=np.float64)
    rsa_snr, rsa_entropy_norm = _spectral_metrics(rsa_probs)
    used_qiskit = bool(rsa_res["used_qiskit"])

    if sigmas is None:
        sigma_arr = np.array([0.0, 2.0, 4.0, 7.0, 10.0, 14.0, 19.0, 25.0, 35.0], dtype=np.float64)
    else:
        sigma_arr = np.asarray(sigmas, dtype=np.float64).ravel()

    rng = np.random.default_rng(seed)
    base_unit_noise = rng.normal(0.0, 1.0, size=M)
    x_vals = np.arange(M, dtype=np.int64)
    s_lwe = 11  # Fixed slope mod q_lwe so sigma=0 exhibits sharp linear-phase QFT peak
    q_i = int(q_lwe)

    n_sig = int(sigma_arr.shape[0])
    lwe_probs = np.zeros((n_sig, M), dtype=np.float64)
    lwe_snrs = np.zeros(n_sig, dtype=np.float64)
    lwe_entropies_norm = np.zeros(n_sig, dtype=np.float64)

    for idx, sig in enumerate(sigma_arr):
        if sig <= 0.0:
            e_x = np.zeros(M, dtype=np.int64)
        else:
            e_x = np.rint(float(sig) * base_unit_noise).astype(np.int64)
        phases = ((x_vals * s_lwe + e_x) % q_i).astype(np.float64)
        psi_lwe = np.exp(-2j * np.pi * phases / float(q_i)) / np.sqrt(float(M))
        qft_lwe = apply_qft_statevector(psi_lwe, inverse=False)
        used_qiskit = used_qiskit and bool(qft_lwe["used_qiskit"])

        probs = np.asarray(qft_lwe["probs"], dtype=np.float64)
        lwe_probs[idx] = probs
        snr, ent_norm = _spectral_metrics(probs)
        lwe_snrs[idx] = snr
        lwe_entropies_norm[idx] = ent_norm

    return {
        "n_qubits": int(n_qubits),
        "M": M,
        "q_lwe": q_i,
        "freqs": freqs,
        "rsa_probs": rsa_probs,
        "rsa_snr": rsa_snr,
        "rsa_entropy_norm": rsa_entropy_norm,
        "sigmas": sigma_arr,
        "lwe_probs": lwe_probs,
        "lwe_snrs": lwe_snrs,
        "lwe_entropies_norm": lwe_entropies_norm,
        "used_qiskit": used_qiskit,
    }
