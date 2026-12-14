"""Act 3 & Act 4 visualizations: Goldilocks LWE Noise Zones, Flagship Mini-Kyber Console, and RSA-vs-LWE QFT Showdown."""

from __future__ import annotations

import html as html_lib

import ipywidgets as widgets
import numpy as np
import plotly.graph_objects as go
from IPython.display import HTML, display
from plotly.subplots import make_subplots

from src.math_engine.lwe_kyber import (
    DEFAULT_ALERT_MSG,
    TOY_KYBER_Q,
    run_goldilocks_telemetry_demo,
    run_qft_showdown,
    sweep_mini_kyber_noise,
)
from src.visuals.theme import PALETTE, apply_quantum_dark_theme, render_plotly


def _zone_style(zone_label: str) -> tuple[str, str]:
    """Maps zone_label to (display_title, accent_hex)."""
    if zone_label == "CRACKED_ZERO_NOISE":
        return "ZONE 1: CRACKED (σ = 0 — Gaussian Elimination Recovers Secret)", PALETTE["rose"]
    if zone_label == "GOLDILOCKS_SECURE":
        return "ZONE 2: GOLDILOCKS SECURE (Clean Twin Telemetry + Attacker Blocked)", PALETTE["emerald"]
    return "ZONE 3: DECRYPTION FAILURE (Noise ≥ q/4 — Telemetry Corrupted)", PALETTE["amber"]


def build_lwe_noise_zones_figure(sweep_data: dict) -> go.Figure:
    """
    2-panel native Plotly sigma-slider figure for Act 3:
    Panel 1: 152-bit decryption residual scatter Delta_j bounded by +/- q/4 failure walls.
    Panel 2: Legitimate Cloud Twin BER vs. Attacker (Gaussian Elimination mod q) BER across sigma.
    """
    sigmas = np.asarray(sweep_data["sigmas"], dtype=np.float64)
    demos = list(sweep_data["demos"])
    legit_bers = np.asarray(sweep_data["legit_bers"], dtype=np.float64)
    attacker_bers = np.asarray(sweep_data["attacker_bers"], dtype=np.float64)

    if not demos:
        raise ValueError("sweep_data['demos'] must contain at least one demo entry.")

    q_val = int(demos[0].get("q", TOY_KYBER_Q))
    quarter_q = float(demos[0].get("quarter_q", q_val / 4.0))
    half_q = q_val // 2
    n_bits = len(demos[0]["noise_residuals"])
    bit_idx = np.arange(n_bits, dtype=np.int64).tolist()

    fig = make_subplots(
        rows=1,
        cols=2,
        column_widths=[0.54, 0.46],
        subplot_titles=(
            f"152-Bit Decryption Noise Δⱼ vs. ±q/4 Wall (±{quarter_q:.2f})",
            "Bit Error Rate (BER) Across Noise Regimes",
        ),
        horizontal_spacing=0.10,
    )

    # Panel 1 safe band & failure walls
    fig.add_hrect(
        y0=-quarter_q,
        y1=quarter_q,
        fillcolor="rgba(16, 185, 129, 0.08)",
        line_width=0,
        row=1,
        col=1,
    )
    fig.add_hline(
        y=quarter_q,
        line_dash="dash",
        line_color=PALETTE["rose"],
        line_width=2.0,
        annotation_text=f"+q/4 Failure Wall (+{quarter_q:.2f})",
        annotation_position="top left",
        annotation_font={"color": PALETTE["rose"], "size": 10},
        row=1,
        col=1,
    )
    fig.add_hline(
        y=-quarter_q,
        line_dash="dash",
        line_color=PALETTE["rose"],
        line_width=2.0,
        annotation_text=f"−q/4 Failure Wall (−{quarter_q:.2f})",
        annotation_position="bottom left",
        annotation_font={"color": PALETTE["rose"], "size": 10},
        row=1,
        col=1,
    )

    # Panel 2 regime shading (clean staggered text annotations added separately to avoid collisions)
    sigma_max = float(max(sigmas.max(), 10.0))
    fig.add_vrect(
        x0=-0.6,
        x1=0.35,
        fillcolor="rgba(244, 63, 94, 0.12)",
        line_width=0,
        row=1,
        col=2,
    )
    fig.add_vrect(
        x0=0.45,
        x1=3.6,
        fillcolor="rgba(16, 185, 129, 0.12)",
        line_width=0,
        row=1,
        col=2,
    )
    fig.add_vrect(
        x0=4.5,
        x1=sigma_max + 0.8,
        fillcolor="rgba(245, 158, 11, 0.08)",
        line_width=0,
        row=1,
        col=2,
    )
    fig.add_annotation(
        x=0.1,
        y=58,
        text="Cracked",
        showarrow=False,
        xanchor="left",
        font={"color": PALETTE["rose"], "size": 10},
        row=1,
        col=2,
    )
    fig.add_annotation(
        x=2.0,
        y=28,
        text="Goldilocks",
        showarrow=False,
        xanchor="center",
        font={"color": PALETTE["emerald"], "size": 10},
        row=1,
        col=2,
    )
    fig.add_annotation(
        x=(4.5 + sigma_max) * 0.5,
        y=58,
        text="Noise Overflow (≥ q/4)",
        showarrow=False,
        xanchor="center",
        font={"color": PALETTE["amber"], "size": 10},
        row=1,
        col=2,
    )

    # Static traces 0..1 on Panel 2
    fig.add_trace(
        go.Scatter(
            x=sigmas.tolist(),
            y=(legit_bers * 100.0).tolist(),
            mode="lines+markers",
            name="Cloud Twin Receiver BER (%)",
            line={"color": PALETTE["emerald"], "width": 3},
            marker={"size": 7, "color": PALETTE["emerald"]},
            hovertemplate="σ = %{x:.1f}<br>Receiver BER = %{y:.1f}%<extra></extra>",
        ),
        row=1,
        col=2,
    )
    fig.add_trace(
        go.Scatter(
            x=sigmas.tolist(),
            y=(attacker_bers * 100.0).tolist(),
            mode="lines+markers",
            name="Attacker Gauss-Elim BER (%)",
            line={"color": PALETTE["rose"], "width": 3, "dash": "dot"},
            marker={"size": 7, "symbol": "x", "color": PALETTE["rose"]},
            hovertemplate="σ = %{x:.1f}<br>Attacker BER = %{y:.1f}%<extra></extra>",
        ),
        row=1,
        col=2,
    )

    def _dynamic_traces(idx: int) -> list[go.BaseTraceType]:
        demo = demos[idx]
        res = np.asarray(demo["noise_residuals"], dtype=np.float64)
        s_val = float(demo["sigma"])
        colors = [PALETTE["emerald"] if abs(v) < quarter_q else PALETTE["rose"] for v in res]
        return [
            go.Scatter(
                x=bit_idx,
                y=res.tolist(),
                mode="markers",
                name="Bit Noise Δⱼ",
                marker={"size": 5.8, "color": colors, "opacity": 0.90},
                xaxis="x",
                yaxis="y",
                hovertemplate="Bit %{x}<br>Δ = %{y:.0f}<extra></extra>",
            ),
            go.Scatter(
                x=[s_val, s_val],
                y=[-3.0, 62.0],
                mode="lines",
                name="Active σ",
                line={"color": PALETTE["cyan"], "width": 2.2, "dash": "dash"},
                showlegend=False,
                xaxis="x2",
                yaxis="y2",
                hoverinfo="skip",
            ),
            go.Scatter(
                x=[s_val, s_val],
                y=[float(demo["legit_ber"]) * 100.0, float(demo["attacker_ber"]) * 100.0],
                mode="markers",
                name="Active BER",
                marker={
                    "size": 12,
                    "color": [PALETTE["emerald"], PALETTE["rose"]],
                    "line": {"color": "#ffffff", "width": 1.6},
                },
                showlegend=False,
                xaxis="x2",
                yaxis="y2",
            ),
        ]

    init_idx = int(np.argmin(np.abs(sigmas - 1.5)))
    init_dyn = _dynamic_traces(init_idx)
    fig.add_trace(init_dyn[0], row=1, col=1)
    fig.add_trace(init_dyn[1], row=1, col=2)
    fig.add_trace(init_dyn[2], row=1, col=2)

    apply_quantum_dark_theme(
        fig,
        title="Act 3 — Goldilocks LWE Noise: Protecting 'ALERT:OH2_TEMP_HIGH' (152 Bits)",
        height=620,
    )
    fig.update_xaxes(title_text="Message Bit Index (0..151)", range=[-4, n_bits + 3], row=1, col=1)
    fig.update_yaxes(title_text=f"Noise Residual Δⱼ (mod {q_val})", range=[-half_q - 5, half_q + 5], row=1, col=1)
    fig.update_xaxes(title_text="LWE Noise Standard Deviation (σ)", range=[-0.6, sigma_max + 0.8], row=1, col=2)
    fig.update_yaxes(title_text="Bit Error Rate (%)", range=[-4, 64], row=1, col=2)

    base_annotations = list(fig.layout.annotations)

    def _status_annotation(demo: dict) -> dict:
        zone_txt, zone_col = _zone_style(demo["zone_label"])
        legit_preview = html_lib.escape(str(demo["legit_text"])[:22])
        atk_preview = html_lib.escape(str(demo["attacker_text"])[:22])
        return {
            "x": 0.5,
            "y": 1.12,
            "xref": "paper",
            "yref": "paper",
            "xanchor": "center",
            "yanchor": "bottom",
            "showarrow": False,
            "bgcolor": "#0a0f1f",
            "bordercolor": zone_col,
            "borderwidth": 1,
            "borderpad": 6,
            "font": {"color": PALETTE["text"], "size": 11},
            "text": (
                f"<b style='color:{zone_col}'>{zone_txt}</b>  |  "
                f"Twin: <b>{legit_preview}</b> ({demo['legit_ber']*100:.1f}% BER)  ·  "
                f"Attacker: <b>{atk_preview}</b> ({demo['attacker_ber']*100:.1f}% BER)"
            ),
        }

    dyn_indices = [2, 3, 4]
    frames = []
    slider_steps = []
    for idx, demo in enumerate(demos):
        s_val = float(demo["sigma"])
        s_key = f"{s_val:.2f}"
        frames.append(
            go.Frame(
                name=s_key,
                data=_dynamic_traces(idx),
                traces=dyn_indices,
                layout=go.Layout(annotations=base_annotations + [_status_annotation(demo)]),
            )
        )
        slider_steps.append(
            {
                "label": f"{s_val:.1f}",
                "method": "animate",
                "args": [
                    [s_key],
                    {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                ],
            }
        )

    fig.frames = frames
    fig.update_layout(
        annotations=base_annotations + [_status_annotation(demos[init_idx])],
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
                "bgcolor": "#0f172a",
                "bordercolor": "rgba(34, 211, 238, 0.35)",
                "borderwidth": 1,
                "font": {"color": PALETTE["text"], "size": 11},
                "pad": {"r": 8, "t": 4},
                "buttons": [
                    {
                        "label": "▶ Sweep σ",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 700, "redraw": True},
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
                "active": init_idx,
                "x": 0.26,
                "len": 0.74,
                "y": -0.18,
                "xanchor": "left",
                "yanchor": "top",
                "pad": {"t": 8, "b": 8},
                "ticklen": 4,
                "bgcolor": "#0f172a",
                "bordercolor": "rgba(148, 163, 184, 0.24)",
                "font": {"color": PALETTE["text"], "size": 11},
                "currentvalue": {"prefix": "Noise σ = ", "font": {"color": PALETTE["cyan"]}},
                "steps": slider_steps,
            }
        ],
    )
    return fig


def build_mini_kyber_encryptor_html(sweep_data: dict | None = None) -> HTML:
    """
    Flagship dark-space "Intrino TwinX Quantum Telemetry Console":
    Self-contained IIFE-scoped inline vanilla JS Toy-LWE (F_97) Mini-Kyber Encryptor
    with 3-zone color range slider, active preset pills, progress bars, and F_97 Gaussian Elim attacker.
    """
    default_msg = DEFAULT_ALERT_MSG
    if sweep_data and sweep_data.get("demos"):
        default_msg = str(sweep_data["demos"][0].get("plaintext", DEFAULT_ALERT_MSG))[:19]
    escaped_msg = html_lib.escape(default_msg, quote=True)

    html_block = f"""
<div id="kyber-act3-root" style="position:relative;overflow:hidden;background:#0a0f1f;border:1px solid rgba(148,163,184,0.18);border-radius:16px;box-shadow:0 20px 50px rgba(0,0,0,0.55);color:{PALETTE['text']};font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;max-width:1020px;margin:12px auto;">
  <style>
    #kyber-act3-root * {{ box-sizing: border-box; }}
    #kyber-act3-root .ka3-accent {{ height:3px;width:100%;background:linear-gradient(90deg,{PALETTE['cyan']},{PALETTE['violet']},{PALETTE['fuchsia']}); }}
    #kyber-act3-root .ka3-body {{ padding:20px 22px 18px 22px; }}
    #kyber-act3-root .ka3-header {{ display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:12px;margin-bottom:16px; }}
    #kyber-act3-root .ka3-eyebrow {{ font-size:10px;font-weight:700;letter-spacing:0.12em;text-transform:uppercase;color:{PALETTE['cyan']};margin-bottom:4px; }}
    #kyber-act3-root .ka3-title {{ font-size:18px;font-weight:700;color:{PALETTE['text']};margin:0;letter-spacing:-0.01em; }}
    #kyber-act3-root .ka3-sub {{ font-size:12px;color:{PALETTE['muted']};margin:3px 0 0 0; }}
    #kyber-act3-root .ka3-badge {{ padding:7px 14px;border-radius:999px;font-size:11px;font-weight:700;letter-spacing:0.04em;border:1px solid transparent;white-space:nowrap; }}

    #kyber-act3-root .ka3-controls {{ background:#05060f;border:1px solid rgba(148,163,184,0.15);border-radius:12px;padding:16px;display:grid;grid-template-columns:1fr 1.25fr;gap:18px;align-items:center;margin-bottom:16px; }}
    @media (max-width:740px) {{ #kyber-act3-root .ka3-controls, #kyber-act3-root .ka3-grid {{ grid-template-columns:1fr !important; }} }}
    #kyber-act3-root label {{ font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:0.06em;color:{PALETTE['muted']};display:block;margin-bottom:7px; }}
    #kyber-act3-root input[type="text"] {{ width:100%;background:#0a0f1f;color:{PALETTE['text']};border:1px solid rgba(148,163,184,0.22);border-radius:8px;padding:9px 12px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13px;font-weight:600;outline:none;transition:border-color .15s; }}
    #kyber-act3-root input[type="text"]:focus {{ border-color:{PALETTE['cyan']}; }}

    #kyber-act3-root .ka3-pills {{ display:flex;flex-wrap:wrap;gap:8px;margin-top:10px; }}
    #kyber-act3-root .ka3-pill {{ background:#0f172a;color:{PALETTE['muted']};border:1px solid rgba(148,163,184,0.22);border-radius:999px;padding:6px 12px;font-size:11px;font-weight:600;cursor:pointer;transition:all .15s ease; }}
    #kyber-act3-root .ka3-pill:hover {{ color:{PALETTE['text']};border-color:rgba(148,163,184,0.45); }}
    #kyber-act3-root .ka3-pill.ka3-pill-active-rose {{ background:rgba(244,63,94,0.18);color:{PALETTE['rose']};border-color:{PALETTE['rose']};box-shadow:0 0 12px rgba(244,63,94,0.25); }}
    #kyber-act3-root .ka3-pill.ka3-pill-active-emerald {{ background:rgba(16,185,129,0.18);color:{PALETTE['emerald']};border-color:{PALETTE['emerald']};box-shadow:0 0 12px rgba(16,185,129,0.25); }}
    #kyber-act3-root .ka3-pill.ka3-pill-active-amber {{ background:rgba(245,158,11,0.18);color:{PALETTE['amber']};border-color:{PALETTE['amber']};box-shadow:0 0 12px rgba(245,158,11,0.25); }}

    #kyber-act3-root .ka3-slider-row {{ display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px; }}
    #kyber-act3-root input[type="range"] {{ -webkit-appearance:none;appearance:none;width:100%;height:10px;border-radius:999px;outline:none;cursor:pointer;background:linear-gradient(90deg,{PALETTE['rose']} 0%,{PALETTE['rose']} 4%,{PALETTE['emerald']} 4%,{PALETTE['emerald']} 35%,{PALETTE['amber']} 35%,{PALETTE['amber']} 100%);border:1px solid rgba(148,163,184,0.25); }}
    #kyber-act3-root input[type="range"]::-webkit-slider-thumb {{ -webkit-appearance:none;appearance:none;width:20px;height:20px;border-radius:50%;background:#f8fafc;border:3px solid {PALETTE['cyan']};box-shadow:0 0 12px rgba(34,211,238,0.7);cursor:pointer; }}
    #kyber-act3-root input[type="range"]::-moz-range-thumb {{ width:20px;height:20px;border-radius:50%;background:#f8fafc;border:3px solid {PALETTE['cyan']};box-shadow:0 0 12px rgba(34,211,238,0.7);cursor:pointer; }}
    #kyber-act3-root .ka3-zone-ticks {{ display:flex;justify-content:space-between;font-size:10px;color:{PALETTE['muted']};margin-top:5px; }}

    #kyber-act3-root .ka3-grid {{ display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:14px; }}
    #kyber-act3-root .ka3-card {{ background:#05060f;border:1px solid rgba(148,163,184,0.18);border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:8px; }}
    #kyber-act3-root .ka3-card-top {{ display:flex;justify-content:space-between;align-items:center;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:0.06em; }}
    #kyber-act3-root .ka3-payload {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:14px;font-weight:700;word-break:break-all;min-height:36px;padding:8px 10px;background:#0a0f1f;border-radius:8px;border:1px solid rgba(148,163,184,0.14);display:flex;align-items:center; }}
    #kyber-act3-root .ka3-bar-bg {{ width:100%;height:7px;background:#0f172a;border-radius:999px;overflow:hidden;border:1px solid rgba(148,163,184,0.12); }}
    #kyber-act3-root .ka3-bar-fill {{ height:100%;border-radius:999px;transition:width .2s ease, background-color .2s ease; }}
    #kyber-act3-root .ka3-meta {{ font-size:11px;color:{PALETTE['muted']}; }}

    #kyber-act3-root .ka3-footer {{ display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;font-size:11px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;color:{PALETTE['muted']};background:#05060f;border:1px solid rgba(148,163,184,0.15);border-radius:10px;padding:10px 14px; }}
  </style>

  <div class="ka3-accent"></div>
  <div class="ka3-body">
    <div class="ka3-header">
      <div>
        <div class="ka3-eyebrow">Intrino TwinX Quantum Telemetry Console · Act 3</div>
        <h4 class="ka3-title">Mini-Kyber Post-Quantum Shield (LWE over 𝔽₉₇, n=8, m=12)</h4>
        <p class="ka3-sub">Smart Factory Line OH2 Thermal Stream · 3D Spatial Digital Twin Link · 13-min Downtime Impact: ₹75 Lakhs</p>
      </div>
      <span id="kyber-act3-downtime-badge" class="ka3-badge">INITIALIZING...</span>
    </div>

    <div class="ka3-controls">
      <div>
        <label for="kyber-act3-msg">Factory Sensor Plaintext (max 19 chars)</label>
        <input id="kyber-act3-msg" type="text" maxlength="19" value="{escaped_msg}" />
        <div class="ka3-pills">
          <button type="button" class="ka3-pill" id="kyber-act3-pill-zero">σ = 0.0 Cracked</button>
          <button type="button" class="ka3-pill" id="kyber-act3-pill-gold">σ = 1.5 Goldilocks</button>
          <button type="button" class="ka3-pill" id="kyber-act3-pill-over">σ = 9.0 Overflow</button>
        </div>
      </div>
      <div>
        <div class="ka3-slider-row">
          <label for="kyber-act3-sigma" style="margin:0;">LWE Error Noise <span style="text-transform:none;">σ</span></label>
          <span style="font-size:13px;">
            <strong id="kyber-act3-sigma-val" style="color:{PALETTE['cyan']};font-size:15px;">1.5</strong>
            <span style="color:{PALETTE['muted']};font-size:11px;"> / Wall q/4 = 24.25</span>
          </span>
        </div>
        <input id="kyber-act3-sigma" type="range" min="0.0" max="10.0" step="0.1" value="1.5" />
        <div class="ka3-zone-ticks">
          <span style="color:{PALETTE['rose']};">0.0 Cracked</span>
          <span style="color:{PALETTE['emerald']};">0.5–3.5 Goldilocks Safe</span>
          <span style="color:{PALETTE['amber']};">4.0–10.0 Noise Overflow</span>
        </div>
        <div id="kyber-act3-zone-caption" style="font-size:12px;margin-top:8px;font-weight:600;"></div>
      </div>
    </div>

    <div class="ka3-grid">
      <div class="ka3-card" style="border-color:rgba(34,211,238,0.28);">
        <div class="ka3-card-top">
          <span style="color:{PALETTE['cyan']};">1. Factory Sensor (OH2)</span>
          <span id="kyber-act3-acc-orig" style="color:{PALETTE['cyan']};">100%</span>
        </div>
        <div id="kyber-act3-out-orig" class="ka3-payload" style="color:{PALETTE['text']};"></div>
        <div class="ka3-bar-bg"><div class="ka3-bar-fill" style="width:100%;background:{PALETTE['cyan']};"></div></div>
        <div id="kyber-act3-meta-orig" class="ka3-meta"></div>
      </div>

      <div id="kyber-act3-card-legit" class="ka3-card">
        <div class="ka3-card-top">
          <span style="color:{PALETTE['emerald']};">2. Cloud 3D Twin Receiver</span>
          <span id="kyber-act3-acc-legit"></span>
        </div>
        <div id="kyber-act3-out-legit" class="ka3-payload"></div>
        <div class="ka3-bar-bg"><div id="kyber-act3-bar-legit" class="ka3-bar-fill"></div></div>
        <div id="kyber-act3-meta-legit" class="ka3-meta"></div>
      </div>

      <div id="kyber-act3-card-atk" class="ka3-card">
        <div class="ka3-card-top">
          <span style="color:{PALETTE['rose']};">3. Attacker (𝔽₉₇ Gauss-Elim)</span>
          <span id="kyber-act3-acc-atk"></span>
        </div>
        <div id="kyber-act3-out-atk" class="ka3-payload"></div>
        <div class="ka3-bar-bg"><div id="kyber-act3-bar-atk" class="ka3-bar-fill"></div></div>
        <div id="kyber-act3-meta-atk" class="ka3-meta"></div>
      </div>
    </div>

    <div class="ka3-footer">
      <span id="kyber-act3-vec-s"></span>
      <span id="kyber-act3-vec-shat"></span>
      <span id="kyber-act3-max-delta"></span>
    </div>
  </div>

  <script>
  (function() {{
    const Q = 97, N = 8, M = 12;
    const QUARTER_Q = Q / 4.0;
    const HALF_Q = Math.floor(Q / 2);

    function mod(x, m) {{
      return ((x % m) + m) % m;
    }}
    function centerMod(x, m) {{
      const r = mod(x, m);
      return r > Math.floor(m / 2) ? r - m : r;
    }}
    function modPow(base, exp, m) {{
      let res = 1, b = mod(base, m), e = exp;
      while (e > 0) {{
        if (e & 1) res = (res * b) % m;
        b = (b * b) % m;
        e >>= 1;
      }}
      return res;
    }}
    function makeRng(seed) {{
      let a = seed >>> 0;
      return function() {{
        a |= 0; a = (a + 0x6D2B79F5) | 0;
        let t = Math.imul(a ^ (a >>> 15), 1 | a);
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
      }};
    }}
    function sampleGauss(rng, sigma) {{
      if (sigma <= 0) return 0;
      const u1 = Math.max(rng(), 1e-12);
      const u2 = rng();
      const z = Math.sqrt(-2.0 * Math.log(u1)) * Math.cos(2.0 * Math.PI * u2);
      return Math.round(z * sigma);
    }}
    function gaussElimModQ(A, t) {{
      const aug = [];
      for (let i = 0; i < N; i++) {{
        const row = [];
        for (let j = 0; j < N; j++) row.push(mod(A[i][j], Q));
        row.push(mod(t[i], Q));
        aug.push(row);
      }}
      let rank = 0;
      for (let col = 0; col < N && rank < N; col++) {{
        let piv = -1;
        for (let r = rank; r < N; r++) {{
          if (aug[r][col] !== 0) {{ piv = r; break; }}
        }}
        if (piv === -1) continue;
        const tmp = aug[rank]; aug[rank] = aug[piv]; aug[piv] = tmp;
        const inv = modPow(aug[rank][col], Q - 2, Q);
        for (let c = col; c <= N; c++) aug[rank][c] = (aug[rank][c] * inv) % Q;
        for (let r = 0; r < N; r++) {{
          if (r !== rank && aug[r][col] !== 0) {{
            const f = aug[r][col];
            for (let c = col; c <= N; c++) aug[r][c] = mod(aug[r][c] - f * aug[rank][c], Q);
          }}
        }}
        rank++;
      }}
      const sHat = [];
      for (let i = 0; i < N; i++) sHat.push(centerMod(aug[i][N], Q));
      return {{ sHat, rank }};
    }}

    const A = (function() {{
      const rng = makeRng(4201);
      const mat = [];
      for (let i = 0; i < M; i++) {{
        const row = [];
        for (let j = 0; j < N; j++) row.push(Math.floor(rng() * Q));
        mat.push(row);
      }}
      while (gaussElimModQ(mat, new Array(N).fill(0)).rank < N) {{
        for (let i = 0; i < N; i++) mat[i][i] = (mat[i][i] + 1) % Q;
      }}
      return mat;
    }})();
    const S_SECRET = [1, 0, -1, 0, 1, 0, 0, -1];

    function strToBits(str) {{
      const bits = [];
      for (let i = 0; i < str.length; i++) {{
        const code = str.charCodeAt(i) & 0xff;
        for (let b = 7; b >= 0; b--) bits.push((code >> b) & 1);
      }}
      return bits;
    }}
    function bitsToSafeText(bits) {{
      const CORRUPT = "~#?*%@!&";
      let out = "";
      for (let i = 0; i + 7 < bits.length; i += 8) {{
        let val = 0;
        for (let b = 0; b < 8; b++) val = (val << 1) | (bits[i + b] & 1);
        out += (val >= 32 && val <= 126) ? String.fromCharCode(val) : CORRUPT[val % CORRUPT.length];
      }}
      return out;
    }}

    function runSimulation(plaintext, sigma) {{
      const rng = makeRng(1337 + Math.round(sigma * 100));
      const e = [];
      for (let i = 0; i < M; i++) e.push(sampleGauss(rng, sigma));
      if (sigma > 0 && e.slice(0, N).every(v => v === 0)) e[0] = 1;

      const t = [];
      for (let i = 0; i < M; i++) {{
        let acc = e[i];
        for (let j = 0; j < N; j++) acc += A[i][j] * S_SECRET[j];
        t.push(mod(acc, Q));
      }}

      const atkSolver = gaussElimModQ(A, t);
      const sHat = atkSolver.sHat;

      const bits = strToBits(plaintext);
      const legitBits = [], atkBits = [];
      let maxDelta = 0;

      for (let bIdx = 0; bIdx < bits.length; bIdx++) {{
        const mu = bits[bIdx];
        const r = new Array(M).fill(0);
        let chosen = 0;
        while (chosen < 3) {{
          const pos = Math.floor(rng() * M);
          if (r[pos] === 0) {{
            r[pos] = rng() < 0.5 ? 1 : -1;
            chosen++;
          }}
        }}
        const e1 = [];
        for (let j = 0; j < N; j++) e1.push(sampleGauss(rng, sigma));
        const e2 = sampleGauss(rng, sigma);

        const u = [];
        for (let j = 0; j < N; j++) {{
          let acc = e1[j];
          for (let i = 0; i < M; i++) acc += A[i][j] * r[i];
          u.push(mod(acc, Q));
        }}
        let v = e2 + mu * HALF_Q;
        for (let i = 0; i < M; i++) v += t[i] * r[i];
        v = mod(v, Q);

        let us = 0, uAtk = 0;
        for (let j = 0; j < N; j++) {{
          us += u[j] * S_SECRET[j];
          uAtk += u[j] * sHat[j];
        }}
        const dLegit = centerMod(v - us, Q);
        const dAtk = centerMod(v - uAtk, Q);
        const delta = Math.abs(centerMod(dLegit - mu * HALF_Q, Q));
        if (delta > maxDelta) maxDelta = delta;

        legitBits.push(Math.abs(dLegit) < QUARTER_Q ? 0 : 1);
        atkBits.push(Math.abs(dAtk) < QUARTER_Q ? 0 : 1);
      }}

      let legitErr = 0, atkErr = 0;
      for (let i = 0; i < bits.length; i++) {{
        if (legitBits[i] !== bits[i]) legitErr++;
        if (atkBits[i] !== bits[i]) atkErr++;
      }}

      return {{
        nBits: bits.length,
        legitText: bitsToSafeText(legitBits),
        atkText: bitsToSafeText(atkBits),
        legitBer: bits.length ? legitErr / bits.length : 0,
        atkBer: bits.length ? atkErr / bits.length : 0,
        legitErr,
        atkErr,
        sHat,
        maxDelta,
      }};
    }}

    const msgEl = document.getElementById("kyber-act3-msg");
    const sigmaEl = document.getElementById("kyber-act3-sigma");
    const sigmaValEl = document.getElementById("kyber-act3-sigma-val");
    const zoneCapEl = document.getElementById("kyber-act3-zone-caption");
    const badgeEl = document.getElementById("kyber-act3-downtime-badge");

    const pillZero = document.getElementById("kyber-act3-pill-zero");
    const pillGold = document.getElementById("kyber-act3-pill-gold");
    const pillOver = document.getElementById("kyber-act3-pill-over");

    const cardLegit = document.getElementById("kyber-act3-card-legit");
    const cardAtk = document.getElementById("kyber-act3-card-atk");
    const outOrig = document.getElementById("kyber-act3-out-orig");
    const metaOrig = document.getElementById("kyber-act3-meta-orig");
    const outLegit = document.getElementById("kyber-act3-out-legit");
    const accLegit = document.getElementById("kyber-act3-acc-legit");
    const barLegit = document.getElementById("kyber-act3-bar-legit");
    const metaLegit = document.getElementById("kyber-act3-meta-legit");
    const outAtk = document.getElementById("kyber-act3-out-atk");
    const accAtk = document.getElementById("kyber-act3-acc-atk");
    const barAtk = document.getElementById("kyber-act3-bar-atk");
    const metaAtk = document.getElementById("kyber-act3-meta-atk");
    const vecSEl = document.getElementById("kyber-act3-vec-s");
    const vecSHatEl = document.getElementById("kyber-act3-vec-shat");
    const maxDeltaEl = document.getElementById("kyber-act3-max-delta");

    function setActivePill(sigma) {{
      pillZero.className = "ka3-pill" + (sigma === 0 ? " ka3-pill-active-rose" : "");
      pillGold.className = "ka3-pill" + (sigma > 0 && sigma <= 3.5 ? " ka3-pill-active-emerald" : "");
      pillOver.className = "ka3-pill" + (sigma > 3.5 ? " ka3-pill-active-amber" : "");
    }}

    function update() {{
      const msg = (msgEl.value || "{escaped_msg}").slice(0, 19);
      const sigma = parseFloat(sigmaEl.value);
      sigmaValEl.textContent = sigma.toFixed(1);
      setActivePill(sigma);

      const res = runSimulation(msg, sigma);
      const legitAcc = (1.0 - res.legitBer) * 100.0;
      const atkAcc = (1.0 - res.atkBer) * 100.0;

      outOrig.textContent = msg;
      metaOrig.textContent = res.nBits + " bits · Encrypted via (u, v) mod 97";

      outLegit.textContent = res.legitText;
      accLegit.textContent = legitAcc.toFixed(1) + "%";
      barLegit.style.width = legitAcc.toFixed(1) + "%";
      metaLegit.textContent = "Bit errors: " + res.legitErr + "/" + res.nBits + " (" + (res.legitBer * 100).toFixed(1) + "% BER)";

      outAtk.textContent = res.atkText;
      accAtk.textContent = atkAcc.toFixed(1) + "%";
      barAtk.style.width = atkAcc.toFixed(1) + "%";
      metaAtk.textContent = "Bit errors: " + res.atkErr + "/" + res.nBits + " (" + (res.atkBer * 100).toFixed(1) + "% BER)";

      vecSEl.textContent = "True s = [" + S_SECRET.join(", ") + "]";
      vecSHatEl.textContent = "Attacker ŝ = [" + res.sHat.join(", ") + "]";
      maxDeltaEl.textContent = "Max |Δ| = " + res.maxDelta + " / 24.25";

      if (sigma === 0) {{
        zoneCapEl.textContent = "Zone 1: Zero Noise — Gaussian Elimination solves A·s ≡ t (mod 97) cleanly!";
        zoneCapEl.style.color = "{PALETTE['rose']}";
        sigmaValEl.style.color = "{PALETTE['rose']}";
        badgeEl.textContent = "▲ BREACHED · ₹75L EXPOSURE";
        badgeEl.style.background = "rgba(244,63,94,0.16)";
        badgeEl.style.color = "{PALETTE['rose']}";
        badgeEl.style.borderColor = "{PALETTE['rose']}";
        cardLegit.style.borderColor = "rgba(16,185,129,0.28)";
        barLegit.style.background = "{PALETTE['emerald']}";
        accLegit.style.color = "{PALETTE['emerald']}";
        cardAtk.style.borderColor = "rgba(244,63,94,0.65)";
        barAtk.style.background = "{PALETTE['rose']}";
        accAtk.style.color = "{PALETTE['rose']}";
        outAtk.style.color = "{PALETTE['rose']}";
        outLegit.style.color = "{PALETTE['text']}";
      }} else if (res.legitBer === 0 && res.atkBer > 0.25) {{
        zoneCapEl.textContent = "Zone 2: Goldilocks — Twin reads 100% clean; attacker sees random noise!";
        zoneCapEl.style.color = "{PALETTE['emerald']}";
        sigmaValEl.style.color = "{PALETTE['emerald']}";
        badgeEl.textContent = "● SECURE — ₹75L DOWNTIME PREVENTED";
        badgeEl.style.background = "rgba(16,185,129,0.16)";
        badgeEl.style.color = "{PALETTE['emerald']}";
        badgeEl.style.borderColor = "{PALETTE['emerald']}";
        cardLegit.style.borderColor = "rgba(16,185,129,0.65)";
        barLegit.style.background = "{PALETTE['emerald']}";
        accLegit.style.color = "{PALETTE['emerald']}";
        cardAtk.style.borderColor = "rgba(148,163,184,0.22)";
        barAtk.style.background = "{PALETTE['muted']}";
        accAtk.style.color = "{PALETTE['muted']}";
        outAtk.style.color = "{PALETTE['muted']}";
        outLegit.style.color = "{PALETTE['emerald']}";
      }} else {{
        zoneCapEl.textContent = "Zone 3: Noise Overflow — |Δ| crossed ±q/4 wall, corrupting Twin telemetry!";
        zoneCapEl.style.color = "{PALETTE['amber']}";
        sigmaValEl.style.color = "{PALETTE['amber']}";
        badgeEl.textContent = "▲ LINK CORRUPTED · ALERT LOST";
        badgeEl.style.background = "rgba(245,158,11,0.16)";
        badgeEl.style.color = "{PALETTE['amber']}";
        badgeEl.style.borderColor = "{PALETTE['amber']}";
        cardLegit.style.borderColor = "rgba(245,158,11,0.65)";
        barLegit.style.background = "{PALETTE['amber']}";
        accLegit.style.color = "{PALETTE['amber']}";
        cardAtk.style.borderColor = "rgba(148,163,184,0.18)";
        barAtk.style.background = "{PALETTE['muted']}";
        accAtk.style.color = "{PALETTE['muted']}";
        outAtk.style.color = "{PALETTE['muted']}";
        outLegit.style.color = "{PALETTE['amber']}";
      }}
    }}

    msgEl.addEventListener("input", update);
    sigmaEl.addEventListener("input", update);
    pillZero.addEventListener("click", function() {{ sigmaEl.value = "0.0"; update(); }});
    pillGold.addEventListener("click", function() {{ sigmaEl.value = "1.5"; update(); }});
    pillOver.addEventListener("click", function() {{ sigmaEl.value = "9.0"; update(); }});
    update();
  }})();
  </script>
</div>
"""
    return HTML(html_block)


def build_qft_showdown_figure(showdown_data: dict) -> go.Figure:
    """
    Act 4 Grand Showdown: Side-by-side 8-qubit Qiskit QFT spectrum comparing
    RSA (a^x mod N: sharp constructive spikes) vs. LWE (A*s + e mod q: peaks melt into flat white noise).
    Locks a shared fixed Y-axis range across BOTH subplots and ALL sigma frames.
    """
    freqs = np.asarray(showdown_data["freqs"], dtype=np.int64).tolist()
    rsa_probs = np.asarray(showdown_data["rsa_probs"], dtype=np.float64)
    rsa_snr = float(showdown_data["rsa_snr"])
    rsa_ent = float(showdown_data["rsa_entropy_norm"])
    sigmas = np.asarray(showdown_data["sigmas"], dtype=np.float64)
    lwe_probs = np.asarray(showdown_data["lwe_probs"], dtype=np.float64)
    lwe_snrs = np.asarray(showdown_data["lwe_snrs"], dtype=np.float64)
    lwe_ents = np.asarray(showdown_data["lwe_entropies_norm"], dtype=np.float64)
    m_size = int(showdown_data["M"])
    q_lwe = int(showdown_data["q_lwe"])
    uniform_floor = 1.0 / float(m_size)

    shared_ymax = float(max(rsa_probs.max(), lwe_probs.max()) * 1.22)

    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=(
            "RSA Periodicity: Qiskit QFT Shatters 7ˣ mod 15",
            f"LWE Shield: Qiskit QFT on A·s + e (mod {q_lwe})",
        ),
        horizontal_spacing=0.09,
    )

    # Static RSA spectrum stems (trace 0) + glowing peak markers (trace 1)
    rsa_sx: list[int | None] = []
    rsa_sy: list[float | None] = []
    for k_bin, p_val in zip(freqs, rsa_probs.tolist()):
        if p_val > 1e-4:
            rsa_sx.extend([k_bin, k_bin, None])
            rsa_sy.extend([0.0, p_val, None])
    fig.add_trace(
        go.Scatter(
            x=rsa_sx,
            y=rsa_sy,
            mode="lines",
            name="RSA QFT |ψ(k)|² (Broken)",
            line={"color": PALETTE["cyan"], "width": 3.5},
            hovertemplate="k = %{x}<br>P(k) = %{y:.4f}<extra></extra>",
        ),
        row=1,
        col=1,
    )
    peak_mask = rsa_probs > 0.05
    fig.add_trace(
        go.Scatter(
            x=np.asarray(freqs, dtype=np.int64)[peak_mask].tolist(),
            y=rsa_probs[peak_mask].tolist(),
            mode="markers",
            name="RSA QFT Peaks",
            showlegend=False,
            marker={"size": 7, "color": PALETTE["cyan"], "line": {"color": "#ffffff", "width": 1.2}},
            hovertemplate="Peak k = %{x}<br>P(k) = %{y:.4f}<extra></extra>",
        ),
        row=1,
        col=1,
    )
    fig.add_hline(
        y=uniform_floor,
        line_dash="dot",
        line_color=PALETTE["muted"],
        annotation_text=f"White-Noise Floor (1/{m_size})",
        annotation_position="top right",
        annotation_font={"color": PALETTE["muted"], "size": 10},
        row=1,
        col=2,
    )

    def _lwe_trace(idx: int) -> list[go.BaseTraceType]:
        s_val = float(sigmas[idx])
        snr = float(lwe_snrs[idx])
        ent = float(lwe_ents[idx])
        is_flat = snr < 12.0 or ent > 0.85
        bar_col = PALETTE["emerald"] if is_flat else (PALETTE["amber"] if s_val > 0 else PALETTE["violet"])
        return [
            go.Bar(
                x=freqs,
                y=lwe_probs[idx].tolist(),
                name="LWE QFT |ψ(k)|²",
                marker={"color": bar_col, "line": {"width": 0}},
                xaxis="x2",
                yaxis="y2",
                hovertemplate="k = %{x}<br>P(k) = %{y:.4f}<extra></extra>",
            )
        ]

    init_idx = 0
    fig.add_trace(_lwe_trace(init_idx)[0], row=1, col=2)

    apply_quantum_dark_theme(
        fig,
        title="Act 4 — The Grand QFT Showdown: Shor's Spikes vs. Lattice Noise Melting (8-Qubit Qiskit QFT)",
        height=620,
    )
    fig.update_xaxes(title_text="QFT Frequency Bin k (0..255)", range=[-4, m_size + 4], row=1, col=1)
    fig.update_xaxes(title_text="QFT Frequency Bin k (0..255)", range=[-4, m_size + 4], row=1, col=2)
    fig.update_yaxes(
        title_text="Measurement Probability P(k)",
        range=[0.0, shared_ymax],
        autorange=False,
        row=1,
        col=1,
    )
    fig.update_yaxes(
        title_text="Measurement Probability P(k)",
        range=[0.0, shared_ymax],
        autorange=False,
        row=1,
        col=2,
    )

    base_annotations = list(fig.layout.annotations)
    rsa_badge = {
        "x": 0.44,
        "y": 0.94,
        "xref": "paper",
        "yref": "paper",
        "xanchor": "right",
        "yanchor": "top",
        "showarrow": False,
        "bgcolor": "#0a0f1f",
        "bordercolor": PALETTE["rose"],
        "borderwidth": 1,
        "borderpad": 6,
        "font": {"color": PALETTE["text"], "size": 11},
        "text": (
            f"<b style='color:{PALETTE['rose']}'>RSA BROKEN (Period r = 4)</b><br>"
            f"Peak-to-Noise SNR: <b>{rsa_snr:.1f}×</b><br>"
            f"Spectral Entropy: <b>{rsa_ent:.3f}</b>"
        ),
    }

    def _lwe_badge(idx: int) -> dict:
        s_val = float(sigmas[idx])
        snr = float(lwe_snrs[idx])
        ent = float(lwe_ents[idx])
        is_flat = snr < 12.0 or ent > 0.85
        col = PALETTE["emerald"] if is_flat else (PALETTE["amber"] if s_val > 0 else PALETTE["rose"])
        status = "QFT DEFEATED (Flat Noise)" if is_flat else ("HIDDEN PERIOD EXPOSED" if s_val == 0 else "PEAKS MELTING...")
        return {
            "x": 0.99,
            "y": 0.94,
            "xref": "paper",
            "yref": "paper",
            "xanchor": "right",
            "yanchor": "top",
            "showarrow": False,
            "bgcolor": "#0a0f1f",
            "bordercolor": col,
            "borderwidth": 1,
            "borderpad": 6,
            "font": {"color": PALETTE["text"], "size": 11},
            "text": (
                f"<b style='color:{col}'>{status} (σ = {s_val:.0f})</b><br>"
                f"Peak-to-Noise SNR: <b>{snr:.1f}×</b><br>"
                f"Spectral Entropy: <b>{ent:.3f}</b>"
            ),
        }

    locked_axes_layout = {
        "yaxis": {"range": [0.0, shared_ymax], "autorange": False},
        "yaxis2": {"range": [0.0, shared_ymax], "autorange": False},
    }

    frames = []
    slider_steps = []
    for idx, s_val in enumerate(sigmas):
        s_key = f"{float(s_val):.1f}"
        frames.append(
            go.Frame(
                name=s_key,
                data=_lwe_trace(idx),
                traces=[2],
                layout=go.Layout(
                    annotations=base_annotations + [rsa_badge, _lwe_badge(idx)],
                    **locked_axes_layout,
                ),
            )
        )
        slider_steps.append(
            {
                "label": f"σ={float(s_val):.0f}",
                "method": "animate",
                "args": [
                    [s_key],
                    {"frame": {"duration": 0, "redraw": True}, "mode": "immediate", "transition": {"duration": 0}},
                ],
            }
        )

    fig.frames = frames
    fig.update_layout(
        annotations=base_annotations + [rsa_badge, _lwe_badge(init_idx)],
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
                "bgcolor": "#0f172a",
                "bordercolor": "rgba(34, 211, 238, 0.35)",
                "borderwidth": 1,
                "font": {"color": PALETTE["text"], "size": 11},
                "pad": {"r": 8, "t": 4},
                "buttons": [
                    {
                        "label": "▶ Melt Peaks",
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
                "active": init_idx,
                "x": 0.26,
                "len": 0.74,
                "y": -0.18,
                "xanchor": "left",
                "yanchor": "top",
                "pad": {"t": 8, "b": 8},
                "ticklen": 4,
                "bgcolor": "#0f172a",
                "bordercolor": "rgba(148, 163, 184, 0.24)",
                "font": {"color": PALETTE["text"], "size": 11},
                "currentvalue": {"prefix": "LWE Phase Noise: ", "font": {"color": PALETTE["cyan"]}},
                "steps": slider_steps,
            }
        ],
    )
    return fig


def build_act3_act4_live_widget() -> widgets.VBox:
    """
    Live-kernel ipywidgets companion (continuous_update=False + widgets.Output()):
    Encrypts any custom Digital Twin telemetry string with Toy-Kyber and tests Gaussian Elimination mod q.
    """
    msg_input = widgets.Text(
        value=DEFAULT_ALERT_MSG,
        description="Telemetry:",
        placeholder="Enter alert string...",
    )
    sigma_slider = widgets.FloatSlider(
        value=1.5,
        min=0.0,
        max=10.0,
        step=0.5,
        description="Noise σ:",
        continuous_update=False,
        readout_format=".1f",
    )
    run_btn = widgets.Button(
        description="Encrypt & Attack",
        button_style="info",
    )
    out = widgets.Output()

    def _run_demo(_event=None):
        text_val = (msg_input.value or DEFAULT_ALERT_MSG)[:24]
        s_val = float(sigma_slider.value)
        demo = run_goldilocks_telemetry_demo(plaintext=text_val, sigma=s_val)
        zone_txt, zone_col = _zone_style(demo["zone_label"])

        res = np.asarray(demo["noise_residuals"], dtype=np.float64)
        q_val = int(demo["q"])
        quarter_q = float(demo["quarter_q"])
        pt_colors = [PALETTE["emerald"] if abs(v) < quarter_q else PALETTE["rose"] for v in res]

        fig = go.Figure(
            go.Scatter(
                x=list(range(len(res))),
                y=res.tolist(),
                mode="markers",
                marker={"size": 6, "color": pt_colors},
                name="Bit Noise Δⱼ",
            )
        )
        fig.add_hline(y=quarter_q, line_dash="dash", line_color=PALETTE["rose"])
        fig.add_hline(y=-quarter_q, line_dash="dash", line_color=PALETTE["rose"])
        apply_quantum_dark_theme(fig, title=f"Live Bit Residuals Δⱼ (σ = {s_val:.1f}, q = {q_val})", height=320)
        fig.update_xaxes(title_text="Bit Index")
        fig.update_yaxes(title_text="Noise Δⱼ", range=[-(q_val // 2) - 3, (q_val // 2) + 3])

        card_html = f"""
        <div style="background:#0a0f1f;border:1px solid {zone_col};
                    border-radius:12px;padding:12px 16px;margin-bottom:8px;
                    font-family:Inter,system-ui,sans-serif;color:{PALETTE['text']};">
          <div style="font-weight:700;color:{zone_col};margin-bottom:6px;">{html_lib.escape(zone_txt)}</div>
          <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-size:13px;">
            <div><b>Plaintext:</b> <code>{html_lib.escape(demo['plaintext'])}</code></div>
            <div><b>Cloud Twin:</b> <code>{html_lib.escape(demo['legit_text'])}</code> ({demo['legit_ber']*100:.1f}% BER)</div>
            <div><b>Attacker:</b> <code>{html_lib.escape(demo['attacker_text'])}</code> ({demo['attacker_ber']*100:.1f}% BER)</div>
          </div>
        </div>
        """
        with out:
            out.clear_output(wait=True)
            display(HTML(card_html))
            display(render_plotly(fig))

    sigma_slider.observe(_run_demo, names="value")
    run_btn.on_click(_run_demo)
    _run_demo()

    controls = widgets.HBox([msg_input, sigma_slider, run_btn])
    return widgets.VBox([controls, out])
