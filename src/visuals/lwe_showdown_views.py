"""Act 3 & Act 4 visualizations: Goldilocks LWE Noise Zones, Inline JS Mini-Kyber, and RSA-vs-LWE QFT Showdown."""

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
        return "ZONE 1: CRACKED (σ = 0 — Gaussian Elimination Breaks Key)", PALETTE["rose"]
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
            f"152-Bit Decryption Noise Residuals Δⱼ vs. ±q/4 Wall (±{quarter_q:.2f})",
            "Bit Error Rate (BER) Across Noise Regimes",
        ),
        horizontal_spacing=0.09,
    )

    # Panel 1 safe band & failure walls
    fig.add_hrect(
        y0=-quarter_q,
        y1=quarter_q,
        fillcolor="rgba(16, 185, 129, 0.09)",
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

    # Panel 2 regime shading
    sigma_max = float(max(sigmas.max(), 10.0))
    fig.add_vrect(
        x0=-0.35,
        x1=0.35,
        fillcolor="rgba(244, 63, 94, 0.11)",
        line_width=0,
        annotation_text="Cracked",
        annotation_position="top left",
        annotation_font={"color": PALETTE["rose"], "size": 10},
        row=1,
        col=2,
    )
    fig.add_vrect(
        x0=0.8,
        x1=3.2,
        fillcolor="rgba(16, 185, 129, 0.12)",
        line_width=0,
        annotation_text="Goldilocks",
        annotation_position="top",
        annotation_font={"color": PALETTE["emerald"], "size": 10},
        row=1,
        col=2,
    )
    fig.add_vrect(
        x0=8.0,
        x1=sigma_max + 0.5,
        fillcolor="rgba(245, 158, 11, 0.10)",
        line_width=0,
        annotation_text="Overflow",
        annotation_position="top right",
        annotation_font={"color": PALETTE["amber"], "size": 10},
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
                marker={"size": 5.5, "color": colors, "opacity": 0.88},
                hovertemplate="Bit %{x}<br>Δ = %{y:.0f}<extra></extra>",
            ),
            go.Scatter(
                x=[s_val, s_val],
                y=[-3.0, 62.0],
                mode="lines",
                name="Active σ",
                line={"color": PALETTE["cyan"], "width": 2.2, "dash": "dash"},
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
                    "line": {"color": "#ffffff", "width": 1.5},
                },
                showlegend=False,
            ),
        ]

    # Default initial index: closest to Goldilocks sigma=1.5 so first impression shows the ideal regime
    init_idx = int(np.argmin(np.abs(sigmas - 1.5)))
    init_dyn = _dynamic_traces(init_idx)
    fig.add_trace(init_dyn[0], row=1, col=1)
    fig.add_trace(init_dyn[1], row=1, col=2)
    fig.add_trace(init_dyn[2], row=1, col=2)

    apply_quantum_dark_theme(
        fig,
        title="Act 3 — Goldilocks LWE Noise: Protecting 'ALERT:OH2_TEMP_HIGH' (152 Bits)",
        height=540,
    )
    fig.update_xaxes(title_text="Message Bit Index (0..151)", range=[-3, n_bits + 2], row=1, col=1)
    fig.update_yaxes(title_text=f"Centered Noise Residual Δⱼ (mod {q_val})", range=[-half_q - 4, half_q + 4], row=1, col=1)
    fig.update_xaxes(title_text="LWE Noise Standard Deviation (σ)", range=[-0.4, sigma_max + 0.5], row=1, col=2)
    fig.update_yaxes(title_text="Bit Error Rate (%)", range=[-4, 62], row=1, col=2)

    base_annotations = list(fig.layout.annotations)

    def _status_annotation(demo: dict) -> dict:
        zone_txt, zone_col = _zone_style(demo["zone_label"])
        legit_preview = html_lib.escape(str(demo["legit_text"])[:22])
        atk_preview = html_lib.escape(str(demo["attacker_text"])[:22])
        return {
            "x": 0.5,
            "y": 1.13,
            "xref": "paper",
            "yref": "paper",
            "xanchor": "center",
            "yanchor": "bottom",
            "showarrow": False,
            "bgcolor": PALETTE["bg_panel"],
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
        margin={"l": 58, "r": 28, "t": 110, "b": 105},
        legend={"orientation": "h", "y": -0.32, "x": 0.0, "yanchor": "top"},
        updatemenus=[
            {
                "type": "buttons",
                "direction": "left",
                "x": 0.0,
                "y": -0.17,
                "xanchor": "left",
                "yanchor": "top",
                "bgcolor": PALETTE["bg_panel"],
                "bordercolor": PALETTE["grid"],
                "font": {"color": PALETTE["text"], "size": 11},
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
                "x": 0.18,
                "len": 0.80,
                "y": -0.14,
                "xanchor": "left",
                "yanchor": "top",
                "bgcolor": PALETTE["bg_panel"],
                "bordercolor": PALETTE["grid"],
                "font": {"color": PALETTE["text"], "size": 11},
                "currentvalue": {"prefix": "Noise σ = ", "font": {"color": PALETTE["cyan"]}},
                "steps": slider_steps,
            }
        ],
    )
    return fig


def build_mini_kyber_encryptor_html(sweep_data: dict | None = None) -> HTML:
    """
    Self-contained IIFE-scoped inline vanilla JS Toy-LWE (F_97) Mini-Kyber Encryptor
    with Gaussian Elimination attacker solver for Kaggle's static public viewer.
    """
    default_msg = DEFAULT_ALERT_MSG
    if sweep_data and sweep_data.get("demos"):
        default_msg = str(sweep_data["demos"][0].get("plaintext", DEFAULT_ALERT_MSG))[:19]
    escaped_msg = html_lib.escape(default_msg, quote=True)

    html_block = f"""
<div id="kyber-act3-root" style="background:{PALETTE['bg_canvas']};border:1px solid {PALETTE['grid']};border-radius:14px;padding:18px 20px;color:{PALETTE['text']};font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;max-width:980px;margin:8px auto;">
  <style>
    #kyber-act3-root * {{ box-sizing: border-box; }}
    #kyber-act3-root .ka3-header {{ display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:14px; }}
    #kyber-act3-root .ka3-title {{ font-size:16px;font-weight:700;color:{PALETTE['cyan']};margin:0; }}
    #kyber-act3-root .ka3-sub {{ font-size:12px;color:{PALETTE['muted']};margin:2px 0 0 0; }}
    #kyber-act3-root .ka3-badge {{ padding:6px 12px;border-radius:999px;font-size:12px;font-weight:700;border:1px solid transparent; }}
    #kyber-act3-root .ka3-controls {{ background:{PALETTE['bg_card']};border:1px solid {PALETTE['grid']};border-radius:10px;padding:14px;display:grid;grid-template-columns:1.1fr 1.2fr;gap:14px;align-items:center;margin-bottom:14px; }}
    @media (max-width:720px) {{ #kyber-act3-root .ka3-controls, #kyber-act3-root .ka3-grid {{ grid-template-columns:1fr !important; }} }}
    #kyber-act3-root label {{ font-size:12px;color:{PALETTE['muted']};display:block;margin-bottom:6px; }}
    #kyber-act3-root input[type="text"] {{ width:100%;background:{PALETTE['bg_panel']};color:{PALETTE['text']};border:1px solid {PALETTE['grid']};border-radius:8px;padding:8px 10px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13px; }}
    #kyber-act3-root input[type="range"] {{ width:100%;accent-color:{PALETTE['cyan']};cursor:pointer; }}
    #kyber-act3-root .ka3-pills {{ display:flex;flex-wrap:wrap;gap:8px;margin-top:8px; }}
    #kyber-act3-root .ka3-pill {{ background:{PALETTE['bg_panel']};color:{PALETTE['text']};border:1px solid {PALETTE['grid']};border-radius:999px;padding:5px 11px;font-size:11px;font-weight:600;cursor:pointer;transition:all .15s; }}
    #kyber-act3-root .ka3-pill:hover {{ border-color:{PALETTE['cyan']}; }}
    #kyber-act3-root .ka3-grid {{ display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:12px; }}
    #kyber-act3-root .ka3-card {{ background:{PALETTE['bg_card']};border:1px solid {PALETTE['grid']};border-radius:10px;padding:12px; }}
    #kyber-act3-root .ka3-card-label {{ font-size:11px;text-transform:uppercase;letter-spacing:0.06em;color:{PALETTE['muted']};margin-bottom:6px; }}
    #kyber-act3-root .ka3-payload {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:14px;font-weight:700;word-break:break-all;min-height:24px;padding:6px 8px;background:{PALETTE['bg_canvas']};border-radius:6px;border:1px solid {PALETTE['grid']}; }}
    #kyber-act3-root .ka3-meta {{ font-size:11px;color:{PALETTE['muted']};margin-top:6px; }}
    #kyber-act3-root .ka3-footer {{ display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;font-size:11px;color:{PALETTE['muted']};background:{PALETTE['bg_card']};border:1px solid {PALETTE['grid']};border-radius:8px;padding:9px 12px; }}
  </style>

  <div class="ka3-header">
    <div>
      <h4 class="ka3-title">Live Toy-Kyber Telemetry Encryptor (LWE over 𝔽₉₇, n=8, m=12)</h4>
      <p class="ka3-sub">Smart Factory Overhead Line 2 · 3D Spatial Digital Twin Stream · 13-min Downtime Cost: ₹75 Lakhs</p>
    </div>
    <span id="kyber-act3-downtime-badge" class="ka3-badge">INITIALIZING...</span>
  </div>

  <div class="ka3-controls">
    <div>
      <label for="kyber-act3-msg">Factory Sensor Plaintext (max 19 chars):</label>
      <input id="kyber-act3-msg" type="text" maxlength="19" value="{escaped_msg}" />
      <div class="ka3-pills">
        <button type="button" class="ka3-pill" id="kyber-act3-pill-zero">Cracked (σ = 0.0)</button>
        <button type="button" class="ka3-pill" id="kyber-act3-pill-gold">Goldilocks (σ = 1.5)</button>
        <button type="button" class="ka3-pill" id="kyber-act3-pill-over">Overflow (σ = 9.0)</button>
      </div>
    </div>
    <div>
      <label for="kyber-act3-sigma">
        LWE Error Noise σ: <strong id="kyber-act3-sigma-val" style="color:{PALETTE['cyan']};">1.5</strong>
        <span style="color:{PALETTE['muted']};"> (Failure threshold wall q/4 = 24.25)</span>
      </label>
      <input id="kyber-act3-sigma" type="range" min="0.0" max="10.0" step="0.1" value="1.5" />
      <div id="kyber-act3-zone-caption" style="font-size:12px;margin-top:6px;font-weight:600;"></div>
    </div>
  </div>

  <div class="ka3-grid">
    <div class="ka3-card">
      <div class="ka3-card-label" style="color:{PALETTE['cyan']};">1. Factory Sensor Plaintext</div>
      <div id="kyber-act3-out-orig" class="ka3-payload"></div>
      <div id="kyber-act3-meta-orig" class="ka3-meta"></div>
    </div>
    <div class="ka3-card">
      <div class="ka3-card-label" style="color:{PALETTE['emerald']};">2. Cloud 3D Twin Decrypted</div>
      <div id="kyber-act3-out-legit" class="ka3-payload"></div>
      <div id="kyber-act3-meta-legit" class="ka3-meta"></div>
    </div>
    <div class="ka3-card">
      <div class="ka3-card-label" style="color:{PALETTE['rose']};">3. Attacker (Gauss-Elim mod 97)</div>
      <div id="kyber-act3-out-atk" class="ka3-payload"></div>
      <div id="kyber-act3-meta-atk" class="ka3-meta"></div>
    </div>
  </div>

  <div class="ka3-footer">
    <span id="kyber-act3-vec-s"></span>
    <span id="kyber-act3-vec-shat"></span>
    <span id="kyber-act3-max-delta"></span>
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

    // Fixed invertible A (12x8) mod 97 and secret s in {{-1,0,1}}^8 (||s||_1 = 4)
    const A = (function() {{
      const rng = makeRng(4201);
      const mat = [];
      for (let i = 0; i < M; i++) {{
        const row = [];
        for (let j = 0; j < N; j++) row.push(Math.floor(rng() * Q));
        mat.push(row);
      }}
      // Ensure top 8x8 diagonal dominance mod 97 if ever singular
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
      let out = "";
      for (let i = 0; i + 7 < bits.length; i += 8) {{
        let val = 0;
        for (let b = 0; b < 8; b++) val = (val << 1) | (bits[i + b] & 1);
        out += (val >= 32 && val <= 126) ? String.fromCharCode(val) : "\\uFFFD";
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

    const outOrig = document.getElementById("kyber-act3-out-orig");
    const metaOrig = document.getElementById("kyber-act3-meta-orig");
    const outLegit = document.getElementById("kyber-act3-out-legit");
    const metaLegit = document.getElementById("kyber-act3-meta-legit");
    const outAtk = document.getElementById("kyber-act3-out-atk");
    const metaAtk = document.getElementById("kyber-act3-meta-atk");
    const vecSEl = document.getElementById("kyber-act3-vec-s");
    const vecSHatEl = document.getElementById("kyber-act3-vec-shat");
    const maxDeltaEl = document.getElementById("kyber-act3-max-delta");

    function update() {{
      const msg = (msgEl.value || "{escaped_msg}").slice(0, 19);
      const sigma = parseFloat(sigmaEl.value);
      sigmaValEl.textContent = sigma.toFixed(1);

      const res = runSimulation(msg, sigma);
      outOrig.textContent = msg;
      metaOrig.textContent = res.nBits + " bits · Line OH2 Sensor";

      outLegit.textContent = res.legitText;
      metaLegit.textContent = "Bit errors: " + res.legitErr + "/" + res.nBits + " (" + (res.legitBer * 100).toFixed(1) + "% BER)";

      outAtk.textContent = res.atkText;
      metaAtk.textContent = "Bit errors: " + res.atkErr + "/" + res.nBits + " (" + (res.atkBer * 100).toFixed(1) + "% BER)";

      vecSEl.textContent = "True s = [" + S_SECRET.join(", ") + "]";
      vecSHatEl.textContent = "Attacker ŝ = [" + res.sHat.join(", ") + "]";
      maxDeltaEl.textContent = "Max |Δ| = " + res.maxDelta + " / 24.25";

      if (sigma === 0) {{
        zoneCapEl.textContent = "Zone 1: Zero Noise — Attacker solves A·s ≡ t (mod 97) cleanly!";
        zoneCapEl.style.color = "{PALETTE['rose']}";
        badgeEl.textContent = "BREACHED · ₹75L Line OH2 Risk";
        badgeEl.style.background = "rgba(244,63,94,0.16)";
        badgeEl.style.color = "{PALETTE['rose']}";
        badgeEl.style.borderColor = "{PALETTE['rose']}";
      }} else if (res.legitBer === 0 && res.atkBer > 0.25) {{
        zoneCapEl.textContent = "Zone 2: Goldilocks — Twin reads 100% clean; attacker gets random noise!";
        zoneCapEl.style.color = "{PALETTE['emerald']}";
        badgeEl.textContent = "SHIELDED · Twin Safe · ₹75L Protected";
        badgeEl.style.background = "rgba(16,185,129,0.16)";
        badgeEl.style.color = "{PALETTE['emerald']}";
        badgeEl.style.borderColor = "{PALETTE['emerald']}";
      }} else {{
        zoneCapEl.textContent = "Zone 3: Noise Overflow — |Δ| crossed ±q/4 wall, corrupting Twin telemetry!";
        zoneCapEl.style.color = "{PALETTE['amber']}";
        badgeEl.textContent = "TELEMETRY CORRUPTED · Alert Lost";
        badgeEl.style.background = "rgba(245,158,11,0.16)";
        badgeEl.style.color = "{PALETTE['amber']}";
        badgeEl.style.borderColor = "{PALETTE['amber']}";
      }}
    }}

    msgEl.addEventListener("input", update);
    sigmaEl.addEventListener("input", update);
    document.getElementById("kyber-act3-pill-zero").addEventListener("click", function() {{ sigmaEl.value = "0.0"; update(); }});
    document.getElementById("kyber-act3-pill-gold").addEventListener("click", function() {{ sigmaEl.value = "1.5"; update(); }});
    document.getElementById("kyber-act3-pill-over").addEventListener("click", function() {{ sigmaEl.value = "9.0"; update(); }});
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

    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=(
            "RSA Periodicity: Qiskit QFT Shatters 7ˣ mod 15",
            f"LWE Shield: Qiskit QFT on A·s + e (mod {q_lwe})",
        ),
        horizontal_spacing=0.08,
    )

    # Static RSA spectrum trace 0
    fig.add_trace(
        go.Bar(
            x=freqs,
            y=rsa_probs.tolist(),
            name="RSA QFT |ψ(k)|² (Broken)",
            marker={"color": PALETTE["cyan"], "line": {"width": 0}},
            hovertemplate="k = %{x}<br>P(k) = %{y:.4f}<extra></extra>",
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

    y_max = float(max(rsa_probs.max(), lwe_probs.max()) * 1.18)

    def _lwe_trace(idx: int) -> list[go.BaseTraceType]:
        s_val = float(sigmas[idx])
        probs = lwe_probs[idx]
        bar_col = PALETTE["violet"] if s_val <= 2.0 else (PALETTE["amber"] if s_val < 12.0 else PALETTE["emerald"])
        return [
            go.Bar(
                x=freqs,
                y=probs.tolist(),
                name="LWE QFT |ψ(k)|²",
                marker={"color": bar_col, "line": {"width": 0}},
                hovertemplate="k = %{x}<br>P(k) = %{y:.4f}<extra></extra>",
            )
        ]

    init_idx = 0
    fig.add_trace(_lwe_trace(init_idx)[0], row=1, col=2)

    apply_quantum_dark_theme(
        fig,
        title="Act 4 — The Grand QFT Showdown: Shor's Spikes vs. Lattice Noise Melting (8-Qubit Qiskit QFT)",
        height=520,
    )
    fig.update_xaxes(title_text="QFT Frequency Bin k (0..255)", row=1, col=1)
    fig.update_xaxes(title_text="QFT Frequency Bin k (0..255)", row=1, col=2)
    fig.update_yaxes(title_text="Measurement Probability P(k)", range=[0.0, y_max], row=1, col=1)
    fig.update_yaxes(title_text="Measurement Probability P(k)", range=[0.0, y_max], row=1, col=2)

    base_annotations = list(fig.layout.annotations)
    rsa_badge = {
        "x": 0.22,
        "y": 0.94,
        "xref": "paper",
        "yref": "paper",
        "xanchor": "center",
        "yanchor": "top",
        "showarrow": False,
        "bgcolor": PALETTE["bg_panel"],
        "bordercolor": PALETTE["rose"],
        "borderwidth": 1,
        "borderpad": 5,
        "font": {"color": PALETTE["text"], "size": 11},
        "text": (
            f"<b style='color:{PALETTE['rose']}'>RSA BROKEN</b><br>"
            f"Peak-to-Noise SNR: <b>{rsa_snr:.1f}×</b><br>"
            f"Spectral Entropy: <b>{rsa_ent:.3f}</b>"
        ),
    }

    def _lwe_badge(idx: int) -> dict:
        s_val = float(sigmas[idx])
        snr = float(lwe_snrs[idx])
        ent = float(lwe_ents[idx])
        is_flat = snr < 6.0 or ent > 0.85
        col = PALETTE["emerald"] if is_flat else (PALETTE["amber"] if s_val > 0 else PALETTE["rose"])
        status = "QFT DEFEATED (Flat Noise)" if is_flat else ("HIDDEN PERIOD EXPOSED" if s_val == 0 else "MELTING PEAKS...")
        return {
            "x": 0.78,
            "y": 0.94,
            "xref": "paper",
            "yref": "paper",
            "xanchor": "center",
            "yanchor": "top",
            "showarrow": False,
            "bgcolor": PALETTE["bg_panel"],
            "bordercolor": col,
            "borderwidth": 1,
            "borderpad": 5,
            "font": {"color": PALETTE["text"], "size": 11},
            "text": (
                f"<b style='color:{col}'>{status} (σ = {s_val:.0f})</b><br>"
                f"Peak-to-Noise SNR: <b>{snr:.1f}×</b><br>"
                f"Spectral Entropy: <b>{ent:.3f}</b>"
            ),
        }

    frames = []
    slider_steps = []
    for idx, s_val in enumerate(sigmas):
        s_key = f"{float(s_val):.1f}"
        frames.append(
            go.Frame(
                name=s_key,
                data=_lwe_trace(idx),
                traces=[1],
                layout=go.Layout(annotations=base_annotations + [rsa_badge, _lwe_badge(idx)]),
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
        margin={"l": 56, "r": 24, "t": 84, "b": 100},
        legend={"orientation": "h", "y": 1.03, "x": 0.0, "yanchor": "bottom"},
        updatemenus=[
            {
                "type": "buttons",
                "direction": "left",
                "x": 0.0,
                "y": -0.17,
                "xanchor": "left",
                "yanchor": "top",
                "bgcolor": PALETTE["bg_panel"],
                "bordercolor": PALETTE["grid"],
                "font": {"color": PALETTE["text"], "size": 11},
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
                "x": 0.18,
                "len": 0.80,
                "y": -0.14,
                "xanchor": "left",
                "yanchor": "top",
                "bgcolor": PALETTE["bg_panel"],
                "bordercolor": PALETTE["grid"],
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
        <div style="background:{PALETTE['bg_card']};border:1px solid {zone_col};
                    border-radius:10px;padding:12px 16px;margin-bottom:8px;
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
