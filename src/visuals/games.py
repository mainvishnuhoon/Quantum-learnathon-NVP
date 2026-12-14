"""Act 5 mini-games: "Crack the Lattice" and the 3-question knowledge check.

Owner: Member P (``feat/content-p``). See ``HANDOFF.md`` section 5.5.

Primary outputs are self-contained HTML strings (``<style>`` + ``<canvas>`` +
IIFE-scoped vanilla JS, no CDN, no ``go.FigureWidget``) so they keep working in
the saved Kaggle public viewer. ``build_act5_live_widget()`` is the optional
live-kernel ``ipywidgets`` fallback described in HANDOFF.md section 3.

Public API (contract from HANDOFF.md section 5.5)::

    build_crack_the_lattice_html() -> str
    build_knowledge_check_html() -> str

Optional companion (guardrail 2, "Live Edit / Voila")::

    build_act5_live_widget() -> "ipywidgets.Widget"
"""

from __future__ import annotations

import json
import math

import numpy as np

# Same lattice, two descriptions. ``_BAD_BASIS == U @ _GOOD_BASIS`` with the
# unimodular U below (det U = +1), so both bases generate identical points and
# share det = 15; only the Hadamard ratio differs. See HANDOFF.md section 5.3.
_UNIMODULAR_U = np.array([[10, 3], [3, 1]], dtype=np.int64)
_GOOD_BASIS = np.array([[4, 1], [1, 4]], dtype=np.int64)
_BAD_BASIS = np.array([[43, 22], [13, 7]], dtype=np.int64)

_TARGET = np.array([6.8, 5.1], dtype=np.float64)
_START_Z = (2, 1)
_LAMBDA1 = math.sqrt(17.0)          # shortest vector of both bases
_QUARTER_Q = 97 / 4.0               # 24.25 - Mini-Kyber decode wall
_ALERT_MSG = "ALERT:OH2_TEMP_HIGH"  # 19 ASCII chars = 152 bits
_PAYLOAD_BITS = 8 * len(_ALERT_MSG)

_BG = "#05060f"
_CARD = "#0b0e1e"
_PANEL = "#111633"
_LINE = "#1e264a"
_TEXT = "#f1f5f9"
_MUTED = "#94a3b8"
_CYAN = "#22d3ee"
_VIOLET = "#a855f7"
_AMBER = "#f59e0b"
_ROSE = "#f43f5e"
_EMERALD = "#10b981"

_FONT = '"Inter","Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif'
_MONO = '"JetBrains Mono","SFMono-Regular",Consolas,"Liberation Mono",monospace'


def _basis_info(matrix: np.ndarray) -> dict:
    """Determinant, Hadamard ratio and Babai rounding results for one basis."""
    basis = np.asarray(matrix, dtype=np.float64)
    if basis.shape == (2, 2):
        # Exact integer determinant for the 2D bases (avoids 15.000000000000002).
        det = float(
            int(matrix[0][0]) * int(matrix[1][1])
            - int(matrix[0][1]) * int(matrix[1][0])
        )
    else:
        det = float(np.linalg.det(basis))
    norms = np.linalg.norm(basis, axis=1)
    hadamard = float((abs(det) / float(np.prod(norms))) ** (1.0 / basis.shape[0]))

    coeffs_float = _TARGET @ np.linalg.inv(basis)
    coeffs = np.rint(coeffs_float).astype(np.int64)
    point = coeffs @ np.asarray(matrix, dtype=np.int64)
    distance = float(np.linalg.norm(point.astype(np.float64) - _TARGET))

    return {
        "matrix": [[int(v) for v in row] for row in matrix],
        "det": det,
        "hadamard": hadamard,
        "babai_coeffs": [int(coeffs[0]), int(coeffs[1])],
        "babai_point": [int(point[0]), int(point[1])],
        "babai_distance": distance,
    }


def _game_payload() -> dict:
    """Everything the canvas game needs, computed once with NumPy."""
    return {
        "lambda1": _LAMBDA1,
        "half_lambda1": _LAMBDA1 / 2.0,
        "quarter_q": _QUARTER_Q,
        "payload_bits": _PAYLOAD_BITS,
        "target": [float(_TARGET[0]), float(_TARGET[1])],
        "start": {"basis": "good", "z": list(_START_Z)},
        "bases": {
            "good": _basis_info(_GOOD_BASIS),
            "bad": _basis_info(_BAD_BASIS),
        },
    }


_GAME_STYLE = (
    "<style>\n"
    "#game-lattice-act5-1{--bg:" + _BG + ";--card:" + _CARD + ";--panel:" + _PANEL + ";"
    "--line:" + _LINE + ";--text:" + _TEXT + ";--muted:" + _MUTED + ";--cyan:" + _CYAN + ";"
    "--violet:" + _VIOLET + ";--amber:" + _AMBER + ";--rose:" + _ROSE + ";"
    "--emerald:" + _EMERALD + ";"
    "background:var(--bg);color:var(--text);border:1px solid var(--line);"
    "border-radius:16px;padding:16px;font-family:" + _FONT + ";font-size:14px;"
    "line-height:1.5;-webkit-font-smoothing:antialiased;}\n"
    "#game-lattice-act5-1 *{box-sizing:border-box;}\n"
    "#game-lattice-act5-1 h3,#game-lattice-act5-1 p{margin:0;}\n"
    "#game-lattice-act5-1 [hidden]{display:none !important;}\n"
    "#game-lattice-act5-1 .gl-head{display:flex;flex-wrap:wrap;align-items:center;"
    "gap:8px;margin-bottom:12px;}\n"
    "#game-lattice-act5-1 .gl-titles{flex:1 1 210px;min-width:0;}\n"
    "#game-lattice-act5-1 .gl-kicker{font-size:10.5px;letter-spacing:.16em;"
    "text-transform:uppercase;color:var(--cyan);font-weight:700;}\n"
    "#game-lattice-act5-1 .gl-title{font-size:19px;font-weight:800;"
    "letter-spacing:-.01em;color:#fff;}\n"
    "#game-lattice-act5-1 .gl-pill{font-size:11.5px;font-weight:600;"
    "border:1px solid var(--line);border-radius:999px;padding:4px 9px;"
    "color:#cbd5e1;background:rgba(17,22,51,.75);white-space:nowrap;}\n"
    "#game-lattice-act5-1 .gl-pill--amber{color:#fcd34d;"
    "border-color:rgba(245,158,11,.45);background:rgba(245,158,11,.09);}\n"
    "#game-lattice-act5-1 .gl-pill--violet{color:#c4b5fd;"
    "border-color:rgba(168,85,247,.45);background:rgba(168,85,247,.09);}\n"
    "#game-lattice-act5-1 .gl-body{display:grid;"
    "grid-template-columns:minmax(0,1.28fr) minmax(280px,.92fr);gap:14px;"
    "align-items:start;}\n"
    "#game-lattice-act5-1 .gl-stage{min-width:0;}\n"
    "#game-lattice-act5-1 .gl-canvas{display:block;width:100%;height:390px;"
    "border:1px solid var(--line);border-radius:12px;background:var(--bg);}\n"
    "#game-lattice-act5-1 .gl-legend{display:flex;flex-wrap:wrap;gap:12px;"
    "margin-top:8px;font-size:11px;color:var(--muted);}\n"
    "#game-lattice-act5-1 .gl-legend i{display:inline-block;width:9px;height:9px;"
    "border-radius:50%;margin-right:5px;vertical-align:-1px;}\n"
    "#game-lattice-act5-1 .gl-panel{border:1px solid var(--line);border-radius:12px;"
    "background:linear-gradient(160deg,var(--card),var(--panel));padding:13px;}\n"
    "#game-lattice-act5-1 .gl-label{display:block;font-size:10.5px;"
    "letter-spacing:.12em;text-transform:uppercase;color:var(--muted);"
    "font-weight:700;margin-bottom:6px;}\n"
    "#game-lattice-act5-1 .gl-toggle{display:grid;grid-template-columns:1fr 1fr;"
    "gap:6px;}\n"
    "#game-lattice-act5-1 .gl-basis{cursor:pointer;font-family:inherit;"
    "font-size:11.5px;font-weight:600;line-height:1.35;text-align:left;"
    "color:#cbd5e1;background:var(--bg);border:1px solid var(--line);"
    "border-radius:9px;padding:7px 9px;transition:border-color .15s,background .15s;}\n"
    "#game-lattice-act5-1 .gl-basis:hover{border-color:var(--violet);}\n"
    "#game-lattice-act5-1 .gl-basis.is-active{border-color:var(--cyan);"
    "background:rgba(34,211,238,.1);color:#e0fbff;}\n"
    "#game-lattice-act5-1 .gl-basis[data-basis='bad'].is-active{"
    "border-color:var(--rose);background:rgba(244,63,94,.1);color:#ffe4e6;}\n"
    "#game-lattice-act5-1 .gl-section{margin-top:12px;}\n"
    "#game-lattice-act5-1 .gl-steppers{display:grid;"
    "grid-template-columns:1fr 1fr;gap:8px;}\n"
    "#game-lattice-act5-1 .gl-stepper{display:flex;align-items:center;gap:5px;"
    "border:1px solid var(--line);border-radius:9px;background:var(--bg);"
    "padding:4px 6px;}\n"
    "#game-lattice-act5-1 .gl-stepper span{font-size:11px;color:var(--muted);"
    "font-weight:700;}\n"
    "#game-lattice-act5-1 .gl-stepper output{flex:1;text-align:center;"
    "font-family:" + _MONO + ";font-size:13px;font-weight:700;color:var(--cyan);}\n"
    "#game-lattice-act5-1 .gl-step{cursor:pointer;width:25px;height:25px;"
    "border-radius:7px;border:1px solid var(--line);background:var(--panel);"
    "color:var(--text);font-size:14px;line-height:1;padding:0;}\n"
    "#game-lattice-act5-1 .gl-step:hover{border-color:var(--cyan);color:var(--cyan);}\n"
    "#game-lattice-act5-1 .gl-actions{display:grid;gap:7px;margin-top:12px;}\n"
    "#game-lattice-act5-1 .gl-btn{cursor:pointer;font-family:inherit;"
    "font-size:12px;font-weight:700;border-radius:9px;padding:8px 11px;"
    "border:1px solid var(--line);background:var(--panel);color:var(--text);"
    "transition:transform .08s,border-color .15s,background .15s;text-align:left;}\n"
    "#game-lattice-act5-1 .gl-btn:hover{border-color:var(--violet);}\n"
    "#game-lattice-act5-1 .gl-btn:active{transform:scale(.985);}\n"
    "#game-lattice-act5-1 .gl-btn--violet{border-color:rgba(168,85,247,.6);"
    "background:rgba(168,85,247,.14);}\n"
    "#game-lattice-act5-1 .gl-btn--ghost{color:var(--muted);background:transparent;}\n"
    "#game-lattice-act5-1 .gl-btn[aria-pressed='true']{border-color:var(--amber);"
    "background:rgba(245,158,11,.12);color:#fcd34d;}\n"
    "#game-lattice-act5-1 .gl-meter{margin-top:11px;}\n"
    "#game-lattice-act5-1 .gl-meter-top{display:flex;justify-content:space-between;"
    "align-items:baseline;font-size:11.5px;color:var(--muted);}\n"
    "#game-lattice-act5-1 .gl-meter-top b{font-family:" + _MONO + ";"
    "font-size:12.5px;color:var(--text);}\n"
    "#game-lattice-act5-1 .gl-bar{height:7px;border-radius:99px;background:var(--bg);"
    "border:1px solid var(--line);overflow:hidden;margin-top:5px;}\n"
    "#game-lattice-act5-1 .gl-bar i{display:block;height:100%;width:0;"
    "background:linear-gradient(90deg," + _CYAN + "," + _EMERALD + ");"
    "transition:width .18s ease;}\n"
    "#game-lattice-act5-1 .gl-bar--rose i{background:linear-gradient(90deg,"
    + _VIOLET + "," + _ROSE + ");}\n"
    "#game-lattice-act5-1 .gl-bar i.is-hit{background:linear-gradient(90deg,"
    + _EMERALD + ",#34d399);box-shadow:0 0 10px rgba(16,185,129,.7);}\n"
    "#game-lattice-act5-1 .gl-meter-hint{font-size:11px;color:var(--muted);"
    "margin-top:4px;}\n"
    "#game-lattice-act5-1 .gl-status{margin-top:12px;min-height:38px;"
    "border-left:2px solid var(--cyan);padding-left:9px;font-size:12px;"
    "line-height:1.45;color:#cbd5e1;}\n"
    "#game-lattice-act5-1 .gl-hint{margin-top:10px;border:1px dashed "
    "rgba(168,85,247,.45);background:rgba(168,85,247,.08);border-radius:10px;"
    "padding:9px 11px;font-size:11.5px;line-height:1.5;color:#ddd6fe;}\n"
    "#game-lattice-act5-1 .gl-matrix{margin-top:9px;font-family:" + _MONO + ";"
    "font-size:11px;color:var(--muted);}\n"
    "@media (max-width:820px){#game-lattice-act5-1 .gl-body{"
    "grid-template-columns:1fr;}#game-lattice-act5-1 .gl-canvas{height:320px;}}\n"
    "</style>\n"
)


def _game_markup(payload: dict) -> str:
    """Static shell of the game; the JS below only mutates existing nodes."""
    good = payload["bases"]["good"]["matrix"]
    bad = payload["bases"]["bad"]["matrix"]
    start_z = payload["start"]["z"]
    good_label = "Good &middot; b&#8321;=(%d,%d) b&#8322;=(%d,%d)" % (
        good[0][0], good[0][1], good[1][0], good[1][1]
    )
    bad_label = "Bad &middot; b&#8321;=(%d,%d) b&#8322;=(%d,%d)" % (
        bad[0][0], bad[0][1], bad[1][0], bad[1][1]
    )
    return (
        '<div id="game-lattice-act5-1" class="gl-root">'
        '<div class="gl-head">'
        '<div class="gl-titles"><p class="gl-kicker">Act 5 &middot; Mini-game</p>'
        '<h3 class="gl-title">Crack the Lattice</h3></div>'
        '<span class="gl-pill gl-pill--amber">&lambda;&#8321; = 4.123</span>'
        '<span class="gl-pill gl-pill--violet">target (6.8, 5.1)</span>'
        '<span class="gl-pill" data-role="steps">steps 0</span>'
        "</div>"
        '<div class="gl-body">'
        '<div class="gl-stage">'
        '<canvas class="gl-canvas" aria-label="Lattice, basis arrows, '
        'target point and SVP ring" role="img"></canvas>'
        '<div class="gl-legend">'
        '<span><i style="background:' + _CYAN + '"></i>good basis</span>'
        '<span><i style="background:' + _ROSE + '"></i>bad basis</span>'
        '<span><i style="background:' + _AMBER + '"></i>&lambda;&#8321; ring</span>'
        '<span><i style="background:' + _VIOLET + '"></i>target T</span>'
        '<span><i style="background:' + _EMERALD + '"></i>your point p</span>'
        "</div></div>"

        '<div class="gl-panel">'
        '<span class="gl-label">Basis description</span>'
        '<div class="gl-toggle" role="group" aria-label="Choose a basis">'
        '<button type="button" class="gl-basis is-active" data-basis="good" '
        'aria-pressed="true">' + good_label + "</button>"
        '<button type="button" class="gl-basis" data-basis="bad" '
        'aria-pressed="false">' + bad_label + "</button>"
        "</div>"

        '<div class="gl-section">'
        '<span class="gl-label">Coefficients &nbsp;p = z&#8321;&middot;b&#8321; + '
        'z&#8322;&middot;b&#8322;</span>'
        '<div class="gl-steppers">'
        '<div class="gl-stepper"><span>z&#8321;</span>'
        '<button type="button" class="gl-step" data-axis="0" data-delta="-1" '
        'aria-label="decrease z1">&minus;</button>'
        '<output data-role="z1">' + str(start_z[0]) + "</output>"
        '<button type="button" class="gl-step" data-axis="0" data-delta="1" '
        'aria-label="increase z1">+</button></div>'
        '<div class="gl-stepper"><span>z&#8322;</span>'
        '<button type="button" class="gl-step" data-axis="1" data-delta="-1" '
        'aria-label="decrease z2">&minus;</button>'
        '<output data-role="z2">' + str(start_z[1]) + "</output>"
        '<button type="button" class="gl-step" data-axis="1" data-delta="1" '
        'aria-label="increase z2">+</button></div>'
        "</div></div>"

        '<div class="gl-actions">'
        '<button type="button" class="gl-btn gl-btn--violet" data-role="babai">'
        "Babai round &rarr; nearest lattice point</button>"
        '<button type="button" class="gl-btn" data-role="hint" '
        'aria-pressed="false">Run LLL hint</button>'
        '<button type="button" class="gl-btn gl-btn--ghost" data-role="reset">'
        "Reset game</button>"
        "</div>"

        '<div class="gl-meter">'
        '<div class="gl-meter-top"><span>&#8214;p&#8214; (SVP)</span>'
        '<b data-role="norm-val">0.000</b></div>'
        '<div class="gl-bar"><i data-role="norm-bar"></i></div>'
        '<p class="gl-meter-hint" data-role="norm-hint">Land inside the amber '
        "&lambda;&#8321; ring to solve SVP.</p></div>"

        '<div class="gl-meter">'
        '<div class="gl-meter-top"><span>&#8214;p &minus; T&#8214; (CVP)</span>'
        '<b data-role="dist-val">0.000</b></div>'
        '<div class="gl-bar gl-bar--rose"><i data-role="dist-bar"></i></div>'
        '<p class="gl-meter-hint" data-role="dist-hint">Babai succeeds when the '
        "error is &le; &lambda;&#8321;/2 = 2.062.</p></div>"

        '<p class="gl-status" data-role="status" role="status" aria-live="polite">'
        "Pick a basis, then step z&#8321; / z&#8322; to reach the target.</p>"
        '<div class="gl-hint" data-role="hint-box" hidden><b>LLL hint.</b> Same '
        "lattice, smarter description: LLL rewrites the skewed basis back into "
        "short vectors. In bad-basis coordinates b&#8321; &minus; 3&middot;b&#8322; "
        "= (4, 1), and Babai rounds to z = (&minus;1, 5) &rarr; (22, 13), which is "
        "still 17.13 from T.</div>"
        '<p class="gl-matrix" data-role="matrix">B = [[4, 1], [1, 4]] &middot; '
        "det = 15</p>"
        "</div></div></div>"
    )

_GAME_JS = r"""
(function () {
  "use strict";

  var DATA = __GL_DATA__;
  var GOOD = DATA.bases.good.matrix;
  var T = DATA.target;
  var LAM = DATA.lambda1;
  var HALF = DATA.half_lambda1;
  var FONT_LABEL = '600 10.5px "Segoe UI",system-ui,sans-serif';

  function clamp(v, lo, hi) { return Math.min(hi, Math.max(lo, v)); }

  function init(root) {
    if (!root || root.getAttribute("data-gl-ready") === "1") { return; }
    var canvas = root.querySelector(".gl-canvas");
    if (!canvas || !canvas.getContext) { return; }
    var ctx = canvas.getContext("2d");
    if (!ctx) { return; }
    root.setAttribute("data-gl-ready", "1");

    var el = { basisButtons: [], stepButtons: [] };
    var roles = ["z1", "z2", "steps", "norm-val", "norm-bar", "norm-hint",
                 "dist-val", "dist-bar", "dist-hint", "status", "hint-box",
                 "matrix", "babai", "hint", "reset"];
    roles.forEach(function (role) {
      el[role] = root.querySelector('[data-role="' + role + '"]');
    });
    el.basisButtons = Array.prototype.slice.call(root.querySelectorAll(".gl-basis"));
    el.stepButtons = Array.prototype.slice.call(root.querySelectorAll(".gl-step"));

    var state = {
      basis: DATA.start.basis,
      z: DATA.start.z.slice(),
      steps: 0,
      hint: false
    };

    function basis() { return DATA.bases[state.basis]; }

    function point() {
      var B = basis().matrix;
      var z = state.z;
      return [
        z[0] * B[0][0] + z[1] * B[1][0],
        z[0] * B[0][1] + z[1] * B[1][1]
      ];
    }

    function arrow(vec, color, label, extent, sx, sy, chip) {
      var len = Math.hypot(vec[0], vec[1]);
      if (!len) { return; }
      var clip = Math.min(1, (extent * 0.97) / len);
      var ex = vec[0] * clip;
      var ey = vec[1] * clip;
      var x0 = sx(0), y0 = sy(0), x1 = sx(ex), y1 = sy(ey);
      var ang = Math.atan2(y1 - y0, x1 - x0);
      ctx.save();
      ctx.strokeStyle = color;
      ctx.fillStyle = color;
      ctx.lineWidth = 2.5;
      if (clip < 1) { ctx.setLineDash([6, 4]); }
      ctx.beginPath();
      ctx.moveTo(x0, y0);
      ctx.lineTo(x1, y1);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.beginPath();
      ctx.moveTo(x1, y1);
      ctx.lineTo(x1 - 9 * Math.cos(ang - 0.42), y1 - 9 * Math.sin(ang - 0.42));
      ctx.lineTo(x1 - 9 * Math.cos(ang + 0.42), y1 - 9 * Math.sin(ang + 0.42));
      ctx.closePath();
      ctx.fill();
      ctx.restore();
      var ux = Math.cos(ang);
      var uy = Math.sin(ang);
      if (clip >= 1) {
        chip(label, x1 - uy * 13 + ux * 5, y1 + ux * 13 + uy * 5, color);
      }
    }

    function draw() {
      var rect = canvas.getBoundingClientRect();
      var w = Math.max(240, Math.round(rect.width || canvas.clientWidth || 320));
      var h = Math.max(240, Math.round(rect.height || canvas.clientHeight || 320));
      var dpr = window.devicePixelRatio || 1;
      var pw = Math.round(w * dpr);
      var ph = Math.round(h * dpr);
      if (canvas.width !== pw || canvas.height !== ph) {
        canvas.width = pw;
        canvas.height = ph;
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#05060f";
      ctx.fillRect(0, 0, w, h);

      var P = point();
      var maxAbs = Math.max(16, Math.abs(P[0]), Math.abs(P[1]),
                            Math.abs(T[0]), Math.abs(T[1])) * 1.15;
      var extent = clamp(maxAbs, 16, 60);
      var scale = (Math.min(w, h) / 2 - 14) / extent;
      var ox = w / 2;
      var oy = h / 2;

      function sx(x) { return ox + x * scale; }
      function sy(y) { return oy - y * scale; }

      function chip(text, cx, cy, color) {
        ctx.save();
        ctx.font = FONT_LABEL;
        var bw = ctx.measureText(text).width + 8;
        var bh = 15;
        var bx = clamp(cx - bw / 2, 2, Math.max(2, w - bw - 2));
        var by = clamp(cy - bh / 2, 2, Math.max(2, h - bh - 2));
        ctx.fillStyle = "rgba(5,6,15,0.85)";
        ctx.fillRect(bx, by, bw, bh);
        ctx.strokeStyle = "rgba(30,38,74,0.95)";
        ctx.lineWidth = 1;
        ctx.strokeRect(bx + 0.5, by + 0.5, bw - 1, bh - 1);
        ctx.fillStyle = color;
        ctx.fillText(text, bx + 4, by + bh - 4);
        ctx.restore();
      }

      var step = extent > 28 ? 10 : 5;
      var g;
      ctx.lineWidth = 1;
      ctx.strokeStyle = "#131a36";
      for (g = -Math.ceil(extent / step) * step; g <= extent; g += step) {
        ctx.beginPath();
        ctx.moveTo(sx(g), 0);
        ctx.lineTo(sx(g), h);
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(0, sy(g));
        ctx.lineTo(w, sy(g));
        ctx.stroke();
      }
      ctx.strokeStyle = "#1e264a";
      ctx.beginPath();
      ctx.moveTo(0, sy(0));
      ctx.lineTo(w, sy(0));
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(sx(0), 0);
      ctx.lineTo(sx(0), h);
      ctx.stroke();

      var N = Math.ceil(extent / 4) + 2;
      var i, j, lx, ly;
      ctx.fillStyle = "#2a3468";
      for (i = -N; i <= N; i += 1) {
        for (j = -N; j <= N; j += 1) {
          if (i === 0 && j === 0) { continue; }
          lx = i * GOOD[0][0] + j * GOOD[1][0];
          ly = i * GOOD[0][1] + j * GOOD[1][1];
          if (Math.abs(lx) > extent || Math.abs(ly) > extent) { continue; }
          ctx.beginPath();
          ctx.arc(sx(lx), sy(ly), 2.1, 0, Math.PI * 2);
          ctx.fill();
        }
      }

      ctx.beginPath();
      ctx.arc(ox, oy, LAM * scale, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(245,158,11,0.07)";
      ctx.fill();
      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.lineWidth = 1.5;
      ctx.strokeStyle = "#f59e0b";
      ctx.stroke();
      ctx.restore();
      ctx.fillStyle = "#f59e0b";
      ctx.font = FONT_LABEL;
      chip("λ₁ ring", ox - LAM * scale + 12, oy - LAM * scale - 13, "#f59e0b");

      var B = basis().matrix;
      var basisColor = state.basis === "good" ? "#22d3ee" : "#f43f5e";
      arrow(B[0], basisColor, "b₁ (" + B[0][0] + ", " + B[0][1] + ")", extent, sx, sy, chip);
      arrow(B[1], basisColor, "b₂ (" + B[1][0] + ", " + B[1][1] + ")", extent, sx, sy, chip);

      var tx = sx(T[0]), ty = sy(T[1]);
      ctx.save();
      ctx.strokeStyle = "#a855f7";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(tx - 6, ty);
      ctx.lineTo(tx + 6, ty);
      ctx.moveTo(tx, ty - 6);
      ctx.lineTo(tx, ty + 6);
      ctx.stroke();
      ctx.fillStyle = "#c4b5fd";
      ctx.font = FONT_LABEL;
      chip("T (6.8, 5.1)", tx + 30, ty - 20, "#c4b5fd");
      ctx.restore();

      var px = sx(P[0]), py = sy(P[1]);
      var offview = Math.abs(P[0]) > extent || Math.abs(P[1]) > extent;
      ctx.save();
      ctx.setLineDash([3, 4]);
      ctx.strokeStyle = "rgba(244,63,94,0.55)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(px, py);
      ctx.lineTo(tx, ty);
      ctx.stroke();
      ctx.restore();

      if (offview) {
        var cx = sx(clamp(P[0], -extent, extent));
        var cy = sy(clamp(P[1], -extent, extent));
        ctx.fillStyle = "#f43f5e";
        ctx.beginPath();
        ctx.arc(cx, cy, 4, 0, Math.PI * 2);
        ctx.fill();
        ctx.font = FONT_LABEL;
        chip("p (" + P[0] + ", " + P[1] + ")", cx + 26, cy + 18, "#fda4af");
      } else {
        ctx.save();
        ctx.shadowColor = "rgba(16,185,129,0.9)";
        ctx.shadowBlur = 14;
        ctx.fillStyle = "#10b981";
        ctx.beginPath();
        ctx.arc(px, py, 5, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
        ctx.fillStyle = "#6ee7b7";
        ctx.font = FONT_LABEL;
        chip("p (" + P[0] + ", " + P[1] + ")", px + 18, py + 17, "#6ee7b7");
      }

      ctx.fillStyle = "#64748b";
      ctx.font = FONT_LABEL;
      ctx.fillText("dots = lattice points (same set) · dashed = vector beyond view", 10, h - 10);
    }

    function updateReadout() {
      var B = basis().matrix;
      var P = point();
      var norm = Math.hypot(P[0], P[1]);
      var dist = Math.hypot(P[0] - T[0], P[1] - T[1]);
      var svp = norm > 1e-9 && norm <= LAM + 1e-6;
      var cvp = dist <= HALF;

      el.z1.textContent = String(state.z[0]);
      el.z2.textContent = String(state.z[1]);
      el.steps.textContent = "steps " + state.steps;
      el["norm-val"].textContent = norm.toFixed(3);
      el["dist-val"].textContent = dist.toFixed(3);
      el["norm-bar"].style.width = clamp(norm / 20, 0.02, 1) * 100 + "%";
      el["dist-bar"].style.width = clamp(dist / 20, 0.02, 1) * 100 + "%";
      el["norm-bar"].classList.toggle("is-hit", svp);
      el["dist-bar"].classList.toggle("is-hit", cvp);
      el["norm-hint"].textContent = svp
        ? "SVP solved: ||p|| is inside the lambda1 ring."
        : "Land inside the amber lambda1 ring to solve SVP.";
      el.matrix.textContent = "B = [[" + B[0][0] + ", " + B[0][1] + "], [" +
        B[1][0] + ", " + B[1][1] + "]]  det = " + basis().det;

      var msg;
      if (svp && cvp) {
        msg = "Bullseye: shortest vector and nearest point in " +
              state.steps + " steps.";
      } else if (svp) {
        msg = "SVP solved: ||p|| = " + norm.toFixed(3) +
              " sits inside the lambda1 ring.";
      } else if (cvp) {
        msg = "CVP solved: ||p - T|| = " + dist.toFixed(3) +
              " is within lambda1/2.";
      } else if (state.basis === "bad") {
        msg = "Bad basis: every integer step jumps far, so rounding misses. " +
              "Mixed signs help.";
      } else {
        msg = "Good basis: step z1 / z2 toward the nearest point (5, 5).";
      }
      el.status.textContent = msg;
    }

    function render() {
      el.basisButtons.forEach(function (btn) {
        var active = btn.getAttribute("data-basis") === state.basis;
        btn.classList.toggle("is-active", active);
        btn.setAttribute("aria-pressed", active ? "true" : "false");
      });
      el["hint-box"].hidden = !state.hint;
      el.hint.setAttribute("aria-pressed", state.hint ? "true" : "false");
      updateReadout();
      draw();
    }

    el.stepButtons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var axis = Number(btn.getAttribute("data-axis"));
        var delta = Number(btn.getAttribute("data-delta"));
        state.z[axis] = clamp(state.z[axis] + delta, -8, 8);
        state.steps += 1;
        render();
      });
    });

    el.basisButtons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.basis = btn.getAttribute("data-basis");
        render();
      });
    });

    el.babai.addEventListener("click", function () {
      state.z = basis().babai_coeffs.slice();
      state.steps += 1;
      render();
    });

    el.hint.addEventListener("click", function () {
      state.hint = !state.hint;
      render();
    });

    el.reset.addEventListener("click", function () {
      state.basis = DATA.start.basis;
      state.z = DATA.start.z.slice();
      state.steps = 0;
      state.hint = false;
      render();
    });

    if (window.ResizeObserver) {
      new ResizeObserver(function () { draw(); }).observe(canvas);
    }
    render();
  }

  var roots = document.querySelectorAll(".gl-root");
  for (var r = 0; r < roots.length; r += 1) { init(roots[r]); }
})();
"""
_QUIZ_STYLE = (
    "<style>\n"
    "#quiz-act5-1{--bg:" + _BG + ";--card:" + _CARD + ";--panel:" + _PANEL + ";"
    "--line:" + _LINE + ";--text:" + _TEXT + ";--muted:" + _MUTED + ";--cyan:" + _CYAN + ";"
    "--violet:" + _VIOLET + ";--amber:" + _AMBER + ";--rose:" + _ROSE + ";"
    "--emerald:" + _EMERALD + ";"
    "background:var(--bg);color:var(--text);border:1px solid var(--line);"
    "border-radius:16px;padding:16px;font-family:" + _FONT + ";font-size:14px;"
    "line-height:1.55;}\n"
    "#quiz-act5-1 *{box-sizing:border-box;}\n"
    "#quiz-act5-1 h3,#quiz-act5-1 p,#quiz-act5-1 ol{margin:0;}\n"
    "#quiz-act5-1 .qz-head{display:flex;flex-wrap:wrap;align-items:center;"
    "gap:10px;margin-bottom:12px;}\n"
    "#quiz-act5-1 .qz-kicker{font-size:10.5px;letter-spacing:.16em;"
    "text-transform:uppercase;color:var(--cyan);font-weight:700;}\n"
    "#quiz-act5-1 .qz-title{font-size:19px;font-weight:800;color:#fff;"
    "letter-spacing:-.01em;}\n"
    "#quiz-act5-1 .qz-badge{margin-left:auto;font-size:12px;font-weight:700;"
    "border:1px solid rgba(34,211,238,.45);background:rgba(34,211,238,.09);"
    "color:var(--cyan);border-radius:999px;padding:4px 11px;white-space:nowrap;"
    "font-variant-numeric:tabular-nums;}\n"
    "#quiz-act5-1 .qz-q{border:1px solid var(--line);border-radius:12px;"
    "background:linear-gradient(160deg,var(--card),var(--panel));padding:13px 14px;"
    "margin-bottom:10px;}\n"
    "#quiz-act5-1 .qz-prompt{font-size:13.5px;font-weight:600;color:#f8fafc;"
    "margin-bottom:9px;}\n"
    "#quiz-act5-1 .qz-prompt b{color:var(--cyan);}\n"
    "#quiz-act5-1 .qz-opts{display:grid;gap:6px;}\n"
    "#quiz-act5-1 .qz-opt{cursor:pointer;text-align:left;font-family:inherit;"
    "font-size:12.5px;line-height:1.45;color:#e2e8f0;background:var(--bg);"
    "border:1px solid var(--line);border-radius:9px;padding:8px 10px;"
    "transition:border-color .15s,background .15s;}\n"
    "#quiz-act5-1 .qz-opt:hover:not(:disabled){border-color:var(--cyan);"
    "background:#0b0e1e;}\n"
    "#quiz-act5-1 .qz-opt:disabled{cursor:default;opacity:.9;}\n"
    "#quiz-act5-1 .qz-opt.is-correct{border-color:var(--emerald);"
    "background:rgba(16,185,129,.12);color:#d1fae5;}\n"
    "#quiz-act5-1 .qz-opt.is-wrong{border-color:var(--rose);"
    "background:rgba(244,63,94,.12);color:#ffe4e6;}\n"
    "#quiz-act5-1 .qz-feedback{min-height:16px;margin-top:8px;font-size:12px;"
    "line-height:1.5;color:var(--muted);}\n"
    "#quiz-act5-1 .qz-feedback.is-correct{color:#6ee7b7;}\n"
    "#quiz-act5-1 .qz-feedback.is-wrong{color:#fda4af;}\n"
    "#quiz-act5-1 .qz-foot{display:flex;flex-wrap:wrap;align-items:center;gap:10px;"
    "margin-top:4px;}\n"
    "#quiz-act5-1 .qz-btn{cursor:pointer;font-family:inherit;font-size:12px;"
    "font-weight:700;color:var(--text);background:var(--panel);"
    "border:1px solid var(--line);border-radius:9px;padding:8px 13px;}\n"
    "#quiz-act5-1 .qz-btn:hover{border-color:var(--violet);}\n"
    "#quiz-act5-1 .qz-verdict{font-size:12px;color:#cbd5e1;flex:1 1 220px;}\n"
    "</style>\n"
)

_QUIZ_ITEMS = [
    {
        "prompt": "RSA-2048 is still safe against a future quantum computer.",
        "options": [
            (
                "True &mdash; 2048 bits is far beyond any quantum machine",
                False,
                "Key size only steepens a polynomial. Shor's QFT finds the modular "
                "period of a^x mod N, so RSA-2048, -4096 and beyond fall to the same "
                "algorithm and the same gate count scaling.",
            ),
            (
                "False &mdash; Shor's QFT exposes the modular period in polynomial time",
                True,
                "Phase interference piles probability onto k &asymp; m&middot;M/r, "
                "continued fractions recover r, and two gcd calls give the factors. "
                "That is exactly Act 1.",
            ),
            (
                "False &mdash; Grover's search alone already factors RSA",
                False,
                "Grover only gives a quadratic speed-up for unstructured search. "
                "Factoring is period finding, which is Shor's algorithm, not brute "
                "force.",
            ),
        ],
    },
    {
        "prompt": "Two bases generate the same lattice. Which one lets Babai rounding "
        "find the nearest point, and why is ML-KEM-768 still hard?",
        "options": [
            (
                "The good, near-orthogonal basis [[4,1],[1,4]] &mdash; and ML-KEM-768 "
                "lives in dimension 768, about 2^203 quantum operations",
                True,
                "Both bases have det 15 and identical points, but the good basis "
                "rounds to (5, 5), only 1.803 from the target. Scaling the same "
                "problem to d = 768 puts it out of reach classically and quantumly.",
            ),
            (
                "The skewed unimodular basis [[43,22],[13,7]] &mdash; longer vectors "
                "round more accurately",
                False,
                "Babai rounds that basis to (22, 13), which is 17.13 away: nearly "
                "parallel basis vectors hide the nearest point even though the "
                "lattice is unchanged.",
            ),
            (
                "It makes no difference &mdash; dimension does not affect lattice hardness",
                False,
                "Dimension is the whole story. The notebook's escalation model puts "
                "classical work near 2^(0.292d) and quantum near 2^(0.265d), so "
                "d = 768 is not a bigger toy.",
            ),
        ],
    },
    {
        "prompt": "Mini-Kyber (q = 97) carries ALERT:OH2_TEMP_HIGH as 152 bits. "
        "Which noise regime keeps the receiver exact while blinding the attacker?",
        "options": [
            (
                "&sigma; = 0 &mdash; no noise means no errors for anyone",
                False,
                "With e = 0 the attacker solves A&middot;s = t exactly over F97 and "
                "recovers s: zero receiver errors and zero attacker errors. The "
                "payload is cracked outright.",
            ),
            (
                "&sigma; &asymp; 1.5 &mdash; receiver residual stays inside "
                "&plusmn;24.25 while the attacker's solve scrambles past 25 % bit errors",
                True,
                "SD(&Delta;) = &radic;8 &middot; 1.5 &asymp; 4.24, so the 23-bit "
                "failure wall sits at 5.42 SD: the receiver decodes all 152 bits "
                "while the attacker's F97 elimination is swamped.",
            ),
            (
                "&sigma; = 25 &mdash; maximum noise is maximum security",
                False,
                "SD(&Delta;) &asymp; 70 blows past the q/4 = 24.25 wall, so the "
                "legitimate receiver garbles the alert too. That is decryption "
                "failure, not protection.",
            ),
        ],
    },
]


def _quiz_markup() -> str:
    blocks = []
    for index, item in enumerate(_QUIZ_ITEMS, start=1):
        options = []
        for text, correct, note in item["options"]:
            options.append(
                '<button type="button" class="qz-opt" data-correct="'
                + ("1" if correct else "0")
                + '" data-note="' + note + '">'
                + text
                + "</button>"
            )
        blocks.append(
            '<div class="qz-q">'
            '<p class="qz-prompt"><b>Q' + str(index) + ".</b> "
            + item["prompt"]
            + "</p>"
            '<div class="qz-opts">' + "".join(options) + "</div>"
            '<p class="qz-feedback" role="status" aria-live="polite"></p>'
            "</div>"
        )
    return (
        '<div id="quiz-act5-1" class="qz-root">'
        '<div class="qz-head">'
        '<div><p class="qz-kicker">Act 5 &middot; Knowledge check</p>'
        '<h3 class="qz-title">Three questions a judge will ask</h3></div>'
        '<span class="qz-badge" data-role="score">0 / 3 correct</span>'
        "</div>"
        + "".join(blocks)
        + '<div class="qz-foot">'
        '<button type="button" class="qz-btn" data-role="reset">Reset quiz</button>'
        '<span class="qz-verdict" data-role="verdict"></span>'
        "</div></div>"
    )


_QUIZ_JS = r"""
(function () {
  "use strict";

  function init(root) {
    if (!root || root.getAttribute("data-qz-ready") === "1") { return; }
    root.setAttribute("data-qz-ready", "1");

    var questions = Array.prototype.slice.call(root.querySelectorAll(".qz-q"));
    var scoreEl = root.querySelector('[data-role="score"]');
    var verdictEl = root.querySelector('[data-role="verdict"]');
    var resetBtn = root.querySelector('[data-role="reset"]');
    var score = 0;
    var answered = 0;

    function updateBadge() {
      scoreEl.textContent = score + " / " + questions.length + " correct";
    }

    function updateVerdict() {
      if (answered < questions.length) {
        verdictEl.textContent = "Answer all " + questions.length +
          " questions to see your result.";
      } else if (score === questions.length) {
        verdictEl.textContent = "3/3 - PQC ready: you can defend every layer.";
      } else if (score === questions.length - 1) {
        verdictEl.textContent = "2/3 - strong. Revisit the act that tripped you.";
      } else {
        verdictEl.textContent = "Replay Acts 0-4, then try again - the " +
          "explanations above are the fastest route.";
      }
    }

    function resetQuiz() {
      score = 0;
      answered = 0;
      questions.forEach(function (q) {
        var fb = q.querySelector(".qz-feedback");
        fb.textContent = "";
        fb.className = "qz-feedback";
        Array.prototype.forEach.call(q.querySelectorAll(".qz-opt"), function (opt) {
          opt.disabled = false;
          opt.classList.remove("is-correct", "is-wrong");
        });
      });
      updateBadge();
      updateVerdict();
    }

    questions.forEach(function (q) {
      var opts = Array.prototype.slice.call(q.querySelectorAll(".qz-opt"));
      var fb = q.querySelector(".qz-feedback");
      opts.forEach(function (opt) {
        opt.addEventListener("click", function () {
          if (opt.disabled) { return; }
          var correct = opt.getAttribute("data-correct") === "1";
          opts.forEach(function (other) {
            other.disabled = true;
            if (other.getAttribute("data-correct") === "1") {
              other.classList.add("is-correct");
            }
          });
          if (!correct) { opt.classList.add("is-wrong"); }
          fb.textContent = (correct ? "Correct. " : "Not quite. ") +
            opt.getAttribute("data-note");
          fb.className = "qz-feedback " + (correct ? "is-correct" : "is-wrong");
          score += correct ? 1 : 0;
          answered += 1;
          updateBadge();
          updateVerdict();
        });
      });
    });

    resetBtn.addEventListener("click", resetQuiz);
    updateBadge();
    updateVerdict();
  }

  var roots = document.querySelectorAll(".qz-root");
  for (var i = 0; i < roots.length; i += 1) { init(roots[i]); }
})();
"""


def build_knowledge_check_html() -> str:
    """Self-contained 3-question quiz with instant scoring and explanations."""
    return _QUIZ_STYLE + _quiz_markup() + "<script>" + _QUIZ_JS + "</script>"

def build_crack_the_lattice_html() -> str:
    """Self-contained HTML5 canvas game: good vs bad basis SVP/CVP hunting.

    Data (both bases, det, Hadamard ratios, exact Babai result) is computed with
    NumPy and inlined as JSON, so the saved viewer needs no kernel and no CDN.
    """
    payload = _game_payload()
    data = json.dumps(payload, separators=(",", ":"))
    script = _GAME_JS.replace("__GL_DATA__", data)
    return _GAME_STYLE + _game_markup(payload) + "<script>" + script + "</script>"


_LIVE_CSS = (
    "<style>\n"
    ".pqc-live5{background:" + _BG + ";color:" + _TEXT + ";border:1px solid " + _LINE + ";"
    "border-radius:12px;padding:12px 14px;font-family:" + _FONT + ";"
    "font-size:13px;line-height:1.5;max-width:640px;}\n"
    ".pqc-live5 h4{margin:0 0 6px;font-size:13px;color:#fff;}\n"
    ".pqc-live5 .pqc-live5-row{display:flex;flex-wrap:wrap;gap:10px;margin:6px 0;}\n"
    ".pqc-live5 .pqc-live5-chip{font-family:" + _MONO + ";font-size:11.5px;"
    "border:1px solid " + _LINE + ";border-radius:8px;padding:3px 8px;color:#cbd5e1;}\n"
    ".pqc-live5 .pqc-live5-hit{font-family:" + _MONO + ";font-size:11.5px;"
    "border:1px solid rgba(16,185,129,.45);background:rgba(16,185,129,.1);"
    "color:#6ee7b7;border-radius:8px;padding:3px 8px;}\n"
    ".pqc-live5 .pqc-live5-miss{font-family:" + _MONO + ";font-size:11.5px;"
    "border:1px solid rgba(244,63,94,.4);background:rgba(244,63,94,.09);"
    "color:#fda4af;border-radius:8px;padding:3px 8px;}\n"
    ".pqc-live5 p{margin:6px 0 0;color:#cbd5e1;}\n"
    ".pqc-live5 .pqc-live5-hint{margin-top:8px;border:1px dashed rgba(168,85,247,.45);"
    "background:rgba(168,85,247,.08);border-radius:8px;padding:7px 9px;"
    "font-size:12px;color:#ddd6fe;}\n"
    "</style>"
)


def _live_card(payload, info, z, point, norm, dist, hint_on) -> str:
    """Compact state card shown by the optional ipywidgets fallback."""
    matrix = info["matrix"]
    svp = 0.0 < norm <= payload["lambda1"] + 1e-6
    cvp = dist <= payload["half_lambda1"]
    chips = (
        '<span class="pqc-live5-chip">B = [[' + str(matrix[0][0]) + ", "
        + str(matrix[0][1]) + "], [" + str(matrix[1][0]) + ", "
        + str(matrix[1][1]) + "]]</span>"
        '<span class="pqc-live5-chip">det = ' + ("%g" % info["det"]) + "</span>"
        '<span class="pqc-live5-chip">h = ' + ("%.3f" % info["hadamard"]) + "</span>"
    )
    verdict = (
        ('<span class="pqc-live5-hit">SVP solved</span>' if svp else "")
        + ('<span class="pqc-live5-hit">CVP solved</span>' if cvp else "")
        + ("" if (svp or cvp) else '<span class="pqc-live5-miss">not solved yet</span>')
    )
    hint = ""
    if hint_on:
        hint = (
            '<div class="pqc-live5-hint"><b>LLL hint.</b> The skewed basis hides '
            "the same short vectors. In bad-basis coordinates "
            "b&#8321; &minus; 3&middot;b&#8322; = (4, 1), while Babai rounds to "
            "(&minus;1, 5) &rarr; (22, 13), still 17.13 from the target.</div>"
        )
    return (
        _LIVE_CSS
        + '<div class="pqc-live5">'
        '<h4>Live fallback &middot; Crack the Lattice</h4>'
        '<div class="pqc-live5-row">' + chips + verdict + "</div>"
        '<p>z = (' + str(z[0]) + ", " + str(z[1]) + ") &nbsp;&rarr;&nbsp; "
        "p = (" + ("%g" % point[0]) + ", " + ("%g" % point[1]) + ")</p>"
        '<p>&#8214;p&#8214; = ' + ("%.3f" % norm) + " &nbsp;&middot;&nbsp; "
        "&#8214;p &minus; T&#8214; = " + ("%.3f" % dist) + " &nbsp;&middot;&nbsp; "
        "&lambda;&#8321;/2 = " + ("%.3f" % payload["half_lambda1"]) + "</p>"
        '<p>' + (
            "Both goals met with the current coefficients."
            if (svp and cvp)
            else "Keep stepping z&#8321; / z&#8322; or press Babai round."
        ) + "</p>"
        + hint
        + "</div>"
    )


def build_act5_live_widget() -> "ipywidgets.Widget":
    """Optional live-kernel companion (HANDOFF guardrail 2, Act 5 mini-games).

    Mirrors the canvas game with ``continuous_update=False`` sliders and a
    ``widgets.Output()`` panel. The HTML above stays the primary, Kaggle-proof
    output; this widget is only for live editing or Voila sessions.
    """
    try:
        import ipywidgets as widgets
    except Exception as exc:  # pragma: no cover - environment dependent
        raise RuntimeError(
            "build_act5_live_widget() needs ipywidgets; the HTML game does not."
        ) from exc
    from IPython.display import HTML, display

    payload = _game_payload()
    bases = payload["bases"]
    start = payload["start"]
    state = {"basis": start["basis"], "steps": 0, "hint": False}
    quiet = {"on": False}

    basis_toggle = widgets.RadioButtons(
        options=[
            ("Good basis [[4, 1], [1, 4]]", "good"),
            ("Bad basis [[43, 22], [13, 7]]", "bad"),
        ],
        value=start["basis"],
        description="Basis:",
        layout=widgets.Layout(width="330px"),
    )
    z1 = widgets.IntSlider(
        value=start["z"][0], min=-8, max=8, step=1, description="z1:",
        continuous_update=False, layout=widgets.Layout(width="330px"),
    )
    z2 = widgets.IntSlider(
        value=start["z"][1], min=-8, max=8, step=1, description="z2:",
        continuous_update=False, layout=widgets.Layout(width="330px"),
    )
    babai_btn = widgets.Button(
        description="Babai round", button_style="info",
        layout=widgets.Layout(width="150px"),
    )
    hint_btn = widgets.ToggleButton(
        value=False, description="LLL hint",
        layout=widgets.Layout(width="150px"),
    )
    reset_btn = widgets.Button(
        description="Reset", layout=widgets.Layout(width="150px"),
    )
    out = widgets.Output()

    def refresh():
        info = bases[state["basis"]]
        B = info["matrix"]
        z = [int(z1.value), int(z2.value)]
        point = [
            z[0] * B[0][0] + z[1] * B[1][0],
            z[0] * B[0][1] + z[1] * B[1][1],
        ]
        norm = math.hypot(point[0], point[1])
        dist = math.hypot(
            point[0] - payload["target"][0], point[1] - payload["target"][1]
        )
        card = _live_card(payload, info, z, point, norm, dist, state["hint"])
        with out:
            out.clear_output(wait=True)
            display(HTML(card))

    def on_slider(_change):
        state["steps"] += 1
        if not quiet["on"]:
            refresh()

    def on_basis(change):
        state["basis"] = change["new"]
        if not quiet["on"]:
            refresh()

    def on_babai(_button):
        coeffs = bases[state["basis"]]["babai_coeffs"]
        quiet["on"] = True
        z1.value, z2.value = coeffs[0], coeffs[1]
        quiet["on"] = False
        state["steps"] += 1
        refresh()

    def on_hint(change):
        state["hint"] = bool(change["new"])
        if not quiet["on"]:
            refresh()

    def on_reset(_button):
        quiet["on"] = True
        state["basis"] = start["basis"]
        state["steps"] = 0
        state["hint"] = False
        basis_toggle.value = start["basis"]
        z1.value, z2.value = start["z"][0], start["z"][1]
        hint_btn.value = False
        quiet["on"] = False
        refresh()

    z1.observe(on_slider, names="value")
    z2.observe(on_slider, names="value")
    basis_toggle.observe(on_basis, names="value")
    hint_btn.observe(on_hint, names="value")
    babai_btn.on_click(on_babai)
    reset_btn.on_click(on_reset)

    refresh()
    return widgets.VBox(
        [
            widgets.HTML(
                "<b>Crack the Lattice &mdash; live ipywidgets fallback</b>"
            ),
            basis_toggle,
            z1,
            z2,
            widgets.HBox([babai_btn, hint_btn, reset_btn]),
            out,
        ]
    )


__all__ = [
    "build_crack_the_lattice_html",
    "build_knowledge_check_html",
    "build_act5_live_widget",
]

