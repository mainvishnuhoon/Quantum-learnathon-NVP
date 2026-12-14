"""Static editorial web app builder for Vercel deployment (`webapp/index.html`).

Integrates:
- Member V's Qiskit & Lattice/LWE math engine (`src/math_engine/*`)
- Member N's Swiss Precision visuals & Mini-Kyber telemetry console (`src/visuals/*`)
- Member P's narrative chapters, collapsible proofs & Act 5 games (`src/content/narrative.py`, `src/visuals/games.py`)
"""

from __future__ import annotations

import os
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.content.narrative import (  # noqa: E402
    get_act_intro_html,
    get_act_math_dropdown_html,
    get_closing_summary_html,
)
from src.math_engine.lattice_svp import (  # noqa: E402
    compute_dimension_escalation,
    get_preset_good_basis,
    lll_reduce_with_steps,
    scramble_basis,
)
from src.math_engine.lwe_kyber import (  # noqa: E402
    run_qft_showdown,
    sweep_mini_kyber_noise,
)
from src.math_engine.shor_qft import (  # noqa: E402
    compute_phase_wheel,
    precompute_bloch_sweep,
    run_shor_qft_spectrum,
)
from src.visuals.games import (  # noqa: E402
    build_crack_the_lattice_html,
    build_knowledge_check_html,
)
from src.visuals.lattice_views import (  # noqa: E402
    build_2d_lattice_scrambler_figure,
    build_3d_svp_lattice_figure,
    build_dimension_escalation_figure,
    build_lll_steps_figure,
)
from src.visuals.lwe_showdown_views import (  # noqa: E402
    build_lwe_noise_zones_figure,
    build_mini_kyber_encryptor_html,
    build_qft_showdown_figure,
)
from src.visuals.shor_views import (  # noqa: E402
    build_bloch_sphere_figure,
    build_shor_phase_wheel_figure,
)
from src.visuals.theme import PALETTE, PLOTLY_DARK_CSS  # noqa: E402

GITHUB_REPO_URL = "https://github.com/mainvishnuhoon/Quantum-learnathon-NVP"
KAGGLE_NOTEBOOK_URL = "https://www.kaggle.com/code/pragadeeshr25bce5702/pqc-visual-tutorial"
PLOTLY_CDN_URL = "https://cdn.plot.ly/plotly-4.1.1.min.js"


def _fig_div(fig) -> str:
    """Renders a Plotly Figure cleanly with shared CDN plotly.js and auto_play=False."""
    return fig.to_html(
        full_html=False,
        include_plotlyjs=False,
        auto_play=False,
        config={"responsive": True, "displaylogo": False, "displayModeBar": True},
    )


def _as_str(obj) -> str:
    return obj.data if hasattr(obj, "data") else str(obj)


def build_webapp() -> Path:
    """Computes real math outputs and builds standalone `webapp/index.html`."""
    # Act 0 & Act 1
    bloch_sweep = precompute_bloch_sweep()
    fig_bloch = build_bloch_sphere_figure(bloch_sweep)

    shor_res = run_shor_qft_spectrum(N=15, a=7, n_count=8)
    phase_wheel = compute_phase_wheel(shor_res["collapsed_xs"], shor_res["M"])
    fig_phase_wheel = build_shor_phase_wheel_figure(shor_res, phase_wheel, k_step=4)

    # Act 2
    fig_2d_lat = build_2d_lattice_scrambler_figure()
    fig_3d_lat = build_3d_svp_lattice_figure(scramble_level=2)
    bad_2d = scramble_basis(get_preset_good_basis(2), scramble_level=3)["bad_basis"]
    fig_lll = build_lll_steps_figure(lll_reduce_with_steps(bad_2d))
    fig_esc = build_dimension_escalation_figure(compute_dimension_escalation())

    # Act 3 & Act 4
    kyber_sweep = sweep_mini_kyber_noise()
    fig_lwe_zones = build_lwe_noise_zones_figure(kyber_sweep)
    kyber_console_html = _as_str(build_mini_kyber_encryptor_html(kyber_sweep))
    fig_showdown = build_qft_showdown_figure(run_qft_showdown())

    # Act 5 & Member P Narrative
    game_html = _as_str(build_crack_the_lattice_html())
    quiz_html = _as_str(build_knowledge_check_html())
    closing_html = _as_str(get_closing_summary_html())

    acts_html = f"""
    <section id="act-0" class="chapter">
      <header class="chapter-head">
        <span class="chapter-num">00</span>
        <div>
          <h2>Quantum Superposition &amp; Phase Interference</h2>
          <p class="chapter-lead">A 30-second Qiskit Bloch sphere primer before modular arithmetic.</p>
        </div>
      </header>
      <div class="narrative-wrap">{get_act_intro_html(0)}</div>
      <div class="instrument-frame">{_fig_div(fig_bloch)}</div>
      <div class="proof-wrap">{get_act_math_dropdown_html(0)}</div>
    </section>

    <section id="act-1" class="chapter">
      <header class="chapter-head">
        <span class="chapter-num">01</span>
        <div>
          <h2>The Threat: Shor's QFT &amp; Phase Wheel Resonance</h2>
          <p class="chapter-lead">How an 8-qubit Quantum Fourier Transform extracts RSA periods in polynomial time.</p>
        </div>
      </header>
      <div class="narrative-wrap">{get_act_intro_html(1)}</div>
      <div class="instrument-frame">{_fig_div(fig_phase_wheel)}</div>
      <div class="proof-wrap">{get_act_math_dropdown_html(1)}</div>
    </section>

    <section id="act-2" class="chapter">
      <header class="chapter-head">
        <span class="chapter-num">02</span>
        <div>
          <h2>The Shield: 2D/3D Lattices, SVP &amp; ML-KEM Scaling</h2>
          <p class="chapter-lead">Unimodular basis scrambling, Babai rounding collapse, LLL recovery, and 768-dimensional hardness.</p>
        </div>
      </header>
      <div class="narrative-wrap">{get_act_intro_html(2)}</div>
      <div class="instrument-frame">{_fig_div(fig_2d_lat)}</div>
      <div class="instrument-frame">{_fig_div(fig_3d_lat)}</div>
      <div class="instrument-frame">{_fig_div(fig_lll)}</div>
      <div class="instrument-frame">{_fig_div(fig_esc)}</div>
      <div class="proof-wrap">{get_act_math_dropdown_html(2)}</div>
    </section>

    <section id="act-3" class="chapter">
      <header class="chapter-head">
        <span class="chapter-num">03</span>
        <div>
          <h2>LWE &amp; Mini-Kyber: Goldilocks Noise Telemetry</h2>
          <p class="chapter-lead">Protecting <code>ALERT:OH2_TEMP_HIGH</code> over &#x1D53D;<sub>97</sub> inside the &plusmn;q/4 decoding margin.</p>
        </div>
      </header>
      <div class="narrative-wrap">{get_act_intro_html(3)}</div>
      <div class="instrument-frame">{_fig_div(fig_lwe_zones)}</div>
      <div class="console-wrap">{kyber_console_html}</div>
      <div class="proof-wrap">{get_act_math_dropdown_html(3)}</div>
    </section>

    <section id="act-4" class="chapter">
      <header class="chapter-head">
        <span class="chapter-num">04</span>
        <div>
          <h2>The Grand Showdown: RSA vs. LWE Qiskit QFT</h2>
          <p class="chapter-lead">Side-by-side 8-qubit QFT spectra on a locked probability axis.</p>
        </div>
      </header>
      <div class="narrative-wrap">{get_act_intro_html(4)}</div>
      <div class="instrument-frame">{_fig_div(fig_showdown)}</div>
      <div class="proof-wrap">{get_act_math_dropdown_html(4)}</div>
    </section>

    <section id="act-5" class="chapter">
      <header class="chapter-head">
        <span class="chapter-num">05</span>
        <div>
          <h2>Interactive Verification &amp; Migration Summary</h2>
          <p class="chapter-lead">Hands-on lattice challenge, concept check, and NIST FIPS 203 takeaway.</p>
        </div>
      </header>
      <div class="narrative-wrap">{get_act_intro_html(5)}</div>
      <div class="game-wrap">{game_html}</div>
      <div class="game-wrap">{quiz_html}</div>
      <div class="narrative-wrap">{closing_html}</div>
    </section>
    """

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Shor's QFT vs. Quantum-Safe Lattices — Securing Cloud 3D Digital Twins</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
  <script src="{PLOTLY_CDN_URL}"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
  {PLOTLY_DARK_CSS}
  <style>
    :root {{
      --obs-bg: {PALETTE["bg_canvas"]};
      --obs-surface: {PALETTE["bg_card"]};
      --obs-panel: {PALETTE["bg_panel"]};
      --obs-rule: rgba(255, 255, 255, 0.09);
      --obs-bone: {PALETTE["text"]};
      --obs-pewter: {PALETTE["muted"]};
      --obs-cobalt: {PALETTE["cyan"]};
      --obs-vermilion: {PALETTE["rose"]};
      --obs-emerald: {PALETTE["emerald"]};
      --obs-amber: {PALETTE["amber"]};
      --font-serif: "Instrument Serif", Georgia, "Times New Roman", serif;
      --font-sans: "IBM Plex Sans", system-ui, -apple-system, Segoe UI, sans-serif;
      --font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
    }}

    *, *::before, *::after {{ box-sizing: border-box; }}
    html {{
      scroll-behavior: smooth;
      background: var(--obs-bg);
      color: var(--obs-bone);
    }}
    body {{
      margin: 0;
      background: var(--obs-bg);
      color: var(--obs-bone);
      font-family: var(--font-sans);
      font-size: 15px;
      line-height: 1.65;
      -webkit-font-smoothing: antialiased;
    }}
    ::selection {{ background: rgba(91, 164, 245, 0.28); color: var(--obs-bone); }}
    :focus-visible {{ outline: 2px solid var(--obs-cobalt); outline-offset: 2px; }}

    ::-webkit-scrollbar {{ width: 8px; height: 8px; }}
    ::-webkit-scrollbar-track {{ background: var(--obs-bg); }}
    ::-webkit-scrollbar-thumb {{ background: #262B35; border-radius: 4px; }}
    ::-webkit-scrollbar-thumb:hover {{ background: #38404F; }}

    .topbar {{
      position: sticky;
      top: 0;
      z-index: 50;
      background: rgba(14, 16, 19, 0.94);
      backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--obs-rule);
    }}
    .topbar-inner {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 12px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      flex-wrap: wrap;
    }}
    .brand {{
      font-family: var(--font-mono);
      font-size: 12px;
      font-weight: 600;
      letter-spacing: 0.08em;
      color: var(--obs-bone);
      font-variant-numeric: tabular-nums;
    }}
    .chapter-nav {{
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }}
    .chapter-nav a {{
      font-family: var(--font-mono);
      font-variant-numeric: tabular-nums;
      font-size: 12px;
      color: var(--obs-pewter);
      text-decoration: none;
      padding: 4px 8px;
      border-radius: 4px;
      transition: color 0.15s ease, background 0.15s ease;
    }}
    .chapter-nav a:hover {{
      color: var(--obs-bone);
      background: var(--obs-surface);
    }}
    .ext-links {{
      display: flex;
      align-items: center;
      gap: 18px;
    }}
    .ext-links a {{
      font-family: var(--font-mono);
      font-size: 12px;
      color: var(--obs-cobalt);
      text-decoration: none;
      text-underline-offset: 4px;
    }}
    .ext-links a:hover {{ text-decoration: underline; }}

    #webapp-root {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 48px 24px 72px;
    }}

    .hero {{
      padding-bottom: 40px;
      border-bottom: 1px solid var(--obs-rule);
    }}
    .hero-meta {{
      font-family: var(--font-mono);
      font-size: 11.5px;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--obs-pewter);
      margin-bottom: 14px;
    }}
    .hero h1 {{
      font-family: var(--font-serif);
      font-weight: 400;
      font-size: clamp(2.4rem, 5.2vw, 4.3rem);
      line-height: 1.05;
      letter-spacing: -0.02em;
      color: var(--obs-bone);
      margin: 0 0 18px;
      max-width: 24ch;
    }}
    .hero-lede {{
      max-width: 66ch;
      font-size: 16.5px;
      line-height: 1.6;
      color: var(--obs-pewter);
      margin: 0 0 32px;
    }}
    .hero-lede code {{
      font-family: var(--font-mono);
      font-size: 13.5px;
      color: var(--obs-amber);
      background: var(--obs-surface);
      padding: 2px 6px;
      border-radius: 3px;
      border: 1px solid var(--obs-rule);
    }}

    .brief-grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      border-top: 1px solid var(--obs-rule);
      border-bottom: 1px solid var(--obs-rule);
      background: var(--obs-surface);
    }}
    .brief-col {{
      padding: 22px 24px;
    }}
    .brief-col:first-child {{
      border-right: 1px solid var(--obs-rule);
    }}
    .brief-col h3 {{
      font-family: var(--font-mono);
      font-size: 11.5px;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--obs-cobalt);
      margin: 0 0 10px;
    }}
    .brief-col p {{
      margin: 0;
      max-width: 66ch;
      font-size: 14px;
      line-height: 1.62;
      color: var(--obs-bone);
    }}
    .brief-col strong {{ color: #ffffff; font-weight: 600; }}

    .chapter {{
      padding: 52px 0 28px;
      border-bottom: 1px solid var(--obs-rule);
      scroll-margin-top: 64px;
    }}
    .chapter:last-of-type {{ border-bottom: none; }}
    .chapter-head {{
      display: flex;
      align-items: baseline;
      gap: 18px;
      margin-bottom: 20px;
    }}
    .chapter-num {{
      font-family: var(--font-mono);
      font-variant-numeric: tabular-nums;
      font-size: 13px;
      font-weight: 600;
      color: var(--obs-cobalt);
      min-width: 26px;
    }}
    .chapter-head h2 {{
      font-family: var(--font-serif);
      font-weight: 400;
      font-size: clamp(1.75rem, 3vw, 2.35rem);
      line-height: 1.15;
      letter-spacing: -0.01em;
      margin: 0;
      color: var(--obs-bone);
    }}
    .chapter-lead {{
      margin: 6px 0 0;
      font-size: 14.5px;
      color: var(--obs-pewter);
      max-width: 66ch;
    }}
    .chapter-lead code {{
      font-family: var(--font-mono);
      font-size: 12.5px;
      color: var(--obs-amber);
    }}

    .instrument-frame {{
      background: var(--obs-bg);
      border: 1px solid var(--obs-rule);
      border-radius: 6px;
      padding: 12px;
      margin: 20px 0;
    }}
    .console-wrap {{
      margin: 22px 0;
    }}
    .narrative-wrap, .proof-wrap, .game-wrap {{
      margin: 16px 0;
    }}

    /* Scoped harmonization of Member P's narrative & Act 5 game modules (no edits to P's files) */
    #webapp-root .pqc-scope {{
      --bg: var(--obs-bg);
      --card: var(--obs-surface);
      --panel: var(--obs-panel);
      --line: var(--obs-rule);
      --text: var(--obs-bone);
      --muted: var(--obs-pewter);
      --cyan: var(--obs-cobalt);
      --violet: {PALETTE["violet"]};
      --fuchsia: {PALETTE["fuchsia"]};
      --amber: var(--obs-amber);
      --rose: var(--obs-vermilion);
      --emerald: var(--obs-emerald);
      font-family: var(--font-sans);
      background: transparent;
      padding: 0;
      border-radius: 0;
    }}
    #webapp-root .pqc-scope .pqc-act {{
      background: var(--obs-surface);
      border: 1px solid var(--obs-rule);
      border-radius: 6px;
      box-shadow: none;
      padding: 20px 24px;
    }}
    #webapp-root .pqc-scope .pqc-act-num {{
      display: none;
    }}
    #webapp-root .pqc-scope .pqc-act-head h2 {{
      font-family: var(--font-sans);
      font-size: 16px;
      font-weight: 600;
      color: var(--obs-bone);
    }}
    #webapp-root .pqc-scope .pqc-act-head p,
    #webapp-root .pqc-scope .pqc-analogy,
    #webapp-root .pqc-scope .pqc-details-body p {{
      max-width: 66ch;
    }}
    #webapp-root .pqc-scope .pqc-analogy {{
      border-left: 2px solid var(--obs-cobalt);
    }}
    #webapp-root .pqc-scope .pqc-card {{
      background: var(--obs-bg);
      border: 1px solid var(--obs-rule);
      border-radius: 4px;
    }}
    #webapp-root .pqc-scope .pqc-try {{
      background: var(--obs-bg);
      border: 1px solid var(--obs-rule);
      border-radius: 4px;
    }}
    #webapp-root .pqc-scope .pqc-badge {{
      border-radius: 4px;
      font-family: var(--font-mono);
      font-size: 11px;
    }}
    #webapp-root .pqc-scope .pqc-details {{
      background: var(--obs-surface);
      border: 1px solid var(--obs-rule);
      border-radius: 6px;
    }}
    #webapp-root .pqc-scope .pqc-details > summary {{
      font-family: var(--font-mono);
      font-size: 12.5px;
      font-weight: 500;
    }}
    #webapp-root .pqc-scope .pqc-scroll {{
      border-radius: 4px;
      border-color: var(--obs-rule);
    }}
    #webapp-root .pqc-scope .pqc-table th {{
      background: var(--obs-panel);
      font-family: var(--font-mono);
    }}

    #webapp-root #game-lattice-act5-1,
    #webapp-root #quiz-act5-1 {{
      --bg: var(--obs-bg);
      --card: var(--obs-surface);
      --panel: var(--obs-panel);
      --line: var(--obs-rule);
      --text: var(--obs-bone);
      --muted: var(--obs-pewter);
      --cyan: var(--obs-cobalt);
      --violet: {PALETTE["violet"]};
      --amber: var(--obs-amber);
      --rose: var(--obs-vermilion);
      --emerald: var(--obs-emerald);
      font-family: var(--font-sans);
      background: var(--obs-surface);
      border: 1px solid var(--obs-rule);
      border-radius: 6px;
      box-shadow: none;
    }}
    #webapp-root #game-lattice-act5-1 .gl-kicker {{
      display: none;
    }}
    #webapp-root #game-lattice-act5-1 .gl-pill,
    #webapp-root #quiz-act5-1 .qz-pill {{
      border-radius: 4px;
      font-family: var(--font-mono);
      font-variant-numeric: tabular-nums;
    }}
    #webapp-root #game-lattice-act5-1 .gl-btn,
    #webapp-root #game-lattice-act5-1 .gl-basis,
    #webapp-root #quiz-act5-1 .qz-opt {{
      border-radius: 4px;
    }}

    .site-footer {{
      border-top: 1px solid var(--obs-rule);
      padding-top: 24px;
      margin-top: 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      font-family: var(--font-mono);
      font-size: 12px;
      color: var(--obs-pewter);
    }}
    .site-footer a {{
      color: var(--obs-cobalt);
      text-decoration: none;
    }}
    .site-footer a:hover {{ text-decoration: underline; }}

    @media (max-width: 780px) {{
      .brief-grid {{ grid-template-columns: 1fr; }}
      .brief-col:first-child {{ border-right: none; border-bottom: 1px solid var(--obs-rule); }}
      .chapter-head {{ flex-direction: column; gap: 4px; }}
    }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand">PQC · TRACK 04 · INTRINO × VIT SCOPE</div>
      <nav class="chapter-nav" aria-label="Chapters">
        <a href="#act-0">00</a>
        <a href="#act-1">01</a>
        <a href="#act-2">02</a>
        <a href="#act-3">03</a>
        <a href="#act-4">04</a>
        <a href="#act-5">05</a>
      </nav>
      <div class="ext-links">
        <a href="{GITHUB_REPO_URL}" target="_blank" rel="noopener">GitHub Repo ↗</a>
        <a href="{KAGGLE_NOTEBOOK_URL}" target="_blank" rel="noopener">Kaggle Notebook ↗</a>
      </div>
    </div>
  </header>

  <main id="webapp-root">
    <section class="hero">
      <h1>Shor's QFT vs. Quantum-Safe Lattices</h1>
      <p class="hero-lede">
        <em>Two Frontiers, One New Dimension</em> &mdash; How cloud-hosted 3D Spatial Digital Twins and AI factory
        anomaly detectors protect real-time telemetry (<code>ALERT:OH2_TEMP_HIGH</code>, where 13 minutes of
        unscheduled downtime costs &#8377;75 Lakhs) against polynomial-time quantum decryption using NIST FIPS 203 ML-KEM lattices.
      </p>

      <div class="brief-grid">
        <div class="brief-col">
          <h3>01 · Why Quantum Computing Changes Security</h3>
          <p>
            Classical supercomputers cannot factor RSA-2048 in feasible time, yet Shor's Quantum Fourier Transform (QFT)
            extracts modular periods in polynomial time. Cloud-streamed <strong>Digital Twin</strong>, <strong>Spatial
            Technologies</strong>, and <strong>AI</strong> telemetry recorded today faces a <strong>"Harvest Now,
            Decrypt Later"</strong> threat unless upgraded to <strong>Post-Quantum Lattice Cryptography</strong> (LWE / ML-KEM Kyber).
          </p>
        </div>
        <div class="brief-col">
          <h3>02 · Teaching Laypeople First via 3D Simulation</h3>
          <p>
            Quantum cryptography fails when taught as opaque equations first. Chapter 00 opens with a 30-second
            rotatable <strong>Qiskit 3D Bloch Sphere</strong> demonstrating superposition and wave interference
            visually—before introducing Shor's phase wheel, unimodular lattice geometry, Goldilocks LWE noise, and an
            8-qubit QFT showdown.
          </p>
        </div>
      </div>
    </section>

    {acts_html}

    <footer class="site-footer">
      <span>Team NVP · Quantum-Learn-A-Thon Track 04 · Built with Core Qiskit, Plotly &amp; Vanilla JS</span>
      <span>
        <a href="{GITHUB_REPO_URL}" target="_blank" rel="noopener">Source Repository</a> ·
        <a href="{KAGGLE_NOTEBOOK_URL}" target="_blank" rel="noopener">Executable Notebook</a>
      </span>
    </footer>
  </main>

  <script>
    document.addEventListener("DOMContentLoaded", function () {{
      if (typeof renderMathInElement === "function") {{
        renderMathInElement(document.getElementById("webapp-root"), {{
          delimiters: [
            {{ left: "$$", right: "$$", display: true }},
            {{ left: "\\\\[", right: "\\\\]", display: true }},
            {{ left: "$", right: "$", display: false }},
            {{ left: "\\\\(", right: "\\\\)", display: false }}
          ],
          throwOnError: false
        }});
      }}
    }});
  </script>
</body>
</html>
"""

    out_dir = REPO_ROOT / "webapp"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "index.html"
    out_file.write_text(html_doc, encoding="utf-8")
    return out_file


if __name__ == "__main__":
    out_path = build_webapp()
    size_kb = os.path.getsize(out_path) / 1024.0
    print(f"WEBAPP GENERATED: {out_path} ({size_kb:.1f} KB)")
