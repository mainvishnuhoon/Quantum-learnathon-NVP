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


def apply_quantum_dark_theme(fig: go.Figure, title: str = "", height: int = 520) -> go.Figure:
    """Applies plotly_dark + #05060f canvas, clean margins, and unified fonts on a standard go.Figure."""
    layout_updates: dict = {
        "template": "plotly_dark",
        "paper_bgcolor": PALETTE["bg_canvas"],
        "plot_bgcolor": PALETTE["bg_card"],
        "height": height,
        "font": {
            "family": "Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif",
            "color": PALETTE["text"],
            "size": 12,
        },
        "margin": {"l": 56, "r": 32, "t": 68 if title else 40, "b": 56},
        "hoverlabel": {
            "bgcolor": PALETTE["bg_panel"],
            "bordercolor": PALETTE["cyan"],
            "font": {"color": PALETTE["text"], "size": 12},
        },
        "legend": {
            "bgcolor": "rgba(11, 14, 30, 0.78)",
            "bordercolor": PALETTE["grid"],
            "borderwidth": 1,
            "font": {"color": PALETTE["text"], "size": 11},
        },
    }
    if title:
        layout_updates["title"] = {
            "text": title,
            "x": 0.02,
            "xanchor": "left",
            "font": {"color": PALETTE["text"], "size": 16},
        }

    fig.update_layout(**layout_updates)

    axis_style = {
        "gridcolor": PALETTE["grid"],
        "zerolinecolor": PALETTE["grid"],
        "linecolor": PALETTE["grid"],
        "tickfont": {"color": PALETTE["muted"]},
        "title_font": {"color": PALETTE["text"]},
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
            "gridcolor": PALETTE["grid"],
            "zerolinecolor": PALETTE["grid"],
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
    """Returns IPython.display.HTML(fig.to_html(full_html=False, include_plotlyjs='cdn', config={...}))."""
    html_str = fig.to_html(
        full_html=False,
        include_plotlyjs="cdn",
        config={
            "responsive": True,
            "displaylogo": False,
            "displayModeBar": True,
        },
    )
    return HTML(html_str)
