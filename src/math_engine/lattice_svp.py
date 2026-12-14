"""Act 2 lattice math engine: Unimodular basis scrambling, SVP, Babai CVP, LLL, and dimension scaling."""

from __future__ import annotations

import numpy as np


def get_preset_good_basis(dim: int = 2) -> np.ndarray:
    """dim=2 -> [[4,1],[1,4]] (int64, det=15); dim=3 -> [[4,1,0],[1,4,1],[0,1,4]] (int64, det=56)."""
    if dim == 2:
        return np.array([[4, 1], [1, 4]], dtype=np.int64)
    if dim == 3:
        return np.array([[4, 1, 0], [1, 4, 1], [0, 1, 4]], dtype=np.int64)
    raise ValueError(f"Unsupported preset basis dimension {dim}; expected 2 or 3.")


def make_unimodular_matrix(dim: int = 2, scramble_level: int = 3) -> np.ndarray:
    """Returns int64 U of shape (dim, dim) with exact det(U) == +1 (s=0 -> Identity)."""
    if dim < 2:
        raise ValueError("dim must be >= 2.")
    s = int(scramble_level)
    if s == 0:
        return np.eye(dim, dtype=np.int64)

    if dim == 2:
        return np.array([[s * s + 1, s], [s, 1]], dtype=np.int64)

    u_upper = np.eye(dim, dtype=np.int64)
    u_lower = np.eye(dim, dtype=np.int64)
    for i in range(dim):
        for j in range(i + 1, dim):
            u_upper[i, j] = s
    for i in range(1, dim):
        u_lower[i, i - 1] = s
    return (u_upper @ u_lower).astype(np.int64)


def compute_hadamard_ratio(basis: np.ndarray) -> float:
    """Returns float in (0.0, 1.0]: (|det(B)| / prod(||b_i||_2))**(1/dim)."""
    B = np.asarray(basis, dtype=np.float64)
    if B.ndim != 2 or B.shape[0] != B.shape[1]:
        raise ValueError(f"basis must be square (dim, dim), got {B.shape}.")
    dim = B.shape[0]
    row_norms = np.linalg.norm(B, axis=1)
    prod_norms = float(np.prod(row_norms))
    if prod_norms <= 0.0:
        return 0.0
    det_abs = abs(float(np.linalg.det(B)))
    ratio = (det_abs / prod_norms) ** (1.0 / float(dim))
    return float(np.clip(ratio, 0.0, 1.0))


def scramble_basis(good_basis: np.ndarray, scramble_level: int = 3) -> dict:
    """
    Applies integer unimodular transformation U (det(U) == +1) to row-basis good_basis.
    """
    G = np.asarray(good_basis, dtype=np.int64)
    if G.ndim != 2 or G.shape[0] != G.shape[1]:
        raise ValueError(f"good_basis must be square (dim, dim), got {G.shape}.")
    dim = G.shape[0]
    s = int(scramble_level)
    U = make_unimodular_matrix(dim=dim, scramble_level=s)
    B = (U @ G).astype(np.int64)

    det_good = float(round(float(np.linalg.det(G.astype(np.float64)))))
    det_bad = float(round(float(np.linalg.det(B.astype(np.float64)))))
    det_U = int(round(float(np.linalg.det(U.astype(np.float64)))))

    return {
        "good_basis": G,
        "bad_basis": B,
        "unimodular_U": U,
        "det_good": det_good,
        "det_bad": det_bad,
        "det_U": det_U,
        "hadamard_good": compute_hadamard_ratio(G),
        "hadamard_bad": compute_hadamard_ratio(B),
        "scramble_level": s,
    }


def _integer_grid(dim: int, coord_range: int) -> np.ndarray:
    """Generates integer grid coordinates in [-coord_range, coord_range]^dim."""
    axis = np.arange(-coord_range, coord_range + 1, dtype=np.int64)
    meshes = np.meshgrid(*([axis] * dim), indexing="ij")
    return np.stack([m.ravel() for m in meshes], axis=1).astype(np.int64)


def generate_lattice_points(basis: np.ndarray, coord_range: int = 3) -> dict:
    """
    HARD CAP: if basis.shape[0] == 3, clamps coord_range = min(coord_range, 3) (<= 7^3 = 343 points).
    """
    B = np.asarray(basis, dtype=np.float64)
    if B.ndim != 2 or B.shape[0] != B.shape[1]:
        raise ValueError(f"basis must be square (dim, dim), got {B.shape}.")
    dim = B.shape[0]
    r = max(0, int(coord_range))
    if dim == 3:
        r = min(r, 3)

    coords_int = _integer_grid(dim, r)
    points = (coords_int.astype(np.float64) @ B).astype(np.float64)
    norms = np.linalg.norm(points, axis=1).astype(np.float64)

    return {
        "coords_int": coords_int,
        "points": points,
        "norms": norms,
    }


def solve_exact_svp(good_basis: np.ndarray, search_range: int = 4) -> dict:
    """
    Enumerates non-zero lattice vectors in [-search_range, search_range]^dim to find lambda_1.
    """
    B = np.asarray(good_basis, dtype=np.float64)
    if B.ndim != 2 or B.shape[0] != B.shape[1]:
        raise ValueError(f"good_basis must be square (dim, dim), got {B.shape}.")
    dim = B.shape[0]
    r = max(1, int(search_range))

    coords = _integer_grid(dim, r)
    non_zero_mask = np.any(coords != 0, axis=1)
    coords = coords[non_zero_mask]

    points = (coords.astype(np.float64) @ B).astype(np.float64)
    norms = np.linalg.norm(points, axis=1).astype(np.float64)
    lambda_1 = float(np.min(norms))

    min_mask = np.isclose(norms, lambda_1, rtol=0.0, atol=1e-9)
    all_shortest = points[min_mask].astype(np.float64)
    shortest_vector = all_shortest[0].astype(np.float64)

    return {
        "shortest_vector": shortest_vector,
        "lambda_1": lambda_1,
        "all_shortest": all_shortest,
    }


def _gram_schmidt(B: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Computes Gram-Schmidt orthogonalized row vectors, mu matrix, and squared norms."""
    B_f = B.astype(np.float64)
    dim = B_f.shape[0]
    B_star = np.zeros_like(B_f)
    mu = np.eye(dim, dtype=np.float64)
    norm_sq = np.zeros(dim, dtype=np.float64)

    for i in range(dim):
        v = B_f[i].copy()
        for j in range(i):
            if norm_sq[j] > 1e-15:
                mu[i, j] = float(np.dot(B_f[i], B_star[j]) / norm_sq[j])
                v = v - mu[i, j] * B_star[j]
            else:
                mu[i, j] = 0.0
        B_star[i] = v
        norm_sq[i] = float(np.dot(v, v))
    return B_star, mu, norm_sq


def lll_reduce_with_steps(basis: np.ndarray, delta: float = 0.75, max_steps: int = 50) -> dict:
    """
    Runs LLL reduction on row-basis, recording snapshots for Plotly step slider.
    """
    B = np.asarray(basis, dtype=np.int64).copy()
    if B.ndim != 2 or B.shape[0] != B.shape[1]:
        raise ValueError(f"basis must be square (dim, dim), got {B.shape}.")
    dim = B.shape[0]
    det_val = float(round(float(np.linalg.det(B.astype(np.float64)))))

    def _snapshot(idx: int, action: str) -> dict:
        row_norms = np.linalg.norm(B.astype(np.float64), axis=1)
        return {
            "step_idx": idx,
            "action": action,
            "basis": B.copy(),
            "hadamard_ratio": compute_hadamard_ratio(B),
            "max_norm": float(np.max(row_norms)),
            "det": det_val,
        }

    hadamard_initial = compute_hadamard_ratio(B)
    steps: list[dict] = [_snapshot(0, "Initial basis")]
    _, mu, norm_sq = _gram_schmidt(B)

    k = 1
    while k < dim and len(steps) <= max_steps:
        for j in range(k - 1, -1, -1):
            q = int(round(mu[k, j]))
            if q != 0:
                B[k] = B[k] - q * B[j]
                _, mu, norm_sq = _gram_schmidt(B)
                steps.append(_snapshot(len(steps), f"Size-reduce b{k + 1} -= ({q})*b{j + 1}"))
                if len(steps) > max_steps:
                    break
        if len(steps) > max_steps:
            break

        lhs = norm_sq[k]
        rhs = (float(delta) - mu[k, k - 1] ** 2) * norm_sq[k - 1]
        if lhs < rhs - 1e-12:
            B[[k - 1, k]] = B[[k, k - 1]]
            _, mu, norm_sq = _gram_schmidt(B)
            steps.append(_snapshot(len(steps), f"Lovasz swap b{k} <-> b{k + 1}"))
            k = max(k - 1, 1)
        else:
            k += 1

    hadamard_final = compute_hadamard_ratio(B)
    return {
        "reduced_basis": B,
        "steps": steps,
        "hadamard_initial": hadamard_initial,
        "hadamard_final": hadamard_final,
    }


def babai_cvp(
    basis: np.ndarray,
    target: np.ndarray,
    reference_good_basis: np.ndarray | None = None,
) -> dict:
    """
    Runs Babai's rounding CVP solver on row-basis and compares against exact closest lattice point.
    """
    B = np.asarray(basis, dtype=np.float64)
    w = np.asarray(target, dtype=np.float64).ravel()
    dim = B.shape[0]
    if B.shape != (dim, dim) or w.shape != (dim,):
        raise ValueError(f"Dimension mismatch: basis {B.shape}, target {w.shape}.")

    exact_coords = np.linalg.solve(B.T, w).astype(np.float64)
    babai_coeffs = np.rint(exact_coords).astype(np.int64)
    babai_point = (babai_coeffs.astype(np.float64) @ B).astype(np.float64)
    babai_distance = float(np.linalg.norm(w - babai_point))

    if reference_good_basis is not None:
        G = np.asarray(reference_good_basis, dtype=np.float64)
    else:
        G = lll_reduce_with_steps(np.rint(B).astype(np.int64))["reduced_basis"].astype(np.float64)

    ref_coords = np.linalg.solve(G.T, w)
    center = np.rint(ref_coords).astype(np.int64)
    offsets = _integer_grid(dim, 2)
    candidates_coords = center[None, :] + offsets
    candidates = candidates_coords.astype(np.float64) @ G
    dists = np.linalg.norm(candidates - w[None, :], axis=1)
    best_idx = int(np.argmin(dists))

    true_closest_point = candidates[best_idx].astype(np.float64)
    true_distance = float(dists[best_idx])
    succeeded = bool(
        np.isclose(babai_distance, true_distance, rtol=0.0, atol=1e-7)
        or np.allclose(babai_point, true_closest_point, rtol=0.0, atol=1e-7)
    )

    return {
        "target": w.astype(np.float64),
        "babai_point": babai_point,
        "babai_coeffs": babai_coeffs,
        "exact_coords": exact_coords,
        "babai_distance": babai_distance,
        "true_closest_point": true_closest_point,
        "true_distance": true_distance,
        "succeeded": succeeded,
    }


def compute_dimension_escalation() -> dict:
    """
    Computes classical (2^(0.292*d)) vs quantum (2^(0.265*d)) SVP complexity across dimensions.
    """
    dims = np.array([2, 3, 16, 32, 64, 96, 128, 192, 256, 384, 512, 768, 1024], dtype=np.int64)
    classical_log2_ops = (0.292 * dims).astype(np.float64)
    quantum_log2_ops = (0.265 * dims).astype(np.float64)

    milestone_defs = [
        (2, "2D Toy Lattice"),
        (3, "3D Toy Lattice"),
        (512, "ML-KEM-512 (NIST Cat 1)"),
        (768, "ML-KEM-768 (NIST Cat 3)"),
        (1024, "ML-KEM-1024 (NIST Cat 5)"),
    ]
    milestones = [
        {
            "dim": int(d),
            "label": label,
            "classical_bits": float(0.292 * d),
            "quantum_bits": float(0.265 * d),
        }
        for d, label in milestone_defs
    ]

    return {
        "dims": dims,
        "classical_log2_ops": classical_log2_ops,
        "quantum_log2_ops": quantum_log2_ops,
        "milestones": milestones,
    }
