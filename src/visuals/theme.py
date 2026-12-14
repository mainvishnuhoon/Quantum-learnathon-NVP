"""Unified dark space theme and Kaggle-safe Plotly HTML renderer."""

from __future__ import annotations

import plotly.graph_objects as go
from IPython.display import HTML

PALETTE: dict[str, str] = {
    "bg_canvas": "#05060f",      # Matches quantum-learn-a-thon.github.io
    "bg_card": "#0b0e1e",
    "bg_panel": "#111633",
    "grid": "#1e264a",
    "text": "#f1f5f9",
    "muted": "#94a3b8",
    "cyan": "#22d3ee",           # Quantum / Qiskit / Good Basis / Constructive
    "violet": "#a855f7",         # Phase / QFT / Lattice Shield
    "fuchsia": "#ec4899",        # Secondary gradient accent
    "amber": "#f59e0b",          # Goldilocks Noise / Warning / Target CVP
    "rose": "#f43f5e",           # RSA Breach / Bad Basis / Overflow Error
    "emerald": "#10b981",        # Verified PQC Safe / Decryption Success
}

_GRID_RGBA = "rgba(148, 163, 184, 0.10)"
_ZERO_RGBA = "rgba(148, 163, 184, 0.24)"
_LINE_RGBA = "rgba(148, 163, 184, 0.20)"

PLOTLY_DARK_CSS: str = """<style>
.js-plotly-plot .updatemenu-button rect,
.js-plotly-plot .updatemenu-item-rect {
  fill: #0f172a !important;
  stroke: rgba(34, 211, 238, 0.45) !important;
  stroke-width: 1px !important;
  rx: 6px;
  ry: 6px;
}
.js-plotly-plot .updatemenu-button:hover rect,
.js-plotly-plot .updatemenu-button:hover .updatemenu-item-rect {
  fill: #1e293b !important;
  stroke: #22d3ee !important;
}
.js-plotly-plot .updatemenu-button text,
.js-plotly-plot .updatemenu-item-text {
  fill: #f1f5f9 !important;
  font-weight: 600 !important;
}
.js-plotly-plot .slider-rail-rect {
  fill: #1e293b !important;
  stroke: rgba(148, 163, 184, 0.28) !important;
  rx: 4px;
  ry: 4px;
}
.js-plotly-plot .slider-grip-rect {
  fill: #22d3ee !important;
  stroke: #05060f !important;
  rx: 6px;
  ry: 6px;
}
.js-plotly-plot .modebar {
  background: transparent !important;
}
.js-plotly-plot .modebar:hover {
  background: rgba(10, 15, 31, 0.85) !important;
  border-radius: 8px;
}
</style>"""


def apply_quantum_dark_theme(fig: go.Figure, title: str = "", height: int = 520) -> go.Figure:
    """Applies plotly_dark + #05060f canvas, clean margins, and unified fonts on a standard go.Figure."""
    layout_updates: dict = {
        "template": "plotly_dark",
        "paper_bgcolor": PALETTE["bg_canvas"],
        "plot_bgcolor": "#080c1c",
        "height": height,
        "font": {
            "family": "Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif",
            "color": PALETTE["text"],
            "size": 12,
        },
        "margin": {"l": 64, "r": 40, "t": 96 if title else 48, "b": 64},
        "hoverlabel": {
            "bgcolor": "#0f172a",
            "bordercolor": PALETTE["cyan"],
            "font": {"color": PALETTE["text"], "size": 12},
        },
        "legend": {
            "bgcolor": "rgba(10, 15, 31, 0.86)",
            "bordercolor": "rgba(148, 163, 184, 0.18)",
            "borderwidth": 1,
            "font": {"color": PALETTE["text"], "size": 11},
        },
        "modebar": {
            "bgcolor": "rgba(0, 0, 0, 0)",
            "color": "rgba(148, 163, 184, 0.45)",
            "activecolor": PALETTE["cyan"],
        },
    }
    if title:
        layout_updates["title"] = {
            "text": title,
            "x": 0.02,
            "y": 0.97,
            "xanchor": "left",
            "yanchor": "top",
            "font": {"color": PALETTE["text"], "size": 16},
        }

    fig.update_layout(**layout_updates)

    if fig.layout.annotations:
        for ann in fig.layout.annotations:
            txt = getattr(ann, "text", "") or ""
            if "<b" not in txt and "<span" not in txt:
                ann.font = {"color": "#cbd5e1", "size": 12}

    axis_style = {
        "gridcolor": _GRID_RGBA,
        "zerolinecolor": _ZERO_RGBA,
        "linecolor": _LINE_RGBA,
        "tickfont": {"color": PALETTE["muted"], "size": 11},
        "title_font": {"color": PALETTE["text"], "size": 12},
    }
    fig.update_xaxes(**axis_style)
    fig.update_yaxes(**axis_style)

    scene_keys = [k for k in fig.layout.to_plotly_json().keys() if k.startswith("scene")]
    if not scene_keys and any(
        getattr(tr, "type", None) in {"scatter3d", "surface", "cone", "mesh3d"}
        for tr in fig.data
    ):
        scene_keys = ["scene"]

    if scene_keys:
        scene_axis = {
            "backgroundcolor": "rgba(10, 15, 31, 0.88)",
            "gridcolor": "rgba(148, 163, 184, 0.12)",
            "zerolinecolor": "rgba(148, 163, 184, 0.24)",
            "showbackground": True,
            "tickfont": {"color": PALETTE["muted"], "size": 10},
            "title_font": {"color": PALETTE["text"], "size": 11},
        }
        fig.update_layout(
            **{
                sk: {
                    "bgcolor": PALETTE["bg_canvas"],
                    "xaxis": dict(scene_axis),
                    "yaxis": dict(scene_axis),
                    "zaxis": dict(scene_axis),
                }
                for sk in scene_keys
            }
        )

    return fig


def render_plotly(fig: go.Figure) -> HTML:
    """Returns IPython.display.HTML(PLOTLY_DARK_CSS + fig.to_html(full_html=False, include_plotlyjs='cdn', auto_play=False, config={...}))."""
    html_str = fig.to_html(
        full_html=False,
        include_plotlyjs="cdn",
        auto_play=False,
        config={
            "responsive": True,
            "displaylogo": False,
            "displayModeBar": True,
        },
    )
    return HTML(PLOTLY_DARK_CSS + html_str)
