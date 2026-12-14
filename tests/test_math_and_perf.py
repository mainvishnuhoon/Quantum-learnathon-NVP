"""Automated QA suite for Quantum-Learn-A-Thon Track 04 (Post-Quantum Cryptography).

Covers:
1. Act 0 & Act 1 (src/math_engine/shor_qft.py): Qiskit Bloch sphere norm/interference,
   explicit QFT circuit & NumPy FFT parity, Shor spectrum peaks, Phase Wheel alignment,
   Continued Fractions recovery & retry diagnostics, and Born-rule shot simulation.
2. Act 2 (src/math_engine/lattice_svp.py): preset bases, unimodular |det(U)| == 1,
   Hadamard ratio invariants, 3D 343-point cap, exact SVP, Babai CVP Good vs. Bad basis,
   LLL reduction with step snapshots, and dimension escalation to ML-KEM.
3. Act 3 & Act 4 (src/math_engine/lwe_kyber.py): ASCII <-> bit round-trip, F_97 Gaussian
   elimination breaking sigma=0 and failing for sigma > 0, Mini-Kyber encrypt/decrypt of
   "ALERT:OH2_TEMP_HIGH" across the 3 Goldilocks noise regimes, and 8-qubit Qiskit QFT
   RSA-vs-LWE showdown metrics.
4. Runtime performance (< 3.0s full math pipeline) and Kaggle static-viewer safety
   (no go.FigureWidget anywhere in src/visuals/).
"""

from __future__ import annotations

import ast
import math
from pathlib import Path
import time

import numpy as np
import pytest

from src.math_engine.lattice_svp import (
    babai_cvp,
    compute_dimension_escalation,
    compute_hadamard_ratio,
    generate_lattice_points,
    get_preset_good_basis,
    lll_reduce_with_steps,
    make_unimodular_matrix,
    scramble_basis,
    solve_exact_svp,
)
from src.math_engine.lwe_kyber import (
    DEFAULT_ALERT_MSG,
    TOY_KYBER_M,
    TOY_KYBER_N,
    TOY_KYBER_Q,
    TOY_KYBER_SIGMA_IDEAL,
    ascii_to_bits,
    bits_to_ascii_safe,
    decrypt_mini_kyber,
    encrypt_mini_kyber,
    gaussian_elimination_mod_q,
    keygen_lwe,
    run_goldilocks_telemetry_demo,
    run_qft_showdown,
    sweep_mini_kyber_noise,
)
from src.math_engine.shor_qft import (
    HAS_QISKIT,
    apply_qft_statevector,
    build_qft_circuit,
    compute_phase_wheel,
    factor_via_continued_fractions,
    precompute_bloch_sweep,
    run_shor_qft_spectrum,
    simulate_bloch_qubit,
    simulate_shor_shots,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
VISUALS_DIR = REPO_ROOT / "src" / "visuals"


# ---------------------------------------------------------------------------
# Act 0 & Act 1: Bloch Sphere, Qiskit QFT, Phase Wheel & Shor Factoring
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("phi", [0.0, np.pi / 3, np.pi / 2, np.pi, 1.75 * np.pi])
def test_bloch_qubit_norm_and_interference(phi: float) -> None:
    """Bloch vector has unit norm and H-RZ(phi)-H matches [cos^2(phi/2), sin^2(phi/2)]."""
    res = simulate_bloch_qubit(phi=phi, theta=np.pi / 2, apply_readout_h=False)

    assert res["used_qiskit"] is HAS_QISKIT
    assert res["used_qiskit"] is True
    assert res["statevector"].shape == (2,)
    assert res["bloch_xyz"].shape == (3,)
    assert math.isclose(float(np.linalg.norm(res["bloch_xyz"])), 1.0, rel_tol=0.0, abs_tol=1e-9)
    assert math.isclose(float(np.sum(res["probs"])), 1.0, rel_tol=0.0, abs_tol=1e-9)
    assert math.isclose(float(np.sum(res["interf_probs"])), 1.0, rel_tol=0.0, abs_tol=1e-9)

    expected_interf = np.array([math.cos(phi / 2.0) ** 2, math.sin(phi / 2.0) ** 2], dtype=np.float64)
    np.testing.assert_allclose(res["interf_probs"], expected_interf, atol=1e-9, rtol=0.0)

    # Readout H applied directly should match interf_probs.
    res_readout = simulate_bloch_qubit(phi=phi, theta=np.pi / 2, apply_readout_h=True)
    np.testing.assert_allclose(res_readout["probs"], expected_interf, atol=1e-9, rtol=0.0)


def test_precompute_bloch_sweep_shapes_and_norms() -> None:
    """Bloch sweep precomputes normalized states and unit Bloch vectors for every slider step."""
    sweep = precompute_bloch_sweep(n_steps=19, theta=np.pi / 2)
    assert sweep["phis"].shape == (19,)
    assert sweep["bloch_xyz"].shape == (19, 3)
    assert sweep["statevectors"].shape == (19, 2)
    assert sweep["probs"].shape == (19, 2)
    assert sweep["interf_probs"].shape == (19, 2)
    assert isinstance(sweep["sample_circuit_text"], str) and len(sweep["sample_circuit_text"]) > 0
    assert sweep["used_qiskit"] is True

    norms = np.linalg.norm(sweep["bloch_xyz"], axis=1)
    np.testing.assert_allclose(norms, np.ones(19), atol=1e-9, rtol=0.0)
    np.testing.assert_allclose(np.sum(sweep["probs"], axis=1), np.ones(19), atol=1e-9, rtol=0.0)
    np.testing.assert_allclose(np.sum(sweep["interf_probs"], axis=1), np.ones(19), atol=1e-9, rtol=0.0)


def test_qft_circuit_and_numpy_fft_parity() -> None:
    """Explicit Qiskit QFT circuit uses only h/cp/swap, probabilities sum to 1, and matches IFFT."""
    n_qubits = 4
    M = 2 ** n_qubits
    qc = build_qft_circuit(n_qubits, inverse=False)
    assert qc is not None
    assert set(qc.count_ops().keys()).issubset({"h", "cp", "swap"})

    rng = np.random.default_rng(7)
    raw = rng.normal(size=M) + 1j * rng.normal(size=M)
    psi = raw / np.linalg.norm(raw)

    qft_res = apply_qft_statevector(psi, inverse=False)
    assert qft_res["used_qiskit"] is True
    assert qft_res["qft_statevector"].shape == (M,)
    assert math.isclose(float(np.sum(qft_res["probs"])), 1.0, rel_tol=0.0, abs_tol=1e-11)
    assert qft_res["gate_counts"] == {"h": 4, "cp": 6, "swap": 2}

    expected_qft = np.fft.ifft(psi, norm="ortho")
    np.testing.assert_allclose(qft_res["qft_statevector"], expected_qft, atol=1e-11, rtol=0.0)

    # Inverse QFT recovers the original statevector.
    iqft_res = apply_qft_statevector(qft_res["qft_statevector"], inverse=True)
    np.testing.assert_allclose(iqft_res["qft_statevector"], psi, atol=1e-11, rtol=0.0)


def test_shor_qft_spectrum_and_phase_wheel() -> None:
    """Shor QFT spectrum for (N=15, a=7) concentrates probability at multiples of M/r = 64."""
    shor = run_shor_qft_spectrum(N=15, a=7, n_count=8, x0_offset=0)
    assert shor["M"] == 256
    assert shor["true_r"] == 4
    assert shor["used_qiskit"] is True
    assert math.isclose(float(np.sum(shor["qft_probs"])), 1.0, rel_tol=0.0, abs_tol=1e-10)
    assert set(shor["peak_ks"].tolist()) == {0, 64, 128, 192}

    pw = compute_phase_wheel(shor["collapsed_xs"], shor["M"], k_values=np.array([64, 65, 128]))
    assert pw["phasors"].shape == (3, shor["collapsed_xs"].size)
    assert pw["alignment_score"].shape == (3,)
    # Constructive alignment at k=64 and k=128 vs. destructive cancellation at k=65.
    assert pw["alignment_score"][0] > 0.99
    assert pw["alignment_score"][2] > 0.99
    assert pw["alignment_score"][1] < 0.05


def test_shor_continued_fractions_factoring_and_retries() -> None:
    """Continued fractions recovers (3, 5) and (3, 7) and emits explicit retry statuses."""
    # (N=15, a=7, r=4): k=64 -> 64/256 = 1/4 -> factors (3, 5)
    res_15 = factor_via_continued_fractions(k_measured=64, M=256, N=15, a=7)
    assert res_15["status"] == "SUCCESS"
    assert res_15["candidate_r"] == 4
    assert res_15["factors"] == (3, 5)

    # (N=21, a=2, r=6): k=43 -> 43/256 has convergent 1/6 -> factors (3, 7)
    res_21 = factor_via_continued_fractions(k_measured=43, M=256, N=21, a=2)
    assert res_21["status"] == "SUCCESS"
    assert (1, 6) in res_21["convergents"]
    assert res_21["candidate_r"] == 6
    assert res_21["factors"] == (3, 7)

    # Explicit retry branches required by HANDOFF.md
    assert factor_via_continued_fractions(0, 256, 15, 7)["status"] == "RETRY_K_ZERO"
    assert factor_via_continued_fractions(128, 256, 15, 14)["status"] == "RETRY_TRIVIAL_ROOT"
    assert factor_via_continued_fractions(85, 256, 21, 4)["status"] == "RETRY_ODD_R"

    # Born-rule shot simulation recovers factors within max_shots.
    shor = run_shor_qft_spectrum(N=15, a=7, n_count=8)
    shots = simulate_shor_shots(shor, max_shots=8, seed=42)
    assert 1 <= len(shots) <= 8
    assert shots[-1]["status"] == "SUCCESS"
    assert shots[-1]["factors"] == (3, 5)


# ---------------------------------------------------------------------------
# Act 2: Lattice Invariants, Unimodular U, SVP, Babai CVP, LLL & Escalation
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("dim", [2, 3])
@pytest.mark.parametrize("s", [0, 1, 2, 3, 4, 5, 6])
def test_unimodular_and_scramble_invariants(dim: int, s: int) -> None:
    """Unimodular matrix has abs(det(U)) == 1 and scrambling preserves |det(basis)|."""
    good = get_preset_good_basis(dim)
    U = make_unimodular_matrix(dim=dim, scramble_level=s)
    assert U.shape == (dim, dim)
    assert abs(int(round(float(np.linalg.det(U.astype(np.float64)))))) == 1

    scram = scramble_basis(good, scramble_level=s)
    assert abs(scram["det_U"]) == 1
    assert math.isclose(abs(scram["det_good"]), abs(scram["det_bad"]), abs_tol=1e-9)
    assert 0.0 < scram["hadamard_good"] <= 1.0
    assert 0.0 < scram["hadamard_bad"] <= 1.0
    if s >= 2:
        assert scram["hadamard_bad"] < scram["hadamard_good"]


def test_3d_lattice_points_343_cap_and_exact_svp() -> None:
    """3D point generation clamps coord_range to <= 3 (7^3 = 343 points); exact SVP finds lambda_1."""
    basis_3d = get_preset_good_basis(3)
    pts_3d = generate_lattice_points(basis_3d, coord_range=9)
    assert pts_3d["points"].shape[0] <= 343
    assert pts_3d["points"].shape == (343, 3)

    basis_2d = get_preset_good_basis(2)
    svp_2d = solve_exact_svp(basis_2d, search_range=4)
    assert math.isclose(svp_2d["lambda_1"], math.sqrt(17.0), rel_tol=0.0, abs_tol=1e-9)
    assert svp_2d["all_shortest"].shape[1] == 2


def test_babai_cvp_good_succeeds_bad_degrades_and_lll_recovers() -> None:
    """Babai CVP succeeds on Good basis, degrades on Bad basis, and LLL restores Hadamard > 0.75."""
    good = get_preset_good_basis(2)
    target = np.array([6.8, 5.1], dtype=np.float64)

    res_good = babai_cvp(good, target, reference_good_basis=good)
    assert res_good["succeeded"] is True
    np.testing.assert_allclose(res_good["babai_point"], np.array([5.0, 5.0]), atol=1e-9)
    assert math.isclose(res_good["babai_distance"], res_good["true_distance"], abs_tol=1e-9)

    bad = scramble_basis(good, scramble_level=3)["bad_basis"]
    res_bad = babai_cvp(bad, target, reference_good_basis=good)
    assert res_bad["succeeded"] is False
    assert res_bad["babai_distance"] > res_bad["true_distance"] * 5.0

    lll_res = lll_reduce_with_steps(bad, delta=0.75, max_steps=50)
    assert lll_res["hadamard_final"] > 0.75
    assert lll_res["hadamard_final"] > lll_res["hadamard_initial"]
    assert len(lll_res["steps"]) >= 2
    assert math.isclose(
        abs(float(np.linalg.det(lll_res["reduced_basis"].astype(np.float64)))),
        abs(float(np.linalg.det(good.astype(np.float64)))),
        abs_tol=1e-6,
    )

    # Babai succeeds again once basis is LLL-reduced.
    res_lll = babai_cvp(lll_res["reduced_basis"], target, reference_good_basis=good)
    assert res_lll["succeeded"] is True


def test_dimension_escalation_ml_kem_milestones() -> None:
    """Dimension escalation returns monotonic SVP cost curves including ML-KEM-768."""
    esc = compute_dimension_escalation()
    assert esc["dims"].shape == (13,)
    assert np.all(np.diff(esc["classical_log2_ops"]) > 0)
    assert np.all(np.diff(esc["quantum_log2_ops"]) > 0)
    assert np.all(esc["classical_log2_ops"] > esc["quantum_log2_ops"])
    milestone_dims = {m["dim"] for m in esc["milestones"]}
    assert {2, 3, 512, 768, 1024}.issubset(milestone_dims)


# ---------------------------------------------------------------------------
# Act 3 & Act 4: LWE Gaussian Elimination, Mini-Kyber & QFT Showdown
# ---------------------------------------------------------------------------


def test_ascii_bit_round_trip() -> None:
    """19-char factory alert encodes to 152 bits and decodes losslessly."""
    bits = ascii_to_bits(DEFAULT_ALERT_MSG)
    assert bits.shape == (152,)
    assert set(bits.tolist()).issubset({0, 1})
    assert bits_to_ascii_safe(bits) == DEFAULT_ALERT_MSG


def test_lwe_gaussian_elim_and_mini_kyber_direct() -> None:
    """Gaussian elimination breaks sigma=0 exactly and fails for sigma=1.5 while receiver succeeds."""
    kg_zero = keygen_lwe(n=TOY_KYBER_N, m=TOY_KYBER_M, q=TOY_KYBER_Q, sigma=0.0, seed=42)
    atk_zero = gaussian_elimination_mod_q(kg_zero["A"], kg_zero["t"], q=TOY_KYBER_Q)
    assert atk_zero["rank"] == TOY_KYBER_N
    np.testing.assert_array_equal(atk_zero["s_hat_mod_q"], kg_zero["s_mod_q"])

    ct_zero = encrypt_mini_kyber(
        DEFAULT_ALERT_MSG, kg_zero["A"], kg_zero["t"], q=TOY_KYBER_Q, sigma=0.0, seed=101
    )
    assert decrypt_mini_kyber(ct_zero["u"], ct_zero["v"], kg_zero["s_mod_q"], q=TOY_KYBER_Q)["text_dec"] == DEFAULT_ALERT_MSG
    assert decrypt_mini_kyber(ct_zero["u"], ct_zero["v"], atk_zero["s_hat_mod_q"], q=TOY_KYBER_Q)["text_dec"] == DEFAULT_ALERT_MSG

    kg_ideal = keygen_lwe(
        n=TOY_KYBER_N, m=TOY_KYBER_M, q=TOY_KYBER_Q, sigma=TOY_KYBER_SIGMA_IDEAL, seed=42
    )
    atk_ideal = gaussian_elimination_mod_q(kg_ideal["A"], kg_ideal["t"], q=TOY_KYBER_Q)
    assert atk_ideal["rank"] == TOY_KYBER_N
    assert not np.array_equal(atk_ideal["s_hat_mod_q"], kg_ideal["s_mod_q"])

    ct_ideal = encrypt_mini_kyber(
        DEFAULT_ALERT_MSG,
        kg_ideal["A"],
        kg_ideal["t"],
        q=TOY_KYBER_Q,
        sigma=TOY_KYBER_SIGMA_IDEAL,
        seed=101,
    )
    legit_dec = decrypt_mini_kyber(ct_ideal["u"], ct_ideal["v"], kg_ideal["s_mod_q"], q=TOY_KYBER_Q)
    atk_dec = decrypt_mini_kyber(ct_ideal["u"], ct_ideal["v"], atk_ideal["s_hat_mod_q"], q=TOY_KYBER_Q)
    assert legit_dec["text_dec"] == DEFAULT_ALERT_MSG
    assert atk_dec["text_dec"] != DEFAULT_ALERT_MSG


def test_goldilocks_three_noise_regimes_and_sweep() -> None:
    """Mini-Kyber telemetry demo satisfies all 3 Goldilocks zones and sweeps cleanly."""
    z1 = run_goldilocks_telemetry_demo(DEFAULT_ALERT_MSG, sigma=0.0)
    assert z1["zone_label"] == "CRACKED_ZERO_NOISE"
    assert z1["legit_text"] == DEFAULT_ALERT_MSG
    assert z1["attacker_text"] == DEFAULT_ALERT_MSG
    assert z1["legit_ber"] == 0.0
    assert z1["attacker_ber"] == 0.0

    z2 = run_goldilocks_telemetry_demo(DEFAULT_ALERT_MSG, sigma=1.5)
    assert z2["zone_label"] == "GOLDILOCKS_SECURE"
    assert z2["legit_text"] == DEFAULT_ALERT_MSG
    assert z2["legit_ber"] == 0.0
    assert z2["attacker_text"] != DEFAULT_ALERT_MSG
    assert z2["attacker_ber"] > 0.25

    z3 = run_goldilocks_telemetry_demo(DEFAULT_ALERT_MSG, sigma=25.0)
    assert z3["zone_label"] == "DECRYPTION_FAILURE"
    assert z3["legit_ber"] > 0.20

    sweep = sweep_mini_kyber_noise()
    assert sweep["sigmas"].shape[0] == len(sweep["demos"])
    assert sweep["legit_bers"][0] == 0.0
    assert sweep["attacker_bers"][0] == 0.0
    assert sweep["legit_bers"][-1] > 0.20


def test_act4_qft_showdown_snr_and_entropy() -> None:
    """Real 8-qubit Qiskit QFT spike on LWE melts into high-entropy noise as sigma grows."""
    sd = run_qft_showdown(N_rsa=15, a_rsa=7, n_qubits=8, q_lwe=97)
    assert sd["used_qiskit"] is True
    assert sd["M"] == 256
    assert math.isclose(float(np.sum(sd["rsa_probs"])), 1.0, abs_tol=1e-10)
    np.testing.assert_allclose(np.sum(sd["lwe_probs"], axis=1), np.ones(sd["sigmas"].size), atol=1e-10)
    assert sd["lwe_snrs"][0] > 5.0 * sd["lwe_snrs"][-1]
    assert sd["lwe_entropies_norm"][-1] > sd["lwe_entropies_norm"][0]


# ---------------------------------------------------------------------------
# Performance & Kaggle Public-Viewer Safety
# ---------------------------------------------------------------------------


def test_full_math_pipeline_runtime_under_3_seconds() -> None:
    """Full Acts 0-4 math compute pipeline executes well under 3.0 seconds."""
    t0 = time.perf_counter()
    precompute_bloch_sweep(n_steps=37)
    shor = run_shor_qft_spectrum(N=15, a=7, n_count=8)
    compute_phase_wheel(shor["collapsed_xs"], shor["M"])
    simulate_shor_shots(shor, max_shots=8, seed=42)

    good2 = get_preset_good_basis(2)
    scram2 = scramble_basis(good2, scramble_level=3)
    babai_cvp(scram2["bad_basis"], np.array([6.8, 5.1]), reference_good_basis=good2)
    lll_reduce_with_steps(scram2["bad_basis"])
    generate_lattice_points(get_preset_good_basis(3), coord_range=3)
    compute_dimension_escalation()

    sweep_mini_kyber_noise()
    run_qft_showdown(N_rsa=15, a_rsa=7, n_qubits=8, q_lwe=97)
    elapsed = time.perf_counter() - t0

    assert elapsed < 3.0, f"Math pipeline took {elapsed:.3f}s (budget < 3.0s)."


def _docstring_node_ids(tree: ast.AST) -> set[int]:
    """Returns object ids of ast.Constant nodes that serve as module/class/function docstrings."""
    doc_ids: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.body and isinstance(node.body[0], ast.Expr):
                val = node.body[0].value
                if isinstance(val, ast.Constant) and isinstance(val.value, str):
                    doc_ids.add(id(val))
    return doc_ids


def test_no_figure_widget_in_visuals() -> None:
    """No file in src/visuals/ may import, reference, or construct go.FigureWidget."""
    py_files = sorted(VISUALS_DIR.glob("*.py"))
    assert len(py_files) >= 1

    for py_file in py_files:
        source = py_file.read_text(encoding="utf-8")
        tree = ast.parse(source, filename=str(py_file))
        doc_ids = _docstring_node_ids(tree)
        for node in ast.walk(tree):
            if isinstance(node, ast.Name):
                assert node.id != "FigureWidget", f"FigureWidget Name in {py_file.name}"
            elif isinstance(node, ast.Attribute):
                assert node.attr != "FigureWidget", f"FigureWidget Attribute in {py_file.name}"
            elif isinstance(node, ast.alias):
                assert "FigureWidget" not in node.name, f"FigureWidget import in {py_file.name}"
                if node.asname:
                    assert "FigureWidget" not in node.asname, f"FigureWidget alias in {py_file.name}"
            elif isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in doc_ids:
                assert "FigureWidget" not in node.value, f"FigureWidget string literal in {py_file.name}"
