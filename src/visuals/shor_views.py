"""Act 0 & Act 1 visualizations: 3D Qiskit Bloch Sphere, Shor Complex Phase Wheel, and Live Quantum Lab."""

from __future__ import annotations

import html as html_lib

import ipywidgets as widgets
import numpy as np
import plotly.graph_objects as go
from IPython.display import HTML, display
from plotly.subplots import make_subplots

from src.math_engine.shor_qft import (
    compute_phase_wheel,
    factor_via_continued_fractions,
    precompute_bloch_sweep,
    run_shor_qft_spectrum,
    simulate_bloch_qubit,
    simulate_shor_shots,
)
from src.visuals.theme import PALETTE, apply_quantum_dark_theme, render_plotly


def build_bloch_sphere_figure(bloch_sweep: dict) -> go.Figure:
    """
    Act 0 beginner visual: Rotatable 3D Plotly Bloch Sphere (H -> RZ(phi)) paired with
    live readout interference probability bars (P(0), P(1)) scrubbed via phi in [0, 2*pi].
    All 3D frame transitions enforce redraw=True.
    """
    phis = np.asarray(bloch_sweep["phis"], dtype=np.float64)
    bloch_xyz = np.asarray(bloch_sweep["bloch_xyz"], dtype=np.float64)
    interf_probs = np.asarray(bloch_sweep["interf_probs"], dtype=np.float64)
    used_qiskit = bool(bloch_sweep.get("used_qiskit", True))

    if len(phis) == 0:
        raise ValueError("bloch_sweep['phis'] must be non-empty.")

    fig = make_subplots(
        rows=1,
        cols=2,
        column_widths=[0.62, 0.38],
        specs=[[{"type": "scene"}, {"type": "xy"}]],
        subplot_titles=(
            "3D Qiskit Bloch Sphere: Superposition & Phase φ",
            "Wave Interference After Readout Hadamard (H–RZ(φ)–H)",
        ),
        horizontal_spacing=0.06,
    )

    # Translucent Bloch sphere surface (trace 0)
    u = np.linspace(0.0, 2.0 * np.pi, 28)
    v = np.linspace(0.0, np.pi, 18)
    sx = np.outer(np.cos(u), np.sin(v))
    sy = np.outer(np.sin(u), np.sin(v))
    sz = np.outer(np.ones_like(u), np.cos(v))
    fig.add_trace(
        go.Surface(
            x=sx,
            y=sy,
            z=sz,
            opacity=0.09,
            showscale=False,
            colorscale=[[0.0, PALETTE["cyan"]], [1.0, PALETTE["violet"]]],
            name="Bloch Sphere",
            hoverinfo="skip",
            showlegend=False,
        ),
        row=1,
        col=1,
    )

    # Wireframe latitude/longitude rings (trace 1)
    t_ring = np.linspace(0.0, 2.0 * np.pi, 73)
    wx: list[float | None] = []
    wy: list[float | None] = []
    wz: list[float | None] = []
    # Equator, XZ meridian, YZ meridian
    for rx, ry, rz in [
        (np.cos(t_ring), np.sin(t_ring), np.zeros_like(t_ring)),
        (np.cos(t_ring), np.zeros_like(t_ring), np.sin(t_ring)),
        (np.zeros_like(t_ring), np.cos(t_ring), np.sin(t_ring)),
    ]:
        wx.extend(rx.tolist() + [None])
        wy.extend(ry.tolist() + [None])
        wz.extend(rz.tolist() + [None])
    fig.add_trace(
        go.Scatter3d(
            x=wx,
            y=wy,
            z=wz,
            mode="lines",
            line={"color": "rgba(255, 255, 255, 0.14)", "width": 1.3},
            name="Bloch Wireframe",
            hoverinfo="skip",
            showlegend=False,
        ),
        row=1,
        col=1,
    )

    # X/Y/Z axes (trace 2)
    fig.add_trace(
        go.Scatter3d(
            x=[-1.2, 1.2, None, 0.0, 0.0, None, 0.0, 0.0],
            y=[0.0, 0.0, None, -1.2, 1.2, None, 0.0, 0.0],
            z=[0.0, 0.0, None, 0.0, 0.0, None, -1.2, 1.2],
            mode="lines",
            line={"color": "rgba(255, 255, 255, 0.24)", "width": 2.0},
            name="Axes",
            hoverinfo="skip",
            showlegend=False,
        ),
        row=1,
        col=1,
    )

    # Basis markers |0>, |1>, |+>, |->, |+i> (trace 3)
    fig.add_trace(
        go.Scatter3d(
            x=[0.0, 0.0, 1.0, -1.0, 0.0],
            y=[0.0, 0.0, 0.0, 0.0, 1.0],
            z=[1.0, -1.0, 0.0, 0.0, 0.0],
            mode="markers+text",
            text=["|0⟩", "|1⟩", "|+⟩", "|−⟩", "|+i⟩"],
            textposition=["top center", "bottom center", "bottom right", "middle left", "middle right"],
            textfont={"color": PALETTE["text"], "size": 12},
            marker={
                "size": 5,
                "color": [PALETTE["cyan"], PALETTE["violet"], PALETTE["emerald"], PALETTE["rose"], PALETTE["amber"]],
            },
            name="Cardinal States",
            hovertemplate="%{text} (%{x:.1f}, %{y:.1f}, %{z:.1f})<extra></extra>",
        ),
        row=1,
        col=1,
    )

    # Phase sweep trajectory trail (trace 4)
    fig.add_trace(
        go.Scatter3d(
            x=bloch_xyz[:, 0].tolist(),
            y=bloch_xyz[:, 1].tolist(),
            z=bloch_xyz[:, 2].tolist(),
            mode="lines",
            line={"color": "rgba(91, 164, 245, 0.50)", "width": 3.0},
            name="Phase Trail",
            hoverinfo="skip",
            showlegend=False,
        ),
        row=1,
        col=1,
    )

    # Reference 50/50 line on interference subplot (explicit shape/annotation for cross-version Plotly 3D+2D compatibility)
    fig.add_shape(
        type="line",
        x0=0,
        x1=1,
        xref="x domain",
        y0=0.5,
        y1=0.5,
        yref="y",
        line={"color": PALETTE["muted"], "dash": "dot", "width": 1.5},
    )
    fig.add_annotation(
        x=1,
        xref="x domain",
        xanchor="right",
        y=0.5,
        yref="y",
        yanchor="bottom",
        text="50% Superposition Baseline",
        showarrow=False,
        font={"color": PALETTE["muted"], "size": 10},
    )

    def _dynamic_traces(idx: int) -> list[go.BaseTraceType]:
        xyz = bloch_xyz[idx]
        p0, p1 = float(interf_probs[idx, 0]), float(interf_probs[idx, 1])
        phi = float(phis[idx])
        vec_color = PALETTE["cyan"] if p0 >= p1 else PALETTE["violet"]
        return [
            go.Scatter3d(
                x=[0.0, float(xyz[0])],
                y=[0.0, float(xyz[1])],
                z=[0.0, float(xyz[2])],
                mode="lines+markers",
                line={"color": vec_color, "width": 9},
                marker={"size": [4, 11], "color": [PALETTE["text"], PALETTE["amber"]]},
                name="Qubit State |ψ(φ)⟩",
                scene="scene",
                hovertemplate=(
                    f"φ = {phi:.2f} rad ({np.degrees(phi):.0f}°)<br>"
                    f"Bloch = ({xyz[0]:.2f}, {xyz[1]:.2f}, {xyz[2]:.2f})<extra></extra>"
                ),
            ),
            go.Bar(
                x=["|0⟩ Constructive", "|1⟩ Destructive"],
                y=[p0, p1],
                text=[f"{p0 * 100:.1f}%", f"{p1 * 100:.1f}%"],
                textposition="outside",
                textfont={"color": PALETTE["text"], "size": 12},
                marker={"color": [PALETTE["cyan"], PALETTE["violet"]], "line": {"color": "#ffffff", "width": 0.6}},
                name="Interference Readout",
                showlegend=False,
                xaxis="x",
                yaxis="y",
                hovertemplate="%{x}: %{y:.4f}<extra></extra>",
            ),
        ]

    init_dyn = _dynamic_traces(0)
    fig.add_trace(init_dyn[0], row=1, col=1)
    fig.add_trace(init_dyn[1], row=1, col=2)

    engine_tag = "Core Qiskit Statevector" if used_qiskit else "NumPy Statevector"
    apply_quantum_dark_theme(
        fig,
        title=f"Act 0 — 30-Second Quantum Primer: Superposition & Phase Interference ({engine_tag})",
        height=620,
    )
    fig.update_yaxes(title_text="Measurement Probability", range=[0.0, 1.16], row=1, col=2)
    fig.update_layout(
        scene={
            "aspectmode": "cube",
            "xaxis": {"range": [-1.25, 1.25], "title": "X (|±⟩)"},
            "yaxis": {"range": [-1.25, 1.25], "title": "Y (|±i⟩)"},
            "zaxis": {"range": [-1.25, 1.25], "title": "Z (|0⟩/|1⟩)"},
            "camera": {"eye": {"x": 1.15, "y": 1.10, "z": 0.76}},
        },
        margin={"l": 56, "r": 36, "t": 128, "b": 190},
        legend={"orientation": "h", "y": -0.48, "x": 0.5, "xanchor": "center", "yanchor": "top"},
    )

    base_annotations = list(fig.layout.annotations)

    def _status_annotation(idx: int) -> dict:
        phi = float(phis[idx])
        deg = float(np.degrees(phi))
        p0, p1 = float(interf_probs[idx, 0]), float(interf_probs[idx, 1])
        if p0 >= 0.85:
            msg, col = "CONSTRUCTIVE INTERFERENCE → Collapse to |0⟩", PALETTE["cyan"]
        elif p1 >= 0.85:
            msg, col = "PHASE FLIP (π) → Interference Steers Collapse to |1⟩", PALETTE["violet"]
        else:
            msg, col = "PARTIAL PHASE → Balanced Quantum Interference", PALETTE["amber"]
        return {
            "x": 0.5,
            "y": 1.08,
            "xref": "paper",
            "yref": "paper",
            "xanchor": "center",
            "yanchor": "bottom",
            "showarrow": False,
            "bgcolor": PALETTE["bg_card"],
            "bordercolor": col,
            "borderwidth": 1,
            "borderpad": 6,
            "font": {"color": PALETTE["text"], "size": 11},
            "text": f"<b style='color:{col}'>{msg}</b>  |  φ = {phi:.2f} rad ({deg:.0f}°)  ·  P(0)={p0*100:.0f}% / P(1)={p1*100:.0f}%",
        }

    dyn_indices = [5, 6]
    frames = []
    slider_steps = []
    for idx, phi in enumerate(phis):
        deg = int(round(np.degrees(float(phi))))
        key = str(idx)
        frames.append(
            go.Frame(
                name=key,
                data=_dynamic_traces(idx),
                traces=dyn_indices,
                layout=go.Layout(annotations=base_annotations + [_status_annotation(idx)]),
            )
        )
        slider_steps.append(
            {
                "label": f"{deg}°",
                "method": "animate",
                "args": [
                    [key],
                    {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                ],
            }
        )

    fig.frames = frames
    fig.update_layout(
        annotations=base_annotations + [_status_annotation(0)],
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
                        "label": "▶ Spin Phase",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 140, "redraw": True},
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
                "currentvalue": {"prefix": "Phase Angle φ = ", "font": {"color": PALETTE["cyan"]}},
                "steps": slider_steps,
            }
        ],
    )
    return fig


def build_shor_phase_wheel_figure(
    shor_result: dict,
    phase_wheel: dict,
    k_step: int = 4,
) -> go.Figure:
    """
    Act 1 synchronized 3-panel visual:
    Top-Left: Modular exponentiation f(x) = a^x mod N highlighting collapsed_xs.
    Bottom-Left: Qiskit QFT probability spectrum |psi(k)|^2 with moving cursor.
    Right (rowspan 2): Unit-Circle Complex Phase Wheel showing phasors + resultant vector,
                       with native k slider + 1-click Constructive Peak vs. Destructive buttons.
    """
    N = int(shor_result["N"])
    a = int(shor_result["a"])
    M = int(shor_result["M"])
    n_count = int(shor_result["n_count"])
    true_r = int(shor_result["true_r"])
    target_y = int(shor_result["target_y"])

    x_vals = np.asarray(shor_result["x_vals"], dtype=np.int64)
    f_x = np.asarray(shor_result["f_x"], dtype=np.int64)
    collapsed_xs = np.asarray(shor_result["collapsed_xs"], dtype=np.int64)
    qft_probs = np.asarray(shor_result["qft_probs"], dtype=np.float64)
    peak_ks = np.asarray(shor_result["peak_ks"], dtype=np.int64)

    k_values = np.asarray(phase_wheel["k_values"], dtype=np.int64)
    phasors = np.asarray(phase_wheel["phasors"], dtype=np.complex128)
    mean_resultant = np.asarray(phase_wheel["mean_resultant"], dtype=np.complex128)
    alignment_score = np.asarray(phase_wheel["alignment_score"], dtype=np.float64)

    k_to_idx = {int(k): i for i, k in enumerate(k_values)}
    step = max(1, int(k_step))
    chosen_indices = set(range(0, len(k_values), step))
    for pk in peak_ks:
        if int(pk) in k_to_idx:
            chosen_indices.add(k_to_idx[int(pk)])

    # Ensure a true destructive cancellation k != 0 is included
    nonzero_mask = k_values != 0
    if np.any(nonzero_mask):
        cand_indices = np.where(nonzero_mask)[0]
        dest_idx = int(cand_indices[int(np.argmin(alignment_score[cand_indices]))])
    else:
        dest_idx = 0
    chosen_indices.add(dest_idx)

    # Pick first nonzero constructive peak if available, else peak_ks[0]
    nonzero_peaks = [int(k) for k in peak_ks if int(k) != 0 and int(k) in k_to_idx]
    if nonzero_peaks:
        peak_k = nonzero_peaks[0]
        peak_idx = k_to_idx[peak_k]
    elif len(peak_ks) > 0 and int(peak_ks[0]) in k_to_idx:
        peak_k = int(peak_ks[0])
        peak_idx = k_to_idx[peak_k]
    else:
        peak_idx = int(np.argmax(alignment_score))
        peak_k = int(k_values[peak_idx])

    dest_k = int(k_values[dest_idx])
    ordered_indices = sorted(chosen_indices)
    init_pos = ordered_indices.index(peak_idx) if peak_idx in ordered_indices else 0

    fig = make_subplots(
        rows=2,
        cols=2,
        column_widths=[0.52, 0.48],
        specs=[[{"type": "xy"}, {"type": "xy", "rowspan": 2}], [{"type": "xy"}, None]],
        subplot_titles=(
            f"Modular Wave: f(x) = {a}ˣ mod {N} (Period r = {true_r}, Collapsed y = {target_y})",
            "Complex Unit-Circle Phase Wheel (e^(2πi·x·k/M))",
            f"{n_count}-Qubit Qiskit QFT Spectrum |ψ(k)|²",
        ),
        vertical_spacing=0.22,
        horizontal_spacing=0.09,
    )

    # Top-Left: f(x) window (first 40 points for legibility)
    show_n = min(40, len(x_vals))
    fig.add_trace(
        go.Scatter(
            x=x_vals[:show_n].tolist(),
            y=f_x[:show_n].tolist(),
            mode="lines+markers",
            name=f"{a}ˣ mod {N}",
            line={"color": PALETTE["muted"], "width": 1.6},
            marker={"size": 5, "color": PALETTE["muted"]},
            hovertemplate="x = %{x}<br>f(x) = %{y}<extra></extra>",
        ),
        row=1,
        col=1,
    )
    col_mask = collapsed_xs < show_n
    cx_show = collapsed_xs[col_mask]
    fig.add_trace(
        go.Scatter(
            x=cx_show.tolist(),
            y=f_x[cx_show].tolist(),
            mode="markers",
            name=f"Collapsed x (f(x)={target_y})",
            marker={"size": 10, "color": PALETTE["amber"], "symbol": "diamond", "line": {"color": "#ffffff", "width": 1}},
            hovertemplate="Collapsed x = %{x}<br>f(x) = %{y}<extra></extra>",
        ),
        row=1,
        col=1,
    )

    # Bottom-Left: QFT spectrum bars
    fig.add_trace(
        go.Bar(
            x=x_vals.tolist(),
            y=qft_probs.tolist(),
            name="QFT P(k)",
            marker={"color": PALETTE["cyan"], "line": {"width": 0}},
            hovertemplate="k = %{x}<br>P(k) = %{y:.4f}<extra></extra>",
        ),
        row=2,
        col=1,
    )

    # Right: Unit circle + crosshairs
    theta_c = np.linspace(0.0, 2.0 * np.pi, 121)
    fig.add_trace(
        go.Scatter(
            x=np.cos(theta_c).tolist(),
            y=np.sin(theta_c).tolist(),
            mode="lines",
            line={"color": PALETTE["grid"], "width": 1.6},
            name="Unit Circle",
            hoverinfo="skip",
            showlegend=False,
        ),
        row=1,
        col=2,
    )

    qft_ymax = float(max(qft_probs.max(), 0.05) * 1.24)
    max_phasors = min(32, phasors.shape[1])

    def _dynamic_traces(idx: int) -> list[go.BaseTraceType]:
        k_val = int(k_values[idx])
        p_k = float(qft_probs[k_val]) if k_val < len(qft_probs) else 0.0
        align = float(alignment_score[idx])
        res_vec = mean_resultant[idx]
        res_col = PALETTE["emerald"] if align >= 0.70 else (PALETTE["amber"] if align >= 0.30 else PALETTE["rose"])

        px_list: list[float | None] = []
        py_list: list[float | None] = []
        for z in phasors[idx, :max_phasors]:
            px_list.extend([0.0, float(np.real(z)), None])
            py_list.extend([0.0, float(np.imag(z)), None])

        return [
            go.Scatter(
                x=[k_val, k_val],
                y=[0.0, qft_ymax],
                mode="lines+markers",
                line={"color": res_col, "width": 2.4, "dash": "dash"},
                marker={"size": [0, 9], "color": res_col},
                name="Active k",
                showlegend=False,
                xaxis="x3",
                yaxis="y3",
                hovertemplate=f"k = {k_val}<br>P(k) = {p_k:.4f}<extra></extra>",
            ),
            go.Scatter(
                x=px_list,
                y=py_list,
                mode="lines+markers",
                line={"color": "rgba(139, 156, 244, 0.45)", "width": 1.4},
                marker={"size": [0, 6, 0] * max_phasors, "color": PALETTE["violet"]},
                name="Phasors e^(2πi·x·k/M)",
                showlegend=False,
                xaxis="x2",
                yaxis="y2",
                hoverinfo="skip",
            ),
            go.Scatter(
                x=[0.0, float(np.real(res_vec))],
                y=[0.0, float(np.imag(res_vec))],
                mode="lines+markers+text",
                text=["", f"|z̄|={align:.2f}"],
                textposition="top center",
                textfont={"color": res_col, "size": 12},
                line={"color": res_col, "width": 4.2},
                marker={"size": [5, 11], "symbol": ["circle", "star"], "color": res_col},
                name="Mean Resultant z̄(k)",
                xaxis="x2",
                yaxis="y2",
                hovertemplate=f"k = {k_val}<br>Alignment |z̄| = {align:.3f}<extra></extra>",
            ),
        ]

    init_idx = ordered_indices[init_pos]
    init_dyn = _dynamic_traces(init_idx)
    fig.add_trace(init_dyn[0], row=2, col=1)
    fig.add_trace(init_dyn[1], row=1, col=2)
    fig.add_trace(init_dyn[2], row=1, col=2)

    apply_quantum_dark_theme(
        fig,
        title=f"Act 1 — Shor's Quantum Period Finding: Phase Wheel Resonance (N={N}, a={a}, r={true_r})",
        height=720,
    )
    fig.update_xaxes(title_text="x", row=1, col=1)
    fig.update_yaxes(title_text="aˣ mod N", row=1, col=1)
    fig.update_xaxes(title_text="Frequency Bin k", range=[-2, M + 2], row=2, col=1)
    fig.update_yaxes(title_text="P(k)", range=[0.0, qft_ymax], row=2, col=1)

    wheel_x_name = fig.get_subplot(1, 2).xaxis.plotly_name.replace("axis", "")
    fig.update_xaxes(title_text="Re(z)", range=[-1.28, 1.28], zeroline=True, row=1, col=2)
    fig.update_yaxes(
        title_text="Im(z)",
        range=[-1.28, 1.28],
        scaleanchor=wheel_x_name,
        scaleratio=1,
        zeroline=True,
        row=1,
        col=2,
    )

    base_annotations = list(fig.layout.annotations)

    def _status_annotation(idx: int) -> dict:
        k_val = int(k_values[idx])
        align = float(alignment_score[idx])
        p_k = float(qft_probs[k_val]) if k_val < len(qft_probs) else 0.0
        if align >= 0.70:
            lbl, col = "CONSTRUCTIVE PEAK — Phasors Lock in Phase!", PALETTE["emerald"]
        elif align >= 0.30:
            lbl, col = "PARTIAL PHASE ALIGNMENT", PALETTE["amber"]
        else:
            lbl, col = "DESTRUCTIVE CANCELLATION — Phasors Cancel to Zero", PALETTE["rose"]
        return {
            "x": 0.5,
            "y": 1.12,
            "xref": "paper",
            "yref": "paper",
            "xanchor": "center",
            "yanchor": "bottom",
            "showarrow": False,
            "bgcolor": PALETTE["bg_card"],
            "bordercolor": col,
            "borderwidth": 1,
            "borderpad": 6,
            "font": {"color": PALETTE["text"], "size": 11},
            "text": f"<b style='color:{col}'>{lbl}</b>  |  k = {k_val} / {M}  ·  |z̄| = {align:.3f}  ·  QFT P(k) = {p_k:.4f}",
        }

    dyn_indices = [4, 5, 6]
    frames = []
    slider_steps = []
    for idx in ordered_indices:
        k_val = int(k_values[idx])
        key = str(k_val)
        frames.append(
            go.Frame(
                name=key,
                data=_dynamic_traces(idx),
                traces=dyn_indices,
                layout=go.Layout(annotations=base_annotations + [_status_annotation(idx)]),
            )
        )
        slider_steps.append(
            {
                "label": f"{k_val}",
                "method": "animate",
                "args": [
                    [key],
                    {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                ],
            }
        )

    fig.frames = frames
    fig.update_layout(
        annotations=base_annotations + [_status_annotation(init_idx)],
        margin={"l": 64, "r": 36, "t": 126, "b": 215},
        legend={"orientation": "h", "y": -0.47, "x": 0.5, "xanchor": "center", "yanchor": "top"},
        updatemenus=[
            {
                "type": "buttons",
                "direction": "right",
                "active": -1,
                "x": 0.0,
                "y": -0.14,
                "xanchor": "left",
                "yanchor": "top",
                "bgcolor": PALETTE["bg_card"],
                "bordercolor": "rgba(255, 255, 255, 0.16)",
                "borderwidth": 1,
                "font": {"color": PALETTE["text"], "size": 11},
                "pad": {"r": 8, "t": 4},
                "buttons": [
                    {
                        "label": "▶ Sweep k",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 160, "redraw": True},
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
                    {
                        "label": f"★ Peak k={peak_k}",
                        "method": "animate",
                        "args": [
                            [str(peak_k)],
                            {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                        ],
                    },
                    {
                        "label": f"✕ Cancel k={dest_k}",
                        "method": "animate",
                        "args": [
                            [str(dest_k)],
                            {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                        ],
                    },
                ],
            }
        ],
        sliders=[
            {
                "active": init_pos,
                "x": 0.0,
                "len": 1.0,
                "y": -0.25,
                "xanchor": "left",
                "yanchor": "top",
                "pad": {"t": 8, "b": 8},
                "ticklen": 4,
                "bgcolor": PALETTE["bg_panel"],
                "bordercolor": "rgba(255, 255, 255, 0.14)",
                "font": {"color": PALETTE["text"], "size": 11},
                "currentvalue": {"prefix": "QFT Frequency k = ", "font": {"color": PALETTE["cyan"]}},
                "steps": slider_steps,
            }
        ],
    )
    return fig


def build_act0_act1_live_widget() -> widgets.VBox:
    """
    Live-kernel ipywidgets lab (continuous_update=False + widgets.Output()):
    Lets learners scrub Act 0 Bloch phase phi, switch Shor (N, a) presets including edge-case retries,
    inspect real Qiskit circuits, and sample Born-rule measurements + Continued Fractions factoring.
    """
    preset_dd = widgets.Dropdown(
        options=[
            ("N=15, a=7 (Standard r=4)", (15, 7)),
            ("N=15, a=2 (r=4)", (15, 2)),
            ("N=15, a=14 (Trivial Root Retry)", (15, 14)),
            ("N=21, a=2 (r=6 via CF 1/6)", (21, 2)),
            ("N=21, a=4 (Odd-r Retry)", (21, 4)),
        ],
        value=(15, 7),
        description="Shor (N,a):",
    )
    phi_slider = widgets.FloatSlider(
        value=0.0,
        min=0.0,
        max=float(2.0 * np.pi),
        step=float(np.pi / 12.0),
        description="Bloch φ:",
        continuous_update=False,
        readout_format=".2f",
    )
    sample_btn = widgets.Button(
        description="Sample Quantum Measurement",
        button_style="info",
    )
    out = widgets.Output()
    state = {"seed": 42}

    def _render(bump_seed: bool = False):
        if bump_seed:
            state["seed"] += 1
        N_val, a_val = preset_dd.value
        phi_val = float(phi_slider.value)

        bloch = simulate_bloch_qubit(phi=phi_val, apply_readout_h=True)
        shor = run_shor_qft_spectrum(N=N_val, a=a_val, n_count=8)
        shots = simulate_shor_shots(shor, max_shots=6, seed=state["seed"])

        rows_html = []
        for idx, sh in enumerate(shots, start=1):
            st = str(sh["status"])
            st_col = PALETTE["emerald"] if st == "SUCCESS" else PALETTE["amber"]
            convs = ", ".join(f"{p}/{q}" for p, q in sh["convergents"][:5])
            facs = str(sh["factors"]) if sh["factors"] else "—"
            rows_html.append(
                f"<tr style='border-top:1px solid {PALETTE['grid']};'>"
                f"<td style='padding:5px 8px;'>#{idx}</td>"
                f"<td style='padding:5px 8px;'><code>k={sh['k_measured']}</code></td>"
                f"<td style='padding:5px 8px;'><code>{html_lib.escape(convs)}</code></td>"
                f"<td style='padding:5px 8px;'><code>r={sh['candidate_r']}</code></td>"
                f"<td style='padding:5px 8px;color:{st_col};font-weight:700;'>{html_lib.escape(st)}</td>"
                f"<td style='padding:5px 8px;'><b>{html_lib.escape(facs)}</b></td>"
                f"<td style='padding:5px 8px;color:{PALETTE['muted']};'>{html_lib.escape(sh['explanation'])}</td>"
                f"</tr>"
            )

        panel_html = f"""
        <div style="background:{PALETTE['bg_card']};border:1px solid {PALETTE['grid']};
                    border-radius:10px;padding:14px 16px;color:{PALETTE['text']};
                    font-family:Inter,system-ui,sans-serif;font-size:12px;">
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px;">
            <div style="background:{PALETTE['bg_canvas']};border:1px solid {PALETTE['grid']};border-radius:8px;padding:10px;">
              <div style="color:{PALETTE['cyan']};font-weight:700;margin-bottom:4px;">
                Act 0 Qiskit Circuit (φ = {phi_val:.2f} rad, Qiskit={bloch['used_qiskit']})
              </div>
              <pre style="margin:0;color:{PALETTE['text']};font-size:11px;overflow-x:auto;">{html_lib.escape(bloch['circuit_text'])}</pre>
              <div style="margin-top:6px;color:{PALETTE['muted']};">
                Interference: P(|0⟩)={bloch['interf_probs'][0]*100:.1f}% · P(|1⟩)={bloch['interf_probs'][1]*100:.1f}%
              </div>
            </div>
            <div style="background:{PALETTE['bg_canvas']};border:1px solid {PALETTE['grid']};border-radius:8px;padding:10px;">
              <div style="color:{PALETTE['violet']};font-weight:700;margin-bottom:4px;">
                Act 1 QFT Circuit Preview (N={N_val}, a={a_val}, true r={shor['true_r']})
              </div>
              <pre style="margin:0;color:{PALETTE['text']};font-size:11px;overflow-x:auto;">{html_lib.escape(shor['circuit_preview_text'])}</pre>
              <div style="margin-top:6px;color:{PALETTE['muted']};">
                Gates: {html_lib.escape(str(shor['gate_counts']))}
              </div>
            </div>
          </div>
          <div style="font-weight:700;color:{PALETTE['amber']};margin-bottom:6px;">
            Born-Rule Measurement &amp; Continued Fractions Recovery (seed={state['seed']})
          </div>
          <table style="width:100%;border-collapse:collapse;font-size:11px;background:{PALETTE['bg_canvas']};border-radius:8px;overflow:hidden;">
            <thead>
              <tr style="color:{PALETTE['muted']};text-align:left;">
                <th style="padding:6px 8px;">Shot</th>
                <th style="padding:6px 8px;">Measured k</th>
                <th style="padding:6px 8px;">CF Convergents</th>
                <th style="padding:6px 8px;">Cand. r</th>
                <th style="padding:6px 8px;">Status</th>
                <th style="padding:6px 8px;">Factors</th>
                <th style="padding:6px 8px;">Detail</th>
              </tr>
            </thead>
            <tbody>{''.join(rows_html)}</tbody>
          </table>
        </div>
        """
        with out:
            out.clear_output(wait=True)
            display(HTML(panel_html))

    preset_dd.observe(lambda _c: _render(False), names="value")
    phi_slider.observe(lambda _c: _render(False), names="value")
    sample_btn.on_click(lambda _b: _render(True))
    _render(False)

    controls = widgets.HBox([preset_dd, phi_slider, sample_btn])
    return widgets.VBox([controls, out])
