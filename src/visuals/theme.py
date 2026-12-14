"""Swiss Precision dark-obsidian theme and Kaggle-safe Plotly HTML renderer."""

from __future__ import annotations

import plotly.graph_objects as go
from IPython.display import HTML

PALETTE: dict[str, str] = {
    "bg_canvas": "#0E1013",      # Warm matte obsidian canvas
    "bg_card": "#15181E",        # Quiet elevated instrument plane
    "bg_panel": "#1B1F27",       # Subtle recessed control surface
    "grid": "rgba(255, 255, 255, 0.09)",
    "text": "#ECEAE4",           # Warm bone primary ink
    "muted": "#8B929E",          # Muted pewter secondary ink
    "cyan": "#5BA4F5",           # Optical cobalt (Quantum / QFT / Good basis)
    "violet": "#8B9CF4",         # Muted cobalt-indigo (Subordinate phase / lattice)
    "fuchsia": "#D4849A",        # Restrained dusty rose
    "amber": "#E0A83B",          # Instrument amber (SVP lambda_1 / overflow warning)
    "rose": "#E5534B",           # Signal vermilion (Broken RSA / bad basis / q/4 wall)
    "emerald": "#3FB950",        # Lab emerald (Quantum-safe Goldilocks / verified)
}

_GRID_RGBA = "rgba(255, 255, 255, 0.07)"
_ZERO_RGBA = "rgba(255, 255, 255, 0.16)"
_LINE_RGBA = "rgba(255, 255, 255, 0.12)"

PLOTLY_DARK_CSS: str = """<style>
.js-plotly-plot .updatemenu-button rect,
.js-plotly-plot .updatemenu-item-rect {
  fill: #15181E !important;
  stroke: rgba(255, 255, 255, 0.16) !important;
  stroke-width: 1px !important;
  rx: 4px;
  ry: 4px;
}
.js-plotly-plot .updatemenu-button:hover rect,
.js-plotly-plot .updatemenu-button:hover .updatemenu-item-rect {
  fill: #1B1F27 !important;
  stroke: #5BA4F5 !important;
}
.js-plotly-plot .updatemenu-button text,
.js-plotly-plot .updatemenu-item-text {
  fill: #ECEAE4 !important;
  font-weight: 500 !important;
}
.js-plotly-plot .slider-rail-rect {
  fill: #1B1F27 !important;
  stroke: rgba(255, 255, 255, 0.14) !important;
  rx: 2px;
  ry: 2px;
}
.js-plotly-plot .slider-grip-rect {
  fill: #5BA4F5 !important;
  stroke: #0E1013 !important;
  rx: 3px;
  ry: 3px;
}
.js-plotly-plot .modebar {
  background: transparent !important;
}
.js-plotly-plot .modebar:hover {
  background: rgba(21, 24, 30, 0.90) !important;
  border-radius: 4px;
}
</style>"""


def apply_quantum_dark_theme(fig: go.Figure, title: str = "", height: int = 520) -> go.Figure:
    """Applies Swiss-precision dark obsidian theme and unified typography on a standard go.Figure."""
    layout_updates: dict = {
        "template": "plotly_dark",
        "paper_bgcolor": PALETTE["bg_canvas"],
        "plot_bgcolor": PALETTE["bg_card"],
        "height": height,
        "font": {
            "family": "IBM Plex Sans, system-ui, -apple-system, Segoe UI, Roboto, sans-serif",
            "color": PALETTE["text"],
            "size": 12,
        },
        "margin": {"l": 64, "r": 40, "t": 96 if title else 48, "b": 64},
        "hoverlabel": {
            "bgcolor": PALETTE["bg_panel"],
            "bordercolor": "rgba(255, 255, 255, 0.22)",
            "font": {"color": PALETTE["text"], "size": 12},
        },
        "legend": {
            "bgcolor": "rgba(21, 24, 30, 0.88)",
            "bordercolor": "rgba(255, 255, 255, 0.10)",
            "borderwidth": 1,
            "font": {"color": PALETTE["text"], "size": 11},
        },
        "modebar": {
            "bgcolor": "rgba(0, 0, 0, 0)",
            "color": "rgba(139, 146, 158, 0.45)",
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
            "font": {"color": PALETTE["text"], "size": 15},
        }

    fig.update_layout(**layout_updates)

    if fig.layout.annotations:
        for ann in fig.layout.annotations:
            txt = getattr(ann, "text", "") or ""
            if "<b" not in txt and "<span" not in txt:
                ann.font = {"color": PALETTE["muted"], "size": 12}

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
            "backgroundcolor": PALETTE["bg_card"],
            "gridcolor": "rgba(255, 255, 255, 0.08)",
            "zerolinecolor": "rgba(255, 255, 255, 0.18)",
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
