"""Act 2 Plotly & ipywidgets visualizations: 2D/3D Lattices, SVP, Babai CVP, LLL, and ML-KEM Scaling."""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
from IPython.display import HTML, display
from plotly.subplots import make_subplots

from src.math_engine.lattice_svp import (
    babai_cvp,
    compute_dimension_escalation,
    compute_hadamard_ratio,
    generate_lattice_points,
    get_preset_good_basis,
    lll_reduce_with_steps,
    scramble_basis,
    solve_exact_svp,
)
from src.visuals.theme import PALETTE, apply_quantum_dark_theme, render_plotly

_DEFAULT_CVP_TARGET = np.array([6.8, 5.1], dtype=np.float64)


def _parallelogram_xy(basis_2d: np.ndarray) -> tuple[list[float], list[float]]:
    """Returns closed 5-vertex polygon coordinates for a 2D row-basis fundamental domain."""
    b1 = np.asarray(basis_2d[0], dtype=np.float64)
    b2 = np.asarray(basis_2d[1], dtype=np.float64)
    pts = np.vstack([np.zeros(2), b1, b1 + b2, b2, np.zeros(2)])
    return pts[:, 0].tolist(), pts[:, 1].tolist()


def _parallelepiped_edges_3d(basis_3d: np.ndarray) -> tuple[list[float | None], list[float | None], list[float | None]]:
    """Returns None-separated 12 edge segments for a 3D row-basis fundamental parallelepiped."""
    b1, b2, b3 = [np.asarray(basis_3d[i], dtype=np.float64) for i in range(3)]
    corners = [
        np.zeros(3),
        b1,
        b2,
        b3,
        b1 + b2,
        b1 + b3,
        b2 + b3,
        b1 + b2 + b3,
    ]
    edge_pairs = [
        (0, 1), (0, 2), (0, 3),
        (1, 4), (1, 5),
        (2, 4), (2, 6),
        (3, 5), (3, 6),
        (4, 7), (5, 7), (6, 7),
    ]
    xs: list[float | None] = []
    ys: list[float | None] = []
    zs: list[float | None] = []
    for i, j in edge_pairs:
        xs.extend([float(corners[i][0]), float(corners[j][0]), None])
        ys.extend([float(corners[i][1]), float(corners[j][1]), None])
        zs.extend([float(corners[i][2]), float(corners[j][2]), None])
    return xs, ys, zs


def _vector_segments_3d(basis_3d: np.ndarray) -> tuple[list[float | None], list[float | None], list[float | None]]:
    """Returns None-separated line segments from origin to the 3 basis rows."""
    xs: list[float | None] = []
    ys: list[float | None] = []
    zs: list[float | None] = []
    for i in range(3):
        v = np.asarray(basis_3d[i], dtype=np.float64)
        xs.extend([0.0, float(v[0]), None])
        ys.extend([0.0, float(v[1]), None])
        zs.extend([0.0, float(v[2]), None])
    return xs, ys, zs


def build_2d_lattice_scrambler_figure(
    good_basis: np.ndarray | None = None,
    target: np.ndarray | None = None,
    max_scramble: int = 5,
) -> go.Figure:
    """
    2-panel interactive Plotly figure with native slider (s = 0..max_scramble):
    Left: 2D lattice points, invariant fundamental parallelogram, SVP lambda_1 circle,
          Good vs. Bad basis vectors, and Babai CVP rounding on target (default [6.8, 5.1]).
    Right: Live Hadamard orthogonality gauge + status annotation.
    """
    if good_basis is None:
        good_basis = get_preset_good_basis(2)
    else:
        good_basis = np.asarray(good_basis, dtype=np.int64)

    if target is None:
        target_vec = _DEFAULT_CVP_TARGET.copy()
    else:
        target_vec = np.asarray(target, dtype=np.float64)

    lat_data = generate_lattice_points(good_basis, coord_range=6)
    pts = lat_data["points"]
    svp = solve_exact_svp(good_basis, search_range=4)
    lam1 = float(svp["lambda_1"])
    shortest_v = np.asarray(svp["shortest_vector"], dtype=np.float64)

    theta_ring = np.linspace(0.0, 2.0 * np.pi, 97)
    ring_x = (lam1 * np.cos(theta_ring)).tolist()
    ring_y = (lam1 * np.sin(theta_ring)).tolist()

    # Reference Good-Basis CVP so true_closest_point is consistent across all scramble frames
    good_cvp = babai_cvp(good_basis, target_vec, reference_good_basis=good_basis)
    true_pt = np.asarray(good_cvp["true_closest_point"], dtype=np.float64)
    true_dist = float(good_cvp["true_distance"])

    levels = list(range(max_scramble + 1))
    snapshots: list[dict] = []
    for s in levels:
        sc = scramble_basis(good_basis, scramble_level=s)
        bad_b = np.asarray(sc["bad_basis"], dtype=np.float64)
        cvp = babai_cvp(bad_b, target_vec, reference_good_basis=good_basis)
        snapshots.append(
            {
                "s": s,
                "bad_basis": bad_b,
                "det": abs(float(sc["det_bad"])),
                "h_bad": float(sc["hadamard_bad"]),
                "h_good": float(sc["hadamard_good"]),
                "babai_pt": np.asarray(cvp["babai_point"], dtype=np.float64),
                "babai_dist": float(cvp["babai_distance"]),
                "succeeded": bool(cvp["succeeded"]),
            }
        )

    fig = make_subplots(
        rows=1,
        cols=2,
        column_widths=[0.68, 0.32],
        specs=[[{"type": "xy"}, {"type": "indicator"}]],
        subplot_titles=(
            "2D Lattice Geometry: Unimodular Skew vs. Babai CVP",
            "",
        ),
        horizontal_spacing=0.07,
    )

    # Static traces (0..4)
    fig.add_trace(
        go.Scatter(
            x=pts[:, 0].tolist(),
            y=pts[:, 1].tolist(),
            mode="markers",
            name="Lattice Points (Invariant)",
            marker={"size": 6, "color": "rgba(139, 146, 158, 0.42)"},
            showlegend=False,
            hovertemplate="Lattice (%{x:.1f}, %{y:.1f})<extra></extra>",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=ring_x,
            y=ring_y,
            mode="lines",
            name=f"SVP Sphere (λ₁ = {lam1:.2f})",
            line={"color": PALETTE["amber"], "width": 1.6, "dash": "dot"},
            showlegend=False,
            hoverinfo="skip",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=[0.0, float(shortest_v[0])],
            y=[0.0, float(shortest_v[1])],
            mode="lines+markers",
            name="Shortest Vector v₁",
            line={"color": PALETTE["amber"], "width": 2.5},
            marker={"size": [4, 9], "symbol": ["circle", "star"], "color": PALETTE["amber"]},
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=[float(target_vec[0])],
            y=[float(target_vec[1])],
            mode="markers",
            name=f"Target w ({target_vec[0]:.1f}, {target_vec[1]:.1f})",
            marker={"size": 12, "symbol": "diamond", "color": PALETTE["fuchsia"], "line": {"color": "#ffffff", "width": 1}},
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=[float(true_pt[0])],
            y=[float(true_pt[1])],
            mode="markers",
            name=f"True Closest ({true_pt[0]:.0f}, {true_pt[1]:.0f})",
            marker={"size": 12, "symbol": "circle-open", "color": PALETTE["emerald"], "line": {"width": 2.5}},
        ),
        row=1,
        col=1,
    )

    def _dynamic_traces(snap: dict) -> list[go.BaseTraceType]:
        b = snap["bad_basis"]
        px, py = _parallelogram_xy(b)
        is_good = snap["s"] == 0
        poly_fill = "rgba(91, 164, 245, 0.12)" if is_good else "rgba(229, 83, 75, 0.12)"
        poly_line = PALETTE["cyan"] if is_good else PALETTE["rose"]
        babai_color = PALETTE["emerald"] if snap["succeeded"] else PALETTE["rose"]
        babai_dash = "solid" if snap["succeeded"] else "dash"
        babai_pt = snap["babai_pt"]
        h_val = snap["h_bad"]
        gauge_color = (
            PALETTE["emerald"] if h_val >= 0.70 else (PALETTE["amber"] if h_val >= 0.25 else PALETTE["rose"])
        )

        return [
            go.Scatter(
                x=px,
                y=py,
                mode="lines",
                fill="toself",
                fillcolor=poly_fill,
                line={"color": poly_line, "width": 1.6},
                name=f"Fundamental Area = {snap['det']:.0f}",
                showlegend=False,
                xaxis="x",
                yaxis="y",
                hovertemplate=f"Invariant Area |det(B)| = {snap['det']:.0f}<extra></extra>",
            ),
            go.Scatter(
                x=[0.0, float(b[0, 0])],
                y=[0.0, float(b[0, 1])],
                mode="lines+markers",
                line={"color": PALETTE["cyan"], "width": 3.2},
                marker={"size": [4, 9], "color": PALETTE["cyan"]},
                name="Basis b₁",
                xaxis="x",
                yaxis="y",
            ),
            go.Scatter(
                x=[0.0, float(b[1, 0])],
                y=[0.0, float(b[1, 1])],
                mode="lines+markers",
                line={"color": PALETTE["violet"], "width": 3.2},
                marker={"size": [4, 9], "color": PALETTE["violet"]},
                name="Basis b₂",
                xaxis="x",
                yaxis="y",
            ),
            go.Scatter(
                x=[float(target_vec[0]), float(babai_pt[0])],
                y=[float(target_vec[1]), float(babai_pt[1])],
                mode="lines+markers",
                line={"color": babai_color, "width": 2.6, "dash": babai_dash},
                marker={"size": [6, 11], "symbol": ["circle", "x"], "color": babai_color},
                name="Babai CVP Guess",
                xaxis="x",
                yaxis="y",
                hovertemplate=(
                    f"Babai ({babai_pt[0]:.1f}, {babai_pt[1]:.1f})<br>"
                    f"Dist: {snap['babai_dist']:.2f} (True: {true_dist:.2f})<extra></extra>"
                ),
            ),
            go.Scatter(
                x=[float(target_vec[0]), float(true_pt[0])],
                y=[float(target_vec[1]), float(true_pt[1])],
                mode="lines",
                line={"color": PALETTE["emerald"], "width": 1.6, "dash": "dot"},
                name="True CVP Gap",
                showlegend=False,
                xaxis="x",
                yaxis="y",
                hoverinfo="skip",
            ),
            go.Indicator(
                mode="gauge+number",
                value=h_val,
                number={"valueformat": ".3f", "font": {"color": PALETTE["text"], "size": 32}},
                title={
                    "text": (
                        f"s = {snap['s']} | {'GOOD BASIS' if is_good else 'BAD BASIS'}<br>"
                        f"<span style='font-size:11px;color:{babai_color}'>"
                        f"Babai: {'SUCCEEDED' if snap['succeeded'] else 'FAILED'} "
                        f"({snap['babai_dist']:.2f} vs {true_dist:.2f})</span>"
                    ),
                    "font": {"size": 12, "color": PALETTE["text"]},
                },
                gauge={
                    "axis": {"range": [0.0, 1.0], "tickcolor": PALETTE["muted"]},
                    "bar": {"color": gauge_color},
                    "bgcolor": PALETTE["bg_panel"],
                    "borderwidth": 1,
                    "bordercolor": PALETTE["grid"],
                    "steps": [
                        {"range": [0.0, 0.25], "color": "rgba(229, 83, 75, 0.16)"},
                        {"range": [0.25, 0.70], "color": "rgba(224, 168, 59, 0.16)"},
                        {"range": [0.70, 1.0], "color": "rgba(63, 185, 80, 0.16)"},
                    ],
                    "threshold": {
                        "line": {"color": PALETTE["cyan"], "width": 2},
                        "value": snap["h_good"],
                    },
                },
                domain={"x": [0.70, 0.99], "y": [0.12, 0.76]},
            ),
        ]

    # Initial traces (start at s=0 so user sees Good Basis first, then scrubs to Bad Basis)
    init_dyn = _dynamic_traces(snapshots[0])
    for tr in init_dyn[:5]:
        fig.add_trace(tr, row=1, col=1)
    fig.add_trace(init_dyn[5], row=1, col=2)

    dyn_indices = [5, 6, 7, 8, 9, 10]
    frames = []
    slider_steps = []
    for snap in snapshots:
        s_str = str(snap["s"])
        frames.append(
            go.Frame(
                name=s_str,
                data=_dynamic_traces(snap),
                traces=dyn_indices,
            )
        )
        slider_steps.append(
            {
                "label": f"s={snap['s']}",
                "method": "animate",
                "args": [
                    [s_str],
                    {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                ],
            }
        )
    fig.frames = frames

    apply_quantum_dark_theme(
        fig,
        title="Act 2 — Unimodular Basis Scrambler: Invariant Area vs. Babai CVP Collapse",
        height=620,
    )
    fig.update_xaxes(range=[-16, 16], autorange=False, title_text="x₁", zeroline=True, row=1, col=1)
    fig.update_yaxes(range=[-16, 16], autorange=False, title_text="x₂", scaleanchor="x", scaleratio=1, zeroline=True, row=1, col=1)

    fig.update_layout(
        margin={"l": 64, "r": 36, "t": 122, "b": 190},
        legend={"orientation": "h", "y": -0.48, "x": 0.5, "xanchor": "center", "yanchor": "top"},
        updatemenus=[
            {
                "type": "buttons",
                "direction": "right",
                "active": -1,
                "x": 0.0,
                "y": -0.19,
                "xanchor": "left",
                "yanchor": "top",
                "bgcolor": PALETTE["bg_card"],
                "bordercolor": "rgba(255, 255, 255, 0.16)",
                "borderwidth": 1,
                "font": {"color": PALETTE["text"], "size": 11},
                "pad": {"r": 8, "t": 4},
                "buttons": [
                    {
                        "label": "▶ Scramble",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 650, "redraw": True},
                                "fromcurrent": True,
                                "transition": {"duration": 0},
                            },
                        ],
                    },
                    {
                        "label": "⏸ Pause",
                        "method": "animate",
                        "args": [
                            [None],
                            {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                        ],
                    },
                ],
            }
        ],
        sliders=[
            {
                "active": 0,
                "x": 0.26,
                "len": 0.74,
                "y": -0.18,
                "xanchor": "left",
                "yanchor": "top",
                "pad": {"t": 8, "b": 8},
                "ticklen": 4,
                "bgcolor": PALETTE["bg_panel"],
                "bordercolor": "rgba(255, 255, 255, 0.14)",
                "font": {"color": PALETTE["text"], "size": 11},
                "currentvalue": {"prefix": "Unimodular Scramble Level: ", "font": {"color": PALETTE["cyan"]}},
                "steps": slider_steps,
            }
        ],
    )
    return fig


def build_3d_svp_lattice_figure(scramble_level: int = 2) -> go.Figure:
    """
    Rotatable 3D Lattice (<= 343 points) with translucent 3D SVP lambda_1 sphere and
    updatemenus toggle between Good Basis, Unimodular Bad Basis, and Compare Both.
    All 3D frame/button transitions enforce redraw=True.
    """
    good_3d = get_preset_good_basis(3)
    sc_3d = scramble_basis(good_3d, scramble_level=scramble_level)
    bad_3d = np.asarray(sc_3d["bad_basis"], dtype=np.float64)

    lat_data = generate_lattice_points(good_3d, coord_range=3)
    pts = np.asarray(lat_data["points"], dtype=np.float64)
    if len(pts) > 343:
        pts = pts[:343]

    svp_3d = solve_exact_svp(good_3d, search_range=3)
    lam1 = float(svp_3d["lambda_1"])
    shortest_v = np.asarray(svp_3d["shortest_vector"], dtype=np.float64)

    # Translucent 3D SVP sphere mesh
    u = np.linspace(0.0, 2.0 * np.pi, 26)
    v = np.linspace(0.0, np.pi, 18)
    sx = lam1 * np.outer(np.cos(u), np.sin(v))
    sy = lam1 * np.outer(np.sin(u), np.sin(v))
    sz = lam1 * np.outer(np.ones_like(u), np.cos(v))

    gx, gy, gz = _vector_segments_3d(good_3d)
    gpx, gpy, gpz = _parallelepiped_edges_3d(good_3d)
    bx, by, bz = _vector_segments_3d(bad_3d)
    bpx, bpy, bpz = _parallelepiped_edges_3d(bad_3d)

    # Empty segments for hidden state in frames
    empty_xyz = ([], [], [])

    def _mode_traces(show_good: bool, show_bad: bool) -> list[go.BaseTraceType]:
        g_vec = (gx, gy, gz) if show_good else empty_xyz
        g_box = (gpx, gpy, gpz) if show_good else empty_xyz
        b_vec = (bx, by, bz) if show_bad else empty_xyz
        b_box = (bpx, bpy, bpz) if show_bad else empty_xyz
        return [
            go.Scatter3d(
                x=g_vec[0],
                y=g_vec[1],
                z=g_vec[2],
                mode="lines",
                line={"color": PALETTE["cyan"], "width": 6},
                name=f"Good Basis (H={sc_3d['hadamard_good']:.2f})",
                visible=show_good,
            ),
            go.Scatter3d(
                x=g_box[0],
                y=g_box[1],
                z=g_box[2],
                mode="lines",
                line={"color": "rgba(91, 164, 245, 0.45)", "width": 2},
                name="Good Cell",
                visible=show_good,
            ),
            go.Scatter3d(
                x=b_vec[0],
                y=b_vec[1],
                z=b_vec[2],
                mode="lines",
                line={"color": PALETTE["rose"], "width": 6},
                name=f"Bad Basis s={scramble_level} (H={sc_3d['hadamard_bad']:.2f})",
                visible=show_bad,
            ),
            go.Scatter3d(
                x=b_box[0],
                y=b_box[1],
                z=b_box[2],
                mode="lines",
                line={"color": "rgba(229, 83, 75, 0.42)", "width": 2, "dash": "dash"},
                name="Bad Cell (Same Volume)",
                visible=show_bad,
            ),
        ]

    fig = go.Figure()
    # Static traces 0..2
    fig.add_trace(
        go.Scatter3d(
            x=pts[:, 0].tolist(),
            y=pts[:, 1].tolist(),
            z=pts[:, 2].tolist(),
            mode="markers",
            name=f"3D Lattice ({len(pts)} pts ≤ 343)",
            marker={"size": 4.0, "color": PALETTE["muted"], "opacity": 0.72},
            hovertemplate="v = (%{x:.1f}, %{y:.1f}, %{z:.1f})<extra></extra>",
        )
    )
    fig.add_trace(
        go.Surface(
            x=sx,
            y=sy,
            z=sz,
            opacity=0.18,
            showscale=False,
            colorscale=[[0.0, PALETTE["amber"]], [1.0, PALETTE["violet"]]],
            name=f"SVP Sphere (λ₁ = {lam1:.2f})",
            hoverinfo="skip",
        )
    )
    fig.add_trace(
        go.Scatter3d(
            x=[0.0, float(shortest_v[0])],
            y=[0.0, float(shortest_v[1])],
            z=[0.0, float(shortest_v[2])],
            mode="lines+markers",
            line={"color": PALETTE["amber"], "width": 7},
            marker={"size": [4, 7], "color": PALETTE["amber"]},
            name=f"Shortest Vector λ₁ = {lam1:.2f}",
        )
    )

    # Dynamic traces 3..6 (default: Good Basis)
    for tr in _mode_traces(show_good=True, show_bad=False):
        fig.add_trace(tr)

    dyn_indices = [3, 4, 5, 6]
    modes = [
        ("good", "Good Basis", True, False),
        ("bad", f"Bad Basis (s={scramble_level})", False, True),
        ("both", "Compare Both", True, True),
    ]
    fig.frames = [
        go.Frame(name=key, data=_mode_traces(sg, sb), traces=dyn_indices)
        for key, _lbl, sg, sb in modes
    ]

    buttons = [
        {
            "label": lbl,
            "method": "animate",
            "args": [
                [key],
                {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
            ],
        }
        for key, lbl, _sg, _sb in modes
    ]

    apply_quantum_dark_theme(
        fig,
        title=f"Act 2 — Rotatable 3D Lattice & SVP Sphere (det = {abs(sc_3d['det_good']):.0f}, ≤ 343 pts)",
        height=600,
    )
    fig.update_layout(
        margin={"l": 16, "r": 16, "t": 102, "b": 34},
        legend={"x": 0.99, "y": 0.98, "xanchor": "right", "yanchor": "top"},
        scene={
            "domain": {"x": [0.0, 0.98], "y": [0.06, 0.92]},
            "aspectmode": "data",
            "xaxis_title": "x₁",
            "yaxis_title": "x₂",
            "zaxis_title": "x₃",
            "camera": {
                "eye": {"x": 1.35, "y": 1.35, "z": 0.95},
                "center": {"x": 0.0, "y": 0.0, "z": -0.02},
            },
        },
        updatemenus=[
            {
                "type": "buttons",
                "direction": "right",
                "active": -1,
                "x": 0.02,
                "y": 1.01,
                "xanchor": "left",
                "yanchor": "bottom",
                "bgcolor": PALETTE["bg_card"],
                "bordercolor": "rgba(255, 255, 255, 0.16)",
                "borderwidth": 1,
                "font": {"color": PALETTE["text"], "size": 11},
                "pad": {"r": 8, "t": 4},
                "buttons": buttons,
            }
        ],
    )
    return fig


def build_lll_steps_figure(lll_result: dict) -> go.Figure:
    """
    2-panel step-slider figure scrubbing LLL Size-Reduction & Lovasz-Swap snapshots:
    Left: 2D lattice + basis vectors + fundamental parallelogram un-skewing.
    Right: Rising Hadamard orthogonality ratio across steps.
    """
    steps = lll_result.get("steps", [])
    if not steps:
        raise ValueError("lll_result['steps'] must contain at least one snapshot.")

    reduced_basis = np.asarray(lll_result["reduced_basis"], dtype=np.int64)
    dim = reduced_basis.shape[0]
    lat_pts = generate_lattice_points(reduced_basis[:2, :2] if dim > 2 else reduced_basis, coord_range=5)["points"]

    step_indices = [int(st["step_idx"]) for st in steps]
    h_curve = [float(st["hadamard_ratio"]) for st in steps]

    fig = make_subplots(
        rows=1,
        cols=2,
        column_widths=[0.60, 0.40],
        subplot_titles=(
            "LLL Reduction: Un-skewing Bad Basis Vectors",
            "Hadamard Ratio Recovery H(B) → 1",
        ),
        horizontal_spacing=0.09,
    )

    # Static traces 0..2
    fig.add_trace(
        go.Scatter(
            x=lat_pts[:, 0].tolist(),
            y=lat_pts[:, 1].tolist(),
            mode="markers",
            name="Lattice Points",
            marker={"size": 5, "color": "rgba(139, 146, 158, 0.40)"},
            showlegend=False,
            hoverinfo="skip",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=step_indices,
            y=h_curve,
            mode="lines+markers",
            name="Hadamard Ratio Trajectory",
            line={"color": PALETTE["violet"], "width": 2.4},
            marker={"size": 6, "color": PALETTE["violet"]},
        ),
        row=1,
        col=2,
    )
    fig.add_trace(
        go.Scatter(
            x=[step_indices[0], step_indices[-1] if len(step_indices) > 1 else step_indices[0] + 1],
            y=[float(lll_result["hadamard_final"]), float(lll_result["hadamard_final"])],
            mode="lines",
            name=f"Final H = {lll_result['hadamard_final']:.3f}",
            line={"color": PALETTE["emerald"], "width": 1.5, "dash": "dot"},
        ),
        row=1,
        col=2,
    )

    def _step_dynamic(st: dict) -> list[go.BaseTraceType]:
        b = np.asarray(st["basis"], dtype=np.float64)
        b2d = b[:2, :2] if b.shape[0] > 2 else b
        px, py = _parallelogram_xy(b2d)
        h_val = float(st["hadamard_ratio"])
        v_color = PALETTE["emerald"] if h_val >= 0.70 else (PALETTE["amber"] if h_val >= 0.30 else PALETTE["rose"])
        fill_col = "rgba(63, 185, 80, 0.13)" if h_val >= 0.70 else "rgba(229, 83, 75, 0.12)"
        return [
            go.Scatter(
                x=px,
                y=py,
                mode="lines",
                fill="toself",
                fillcolor=fill_col,
                line={"color": v_color, "width": 1.6},
                name=f"Step {st['step_idx']}: {st['action']}",
                showlegend=False,
                xaxis="x",
                yaxis="y",
            ),
            go.Scatter(
                x=[0.0, float(b2d[0, 0])],
                y=[0.0, float(b2d[0, 1])],
                mode="lines+markers",
                line={"color": PALETTE["cyan"], "width": 3.2},
                marker={"size": [4, 9], "color": PALETTE["cyan"]},
                name="b₁",
                xaxis="x",
                yaxis="y",
            ),
            go.Scatter(
                x=[0.0, float(b2d[1, 0])],
                y=[0.0, float(b2d[1, 1])],
                mode="lines+markers",
                line={"color": PALETTE["amber"], "width": 3.2},
                marker={"size": [4, 9], "color": PALETTE["amber"]},
                name="b₂",
                xaxis="x",
                yaxis="y",
            ),
            go.Scatter(
                x=[int(st["step_idx"])],
                y=[h_val],
                mode="markers+text",
                text=[f"H={h_val:.2f}<br>{st['action']}"],
                textposition="top center",
                textfont={"color": PALETTE["text"], "size": 10},
                marker={"size": 13, "color": v_color, "line": {"color": "#ffffff", "width": 1.5}},
                name="Active Step",
                showlegend=False,
                xaxis="x2",
                yaxis="y2",
            ),
        ]

    init_dyn = _step_dynamic(steps[0])
    for tr in init_dyn[:3]:
        fig.add_trace(tr, row=1, col=1)
    fig.add_trace(init_dyn[3], row=1, col=2)

    dyn_indices = [3, 4, 5, 6]
    frames = []
    slider_steps = []
    for st in steps:
        key = str(st["step_idx"])
        frames.append(go.Frame(name=key, data=_step_dynamic(st), traces=dyn_indices))
        slider_steps.append(
            {
                "label": f"#{key}",
                "method": "animate",
                "args": [
                    [key],
                    {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                ],
            }
        )
    fig.frames = frames

    apply_quantum_dark_theme(
        fig,
        title=f"Act 2 — LLL Basis Reduction Walkthrough (H: {lll_result['hadamard_initial']:.3f} → {lll_result['hadamard_final']:.3f})",
        height=620,
    )
    fig.update_xaxes(range=[-18, 18], autorange=False, title_text="x₁", row=1, col=1)
    fig.update_yaxes(range=[-18, 18], autorange=False, title_text="x₂", scaleanchor="x", scaleratio=1, row=1, col=1)
    fig.update_xaxes(title_text="LLL Step", dtick=1, row=1, col=2)
    fig.update_yaxes(range=[0.0, 1.08], autorange=False, title_text="Hadamard Ratio", row=1, col=2)

    fig.update_layout(
        margin={"l": 64, "r": 36, "t": 122, "b": 190},
        legend={"orientation": "h", "y": -0.48, "x": 0.5, "xanchor": "center", "yanchor": "top"},
        updatemenus=[
            {
                "type": "buttons",
                "direction": "right",
                "active": -1,
                "x": 0.0,
                "y": -0.19,
                "xanchor": "left",
                "yanchor": "top",
                "bgcolor": PALETTE["bg_card"],
                "bordercolor": "rgba(255, 255, 255, 0.16)",
                "borderwidth": 1,
                "font": {"color": PALETTE["text"], "size": 11},
                "pad": {"r": 8, "t": 4},
                "buttons": [
                    {
                        "label": "▶ Run LLL",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 650, "redraw": True},
                                "fromcurrent": True,
                                "transition": {"duration": 0},
                            },
                        ],
                    },
                    {
                        "label": "⏸ Pause",
                        "method": "animate",
                        "args": [
                            [None],
                            {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                        ],
                    },
                ],
            }
        ],
        sliders=[
            {
                "active": 0,
                "x": 0.26,
                "len": 0.74,
                "y": -0.18,
                "xanchor": "left",
                "yanchor": "top",
                "pad": {"t": 8, "b": 8},
                "ticklen": 4,
                "bgcolor": PALETTE["bg_panel"],
                "bordercolor": "rgba(255, 255, 255, 0.14)",
                "font": {"color": PALETTE["text"], "size": 11},
                "currentvalue": {"prefix": "LLL Snapshot: ", "font": {"color": PALETTE["cyan"]}},
                "steps": slider_steps,
            }
        ],
    )
    return fig


def build_dimension_escalation_figure(esc_data: dict) -> go.Figure:
    """
    Log-scale SVP attack hardness (2^ops) across lattice dimensions d = 2..1024,
    contrasting breakable 2D/3D visuals against NIST FIPS 203 ML-KEM-768 (d = 768).
    """
    dims = np.asarray(esc_data["dims"], dtype=np.int64)
    classical_ops = np.asarray(esc_data["classical_log2_ops"], dtype=np.float64)
    quantum_ops = np.asarray(esc_data["quantum_log2_ops"], dtype=np.float64)
    milestones = esc_data.get("milestones", [])

    fig = go.Figure()

    # Shaded quantum-safe band above 128-bit security
    fig.add_hrect(
        y0=128.0,
        y1=max(float(classical_ops.max()), 320.0),
        fillcolor="rgba(63, 185, 80, 0.07)",
        line_width=0,
        annotation_text="Quantum-Safe Zone (≥ 2¹²⁸ Ops)",
        annotation_position="top left",
        annotation_font={"color": PALETTE["emerald"], "size": 11},
    )

    fig.add_trace(
        go.Scatter(
            x=dims.tolist(),
            y=classical_ops.tolist(),
            mode="lines+markers",
            name="Classical Sieve (≈ 2^(0.292·d))",
            line={"color": PALETTE["amber"], "width": 3},
            marker={"size": 6, "color": PALETTE["amber"]},
            hovertemplate="d = %{x}<br>Classical: 2^%{y:.1f} ops<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=dims.tolist(),
            y=quantum_ops.tolist(),
            mode="lines+markers",
            name="Quantum Sieve (≈ 2^(0.265·d))",
            line={"color": PALETTE["cyan"], "width": 3},
            marker={"size": 6, "color": PALETTE["cyan"]},
            hovertemplate="d = %{x}<br>Quantum: 2^%{y:.1f} ops<extra></extra>",
        )
    )

    fig.add_hline(
        y=128.0,
        line_dash="dash",
        line_color=PALETTE["emerald"],
        annotation_text="128-bit Security Floor",
        annotation_position="bottom right",
        annotation_font={"color": PALETTE["emerald"], "size": 11},
    )

    if milestones:
        m_dims = [int(m["dim"]) for m in milestones]
        m_qbits = [float(m["quantum_bits"]) for m in milestones]
        m_labels = [str(m["label"]) for m in milestones]
        m_colors = [
            PALETTE["rose"] if d <= 64 else (PALETTE["violet"] if d == 768 else PALETTE["cyan"])
            for d in m_dims
        ]
        m_pos = [
            "top right" if d == 2 else ("bottom right" if d in {3, 512} else ("top left" if d == 768 else "bottom left"))
            for d in m_dims
        ]
        fig.add_trace(
            go.Scatter(
                x=m_dims,
                y=m_qbits,
                mode="markers+text",
                text=m_labels,
                textposition=m_pos,
                textfont={"color": PALETTE["text"], "size": 11},
                marker={"size": 11, "color": m_colors, "symbol": "diamond", "line": {"color": "#ffffff", "width": 1}},
                name="Key Milestones",
                hovertemplate="%{text}<br>d = %{x}, Quantum ≈ 2^%{y:.1f} ops<extra></extra>",
            )
        )

    apply_quantum_dark_theme(
        fig,
        title="Act 2 — Why 2D/3D Toy Lattices Break vs. ML-KEM-768 (d = 768, ~2²⁰³ Quantum Ops)",
        height=540,
    )
    fig.update_layout(
        margin={"l": 68, "r": 40, "t": 96, "b": 84},
        legend={"orientation": "h", "y": -0.20, "x": 0.5, "xanchor": "center", "yanchor": "top"},
    )
    fig.update_xaxes(title_text="Lattice Dimension (d)", range=[-30, int(dims.max()) + 60])
    fig.update_yaxes(title_text="Attack Complexity (log₂ Operations)", range=[-18, max(float(classical_ops.max()), 310.0) + 18])
    return fig


def build_act2_live_widget():
    """
    Live-kernel ipywidgets companion (continuous_update=False + widgets.Output()):
    Lets learners test custom 2D CVP targets (w_x, w_y) and scramble levels s = 0..5.
    """
    import ipywidgets as widgets

    good_b = get_preset_good_basis(2)

    wx_slider = widgets.FloatSlider(
        value=6.8,
        min=-14.0,
        max=14.0,
        step=0.1,
        description="Target wₓ:",
        continuous_update=False,
        readout_format=".1f",
    )
    wy_slider = widgets.FloatSlider(
        value=5.1,
        min=-14.0,
        max=14.0,
        step=0.1,
        description="Target wᵧ:",
        continuous_update=False,
        readout_format=".1f",
    )
    scramble_slider = widgets.IntSlider(
        value=3,
        min=0,
        max=5,
        step=1,
        description="Scramble s:",
        continuous_update=False,
    )
    out = widgets.Output()

    def _refresh(_change=None):
        target = np.array([float(wx_slider.value), float(wy_slider.value)], dtype=np.float64)
        s = int(scramble_slider.value)
        sc = scramble_basis(good_b, scramble_level=s)
        good_cvp = babai_cvp(good_b, target, reference_good_basis=good_b)
        bad_cvp = babai_cvp(sc["bad_basis"], target, reference_good_basis=good_b)

        bad_badge_col = PALETTE["emerald"] if bad_cvp["succeeded"] else PALETTE["rose"]
        bad_badge = "SUCCEEDED" if bad_cvp["succeeded"] else "FAILED"
        card_html = f"""
        <div style="background:{PALETTE['bg_card']};border:1px solid {PALETTE['grid']};
                    border-radius:10px;padding:12px 16px;margin-bottom:8px;
                    font-family:Inter,system-ui,sans-serif;color:{PALETTE['text']};">
          <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;">
            <div>
              <strong style="color:{PALETTE['cyan']};">Good Basis (H = {sc['hadamard_good']:.3f})</strong><br/>
              Babai Point: <code>({good_cvp['babai_point'][0]:.0f}, {good_cvp['babai_point'][1]:.0f})</code>
              · Dist: <b>{good_cvp['babai_distance']:.3f}</b>
              · <span style="color:{PALETTE['emerald']};font-weight:700;">{'SUCCEEDED' if good_cvp['succeeded'] else 'NEAR'}</span>
            </div>
            <div>
              <strong style="color:{PALETTE['rose']};">Bad Basis s={s} (H = {sc['hadamard_bad']:.3f})</strong><br/>
              Babai Point: <code>({bad_cvp['babai_point'][0]:.0f}, {bad_cvp['babai_point'][1]:.0f})</code>
              · Dist: <b>{bad_cvp['babai_distance']:.3f}</b> (True: {bad_cvp['true_distance']:.3f})
              · <span style="color:{bad_badge_col};font-weight:700;">{bad_badge}</span>
            </div>
          </div>
        </div>
        """
        fig = build_2d_lattice_scrambler_figure(good_basis=good_b, target=target, max_scramble=5)
        with out:
            out.clear_output(wait=True)
            display(HTML(card_html))
            display(render_plotly(fig))

    wx_slider.observe(_refresh, names="value")
    wy_slider.observe(_refresh, names="value")
    scramble_slider.observe(_refresh, names="value")
    _refresh()

    controls = widgets.HBox([wx_slider, wy_slider, scramble_slider])
    return widgets.VBox([controls, out])
