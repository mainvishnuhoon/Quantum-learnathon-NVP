"""Act narrative, hero header and collapsible math proofs for the PQC tutorial.

Owner: Member P (``feat/content-p``). See ``HANDOFF.md`` section 5.5.

Every public function returns a plain ``str`` of self-contained, dark-themed HTML
(``#05060f`` canvas, white/slate text, cyan/violet/amber/rose/emerald accents).
The notebook renders it as ``HTML(get_*_html())``. Nothing here imports Qt,
Plotly or network resources, so it renders identically in a saved Kaggle
public view and on a live Colab kernel.

Public API (contract from HANDOFF.md section 5.5)::

    get_hero_header_html() -> str
    get_act_intro_html(act_num: int) -> str
    get_act_math_dropdown_html(act_num: int) -> str
    get_closing_summary_html() -> str
"""

# Palette mirrors ``src/visuals/theme.py`` (Member N) without importing it, so
# narrative rendering never depends on the visuals package being present.
BG_CANVAS = "#05060f"
BG_CARD = "#0b0e1e"
BG_PANEL = "#111633"
GRID = "#1e264a"
TEXT = "#f1f5f9"
MUTED = "#94a3b8"
CYAN = "#22d3ee"
VIOLET = "#a855f7"
FUCHSIA = "#ec4899"
AMBER = "#f59e0b"
ROSE = "#f43f5e"
EMERALD = "#10b981"

_FONT_STACK = (
    '"Inter","Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif'
)
_MONO_STACK = '"JetBrains Mono","SFMono-Regular",Consolas,"Liberation Mono",monospace'

_CSS = (
    "<style>\n"
    ".pqc-scope{--bg:" + BG_CANVAS + ";--card:" + BG_CARD + ";--panel:" + BG_PANEL + ";"
    "--line:" + GRID + ";--text:" + TEXT + ";--muted:" + MUTED + ";--cyan:" + CYAN + ";"
    "--violet:" + VIOLET + ";--fuchsia:" + FUCHSIA + ";--amber:" + AMBER + ";"
    "--rose:" + ROSE + ";--emerald:" + EMERALD + ";"
    "background:var(--bg);color:var(--text);font-family:" + _FONT_STACK + ";"
    "font-size:15px;line-height:1.6;padding:8px 4px;border-radius:16px;"
    "-webkit-font-smoothing:antialiased;}\n"
    ".pqc-scope *{box-sizing:border-box;}\n"
    ".pqc-scope h1,.pqc-scope h2,.pqc-scope h3,.pqc-scope h4,.pqc-scope p,"
    ".pqc-scope ul,.pqc-scope ol{margin:0;}\n"
    ".pqc-scope ul,.pqc-scope ol{padding-left:20px;}\n"
    ".pqc-scope li{margin:5px 0;color:#cbd5e1;}\n"
    ".pqc-scope b,.pqc-scope strong{color:#fff;}\n"
    ".pqc-scope a{color:var(--cyan);}\n"
    ".pqc-hero{position:relative;overflow:hidden;border:1px solid var(--line);"
    "border-radius:18px;padding:26px 26px 22px;"
    "background:radial-gradient(900px 340px at 82% -12%,rgba(168,85,247,.24),transparent 62%),"
    "radial-gradient(700px 300px at 6% 112%,rgba(34,211,238,.16),transparent 64%),"
    "linear-gradient(155deg,#0b0e1e,#05060f 72%);"
    "box-shadow:0 24px 60px rgba(0,0,0,.5);}\n"
    ".pqc-kicker{display:inline-flex;align-items:center;gap:8px;font-size:11px;"
    "letter-spacing:.16em;text-transform:uppercase;color:var(--cyan);font-weight:700;}\n"
    ".pqc-kicker::before{content:'';width:7px;height:7px;border-radius:50%;"
    "background:var(--cyan);box-shadow:0 0 10px var(--cyan);}\n"
    ".pqc-title{font-size:clamp(26px,4.2vw,40px);line-height:1.12;font-weight:800;"
    "letter-spacing:-.02em;margin:12px 0 8px;}\n"
    ".pqc-title em{font-style:normal;"
    "background:linear-gradient(100deg,var(--cyan),var(--violet) 55%,var(--fuchsia));"
    "-webkit-background-clip:text;background-clip:text;color:transparent;}\n"
    ".pqc-lede{max-width:72ch;color:#cbd5e1;font-size:15.5px;}\n"
    ".pqc-row{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;}\n"
    ".pqc-badge{display:inline-flex;align-items:center;gap:6px;font-size:12px;"
    "font-weight:600;padding:4px 10px;border-radius:999px;border:1px solid var(--line);"
    "background:rgba(17,22,51,.72);color:#cbd5e1;}\n"
    ".pqc-badge--cyan{color:var(--cyan);border-color:rgba(34,211,238,.42);"
    "background:rgba(34,211,238,.08);}\n"
    ".pqc-badge--violet{color:#c4b5fd;border-color:rgba(168,85,247,.42);"
    "background:rgba(168,85,247,.10);}\n"
    ".pqc-badge--amber{color:#fcd34d;border-color:rgba(245,158,11,.42);"
    "background:rgba(245,158,11,.10);}\n"
    ".pqc-badge--rose{color:#fda4af;border-color:rgba(244,63,94,.42);"
    "background:rgba(244,63,94,.10);}\n"
    ".pqc-badge--emerald{color:#6ee7b7;border-color:rgba(16,185,129,.42);"
    "background:rgba(16,185,129,.10);}\n"
    ".pqc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));"
    "gap:14px;margin-top:18px;}\n"
    ".pqc-card{border:1px solid var(--line);border-radius:14px;padding:16px 16px 14px;"
    "background:linear-gradient(160deg,var(--card),var(--panel));}\n"
    ".pqc-card h3{font-size:14px;letter-spacing:.01em;margin-bottom:6px;color:#fff;}\n"
    ".pqc-card p{color:#cbd5e1;font-size:13.5px;}\n"
    ".pqc-muted{color:var(--muted);font-size:12.5px;}\n"
    ".pqc-mono{font-family:" + _MONO_STACK + ";font-size:12.5px;background:var(--bg);"
    "border:1px solid var(--line);border-radius:8px;padding:2px 8px;color:var(--amber);"
    "white-space:nowrap;}\n"
    ".pqc-stake{font-size:30px;font-weight:800;letter-spacing:-.02em;color:var(--amber);"
    "line-height:1.15;margin:2px 0 8px;}\n"
    ".pqc-stake small{display:block;font-size:11.5px;font-weight:600;color:var(--muted);"
    "letter-spacing:.05em;text-transform:uppercase;margin-top:5px;}\n"
    ".pqc-alert{display:flex;gap:10px;align-items:flex-start;text-align:left;"
    "border:1px solid rgba(245,158,11,.45);background:rgba(245,158,11,.08);"
    "border-radius:12px;padding:10px 12px;font-size:13px;margin:8px 0 10px;}\n"
    ".pqc-dot{flex:none;width:8px;height:8px;border-radius:50%;background:var(--amber);"
    "margin-top:7px;box-shadow:0 0 0 0 rgba(245,158,11,.55);"
    "animation:pqcPulse 2.4s ease-out infinite;}\n"
    "@keyframes pqcPulse{0%{box-shadow:0 0 0 0 rgba(245,158,11,.55);}"
    "70%{box-shadow:0 0 0 9px rgba(245,158,11,0);}"
    "100%{box-shadow:0 0 0 0 rgba(245,158,11,0);}}\n"
    ".pqc-act{border:1px solid var(--line);border-radius:16px;padding:20px;"
    "background:linear-gradient(165deg,rgba(11,14,30,.96),rgba(5,6,15,.96));"
    "box-shadow:0 16px 44px rgba(0,0,0,.4);}\n"
    ".pqc-act-head{display:flex;gap:14px;align-items:flex-start;"
    "margin-bottom:14px;}\n"
    ".pqc-act-num{flex:none;font-size:11px;font-weight:800;letter-spacing:.12em;"
    "text-transform:uppercase;color:var(--cyan);border:1px solid rgba(34,211,238,.45);"
    "background:rgba(34,211,238,.08);border-radius:999px;padding:5px 11px;"
    "white-space:nowrap;margin-top:3px;}\n"
    ".pqc-act-head h2{font-size:clamp(19px,2.6vw,24px);line-height:1.25;"
    "letter-spacing:-.01em;color:#fff;}\n"
    ".pqc-act-head p{margin-top:4px;}\n"
    ".pqc-analogy{border-left:3px solid var(--violet);padding:2px 0 2px 14px;"
    "color:#dbe3ee;font-size:14.5px;}\n"
    ".pqc-analogy b{color:var(--violet);}\n"
    ".pqc-try{margin-top:16px;border:1px dashed rgba(34,211,238,.32);"
    "border-radius:12px;padding:13px 15px;background:rgba(34,211,238,.04);}\n"
    ".pqc-try h4{font-size:11px;letter-spacing:.14em;text-transform:uppercase;"
    "color:var(--cyan);margin-bottom:6px;}\n"
    ".pqc-num{display:inline-flex;align-items:center;justify-content:center;"
    "width:24px;height:24px;border-radius:8px;font-size:12px;font-weight:800;"
    "color:var(--bg);background:var(--cyan);margin-bottom:8px;}\n"
    ".pqc-details{margin-top:14px;border:1px solid var(--line);border-radius:12px;"
    "background:rgba(17,22,51,.55);overflow:hidden;}\n"
    ".pqc-details>summary{list-style:none;cursor:pointer;padding:12px 15px;"
    "display:flex;align-items:center;gap:10px;font-size:13px;font-weight:700;"
    "color:#e2e8f0;}\n"
    ".pqc-details>summary::-webkit-details-marker{display:none;}\n"
    ".pqc-details>summary::before{content:'▸';color:var(--violet);font-size:14px;"
    "transition:transform .18s ease;}\n"
    ".pqc-details[open]>summary::before{transform:rotate(90deg);}\n"
    ".pqc-details>summary:hover{background:rgba(168,85,247,.08);}\n"
    ".pqc-details-body{padding:4px 15px 15px;border-top:1px solid var(--line);}\n"
    ".pqc-details-body h4{font-size:12px;letter-spacing:.1em;text-transform:uppercase;"
    "color:var(--violet);margin:14px 0 5px;}\n"
    ".pqc-details-body p{font-size:13.5px;color:#cbd5e1;margin:6px 0;}\n"
    ".pqc-math{overflow-x:auto;padding:6px 2px;color:#e2e8f0;font-size:14px;}\n"
    ".pqc-math .MathJax{color:#e2e8f0 !important;}\n"
    ".pqc-scroll{overflow-x:auto;margin-top:14px;border:1px solid var(--line);"
    "border-radius:12px;}\n"
    ".pqc-table{width:100%;border-collapse:collapse;font-size:13px;min-width:560px;}\n"
    ".pqc-table th,.pqc-table td{text-align:left;padding:10px 12px;"
    "border-bottom:1px solid var(--line);vertical-align:top;}\n"
    ".pqc-table th{background:rgba(17,22,51,.9);color:#e2e8f0;font-size:11px;"
    "letter-spacing:.1em;text-transform:uppercase;}\n"
    ".pqc-table tr:last-child td{border-bottom:none;}\n"
    ".pqc-table tbody tr:nth-child(even){background:rgba(11,14,30,.55);}\n"
    ".pqc-good{color:#6ee7b7;font-weight:600;}\n"
    ".pqc-bad{color:#fda4af;font-weight:600;}\n"
    ".pqc-timeline{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;}\n"
    ".pqc-timeline span{font-size:12px;color:#cbd5e1;border:1px solid var(--line);"
    "border-radius:9px;padding:6px 10px;background:rgba(5,6,15,.7);}\n"
    ".pqc-timeline b{color:var(--cyan);}\n"
    ".pqc-foot{margin-top:16px;padding-top:12px;border-top:1px solid var(--line);"
    "color:var(--muted);font-size:12px;}\n"
    "@media (max-width:560px){.pqc-hero{padding:20px 16px 18px;}"
    ".pqc-act{padding:16px;}}\n"
    "</style>\n"
)

def _list_html(items) -> str:
    """Render a ``<ul>`` from plain strings."""
    return "<ul>" + "".join("<li>" + item + "</li>" for item in items) + "</ul>"


def _chips_html(chips) -> str:
    """Render accent chips from ``(text, variant)`` pairs."""
    return "".join(
        '<span class="pqc-badge pqc-badge--' + variant + '">' + text + "</span>"
        for text, variant in chips
    )


def _act_intro_html(meta: dict) -> str:
    """Compose one Act intro card (analogy first, then hands-on controls)."""
    cards = ""
    if meta.get("cards"):
        cards = '<div class="pqc-grid">' + "".join(
            '<div class="pqc-card"><span class="pqc-num">' + num + "</span>"
            "<h3>" + title + "</h3><p>" + body + "</p></div>"
            for num, title, body in meta["cards"]
        ) + "</div>"
    chips = ""
    if meta.get("chips"):
        chips = '<div class="pqc-row">' + _chips_html(meta["chips"]) + "</div>"
    return (
        '<div class="pqc-act">'
        '<div class="pqc-act-head">'
        '<span class="pqc-act-num">Act ' + str(meta["num"]) + "</span>"
        "<div><h2>" + meta["title"] + "</h2>"
        '<p class="pqc-muted">' + meta["tagline"] + "</p></div>"
        "</div>"
        + chips
        + '<p class="pqc-analogy"><b>Analogy first.</b> ' + meta["analogy"] + "</p>"
        + cards
        + '<div class="pqc-try"><h4>What to try below</h4>'
        + _list_html(meta["try"])
        + "</div></div>"
    )


def get_act_intro_html(act_num: int) -> str:
    """Dark-card narrative for ``act_num`` in ``{0, 1, 2, 3, 4, 5}``.

    Begins with a beginner analogy, then lists exactly what to scrub or click
    in the visual that follows. Act 0 carries the 30-second quantum primer.
    """
    try:
        meta = _ACT_META[act_num]
    except (KeyError, TypeError):
        raise ValueError(
            "act_num must be one of %s, got %r" % (sorted(_ACT_META), act_num)
        ) from None
    return _CSS + '<div class="pqc-scope">' + _act_intro_html(meta) + "</div>"


def get_act_math_dropdown_html(act_num: int) -> str:
    """Collapsible ``<details>`` proof block for ``act_num`` in ``{0..4}``."""
    try:
        blocks = _MATH_BLOCKS[act_num]
    except (KeyError, TypeError):
        raise ValueError(
            "act_num must be one of %s, got %r" % (sorted(_MATH_BLOCKS), act_num)
        ) from None
    body = "".join(
        '<h4>' + heading + "</h4>" + content for heading, content in blocks
    )
    return (
        _CSS
        + '<div class="pqc-scope"><details class="pqc-details">'
        "<summary>Deep-Dive Mathematical Proof (Click to Expand)</summary>"
        '<div class="pqc-details-body">' + body + "</div></details></div>"
    )


def get_hero_header_html() -> str:
    """Title banner, Intrino digital-twin hook and the CEO's two answers."""
    return _CSS + '<div class="pqc-scope">' + _HERO_BODY + "</div>"


def get_closing_summary_html() -> str:
    """Classical vs quantum vs lattice-PQC matrix and the migration takeaway."""
    return _CSS + '<div class="pqc-scope">' + _CLOSING_BODY + "</div>"


_HERO_BODY = (
    '<section class="pqc-hero">'
    '<span class="pqc-kicker">Intrino &middot; Quantum-Learn-A-Thon &middot; Track 04</span>'
    '<h1 class="pqc-title">Two Frontiers, <em>One New Dimension</em></h1>'
    '<p class="pqc-lede">Securing cloud-hosted <b>3D spatial digital twins</b> from '
    "quantum decryption &mdash; a hands-on walk from a single spinning qubit to "
    "lattice-based post-quantum cryptography, with every number computed live.</p>"
    '<div class="pqc-row">'
    '<span class="pqc-badge pqc-badge--cyan">Qiskit core &middot; exact Statevector</span>'
    '<span class="pqc-badge pqc-badge--violet">Plotly-native sliders &amp; frames</span>'
    '<span class="pqc-badge pqc-badge--amber">Zero Aer &middot; &lt;20 s cold boot</span>'
    '<span class="pqc-badge pqc-badge--emerald">6 acts &middot; 3 mini-games</span>'
    "</div>"
    "</section>"

    '<div class="pqc-grid">'
    '<div class="pqc-card">'
    "<h3>The twin that is talking right now</h3>"
    '<div class="pqc-alert"><span class="pqc-dot"></span><div>'
    '<span class="pqc-mono">ALERT:OH2_TEMP_HIGH</span>'
    '<p class="pqc-muted" style="margin-top:7px">AI-predicted thermal excursion on '
    "overhead conveyor line OH2. The 3D spatial twin streams geometry and telemetry "
    "to the cloud; the alert payload is 19 ASCII characters = 152 bits.</p>"
    "</div></div>"
    "<p>Classically this telemetry is encrypted and safe. A future quantum machine "
    "can record it today and decrypt it later &mdash; the "
    "<b>harvest-now, decrypt-later</b> attack.</p>"
    "</div>"

    '<div class="pqc-card">'
    '<p class="pqc-muted" style="text-transform:uppercase;letter-spacing:.12em;'
    'font-weight:700;font-size:11px">Business stakes</p>'
    '<p class="pqc-stake">&#8377;75 Lakhs<small>risk per 13-minute OH2 downtime</small></p>'
    "<p>A missed thermal warning is not a plot device: 13 minutes of unplanned line "
    "downtime is modelled at &#8377;75 Lakhs. Privacy failure is the second bill "
    "&mdash; factory telemetry leaks process know-how.</p>"
    "</div>"

    '<div class="pqc-card">'
    "<h3>Why this notebook exists</h3>"
    "<p>Each act stacks one idea on the last: a Bloch sphere (phase), Shor's QFT "
    "(period finding), lattices (short vectors), LWE noise (the shield), then a "
    "same-QFT showdown between RSA and ML-KEM-style LWE.</p>"
    '<p class="pqc-muted" style="margin-top:8px">Read Act 0 in 30 seconds, then '
    "scrub the sliders. No prior quantum background assumed.</p>"
    "</div>"
    "</div>"

    '<div class="pqc-grid">'
    '<div class="pqc-card">'
    "<h3>Q1 &middot; Why quantum?</h3>"
    "<p>Factoring is a <b>period-finding</b> problem in disguise. Shor's Quantum "
    "Fourier Transform reads the modular period of "
    '<span class="pqc-mono">a^x mod N</span> through phase interference in '
    "polynomial time. Adding RSA key bits only makes the polynomial steeper &mdash; "
    "it does not restore exponential safety, so <b>RSA-2048 and ECC are on the "
    "clock</b>. The defensible answer is lattice PQC (NIST FIPS 203 ML-KEM).</p>"
    "</div>"
    '<div class="pqc-card">'
    "<h3>Q2 &middot; Why teach beginners first?</h3>"
    "<p>Act 0 starts with one qubit: <b>superposition</b>, then <b>phase</b>, then "
    "<b>interference</b>, shown as a 3D arrow and two probability bars. Once a "
    "learner sees phase steer constructive and destructive interference, "
    '<span class="pqc-mono">a^x mod N</span> stops being a wall of notation and '
    "becomes the same trick with bigger numbers.</p>"
    "</div>"
    "</div>"

    '<div class="pqc-timeline">'
    "<span><b>Act 0</b> Bloch primer</span>"
    "<span><b>Act 1</b> Shor &amp; phase wheel</span>"
    "<span><b>Act 2</b> Lattices &amp; LLL</span>"
    "<span><b>Act 3</b> LWE noise zones</span>"
    "<span><b>Act 4</b> RSA vs LWE showdown</span>"
    "<span><b>Act 5</b> Games &amp; quiz</span>"
    "</div>"

    '<p class="pqc-foot">Intrino framing for CEO Sridhar Shankar: Digital Twin '
    "&times; Spatial Technologies &times; AI &times; Quantum Computing. Every "
    "visual is a standard <code>go.Figure</code> plus inline JS &mdash; the saved "
    "Kaggle public viewer stays fully interactive.</p>"
)

_ACT_META = {
    0: {
        "num": 0,
        "title": "Quantum basics in 30 seconds",
        "tagline": "A coin, a compass and two ripples &mdash; that is the whole toolkit.",
        "chips": [
            ("30-second read", "cyan"),
            ("Zero maths required", "emerald"),
            ("Beginner on-ramp", "violet"),
        ],
        "analogy": (
            "Spin a coin on a table. While it spins it is neither heads nor tails "
            "&mdash; that is <b>superposition</b>. The compass angle hidden inside "
            "the spin is <b>phase</b>: invisible on its own, decisive the moment it "
            "interferes with something else. Two ripples meeting is "
            "<b>interference</b>: they add up or they cancel. Every act after this "
            "one is these three ideas wearing a costume."
        ),
        "cards": [
            (
                "1",
                "Superposition",
                "A qubit carries the weights of 0 and 1 at once. The moment you "
                "measure, you get a single answer &mdash; the weights decide how "
                "often each one shows up.",
            ),
            (
                "2",
                "Phase",
                "A hidden angle. It changes nothing you could measure directly, "
                "yet it decides whether two paths reinforce or erase each other.",
            ),
            (
                "3",
                "Interference",
                "Align the phases and the right answer becomes loud while the wrong "
                "ones cancel. Shor's QFT is this trick, aimed at a modular period.",
            ),
        ],
        "try": [
            "Drag the &phi; slider: the arrow orbits the Bloch sphere and the two "
            "interference bars trade places between P(0) and P(1).",
            "Compare &phi; = 0 and &phi; = &pi;. Identical 50/50 measurement odds, "
            "opposite interference &mdash; that is phase at work.",
            "Read the H &rarr; RZ(&phi;) &rarr; H circuit printout: one gate rewrites "
            "the answer, and nothing was measured to do it.",
        ],
    },
    1: {
        "num": 1,
        "title": "Shor's algorithm: listen for the repeat",
        "tagline": "The QFT is a prism for periodic patterns.",
        "chips": [
            ("Period finding", "cyan"),
            ("Continued fractions", "violet"),
            ("Qiskit + NumPy parity", "emerald"),
        ],
        "analogy": (
            "A drum beats somewhere in a dark room. You cannot see the drummer, but "
            "you can hear the period. Shor makes the quantum computer listen to "
            "<code>a^x mod N</code>, the QFT turns that repeat into a few bright "
            "lines, and continued fractions read the period r off a line position. "
            "From r, two gcd calls hand you the factors."
        ),
        "try": [
            "Scrub the k cursor along the QFT spectrum: peaks sit at "
            "k &asymp; m&middot;M/r, and the gaps between them encode r.",
            "Watch the phase wheel at a peak &mdash; every phasor points the same "
            "way &mdash; then step away from it and watch them cancel.",
            "Open the live widget and try (N, a) = (15, 7), then the retry cases "
            "(15, 14) and (21, 4) to see odd-r and trivial-root handling.",
        ],
    },
    2: {
        "num": 2,
        "title": "Lattices: same points, two descriptions",
        "tagline": "A basis is a map, not the territory.",
        "chips": [
            ("Unimodular invariance", "violet"),
            ("SVP &amp; CVP", "cyan"),
            ("LLL reduction", "amber"),
        ],
        "analogy": (
            "A lattice is a city grid. A good basis describes it with short, "
            "near-perpendicular streets; a bad basis describes the <i>same</i> city "
            "with two nearly parallel avenues. The buildings never move. But ask a "
            "rounding rule for the nearest building using the bad map and it sends "
            "you blocks away &mdash; that gap is why ML-KEM keys are safe."
        ),
        "try": [
            "Slide the scramble level 0 &rarr; 5: the arrows skew, yet the "
            "determinant and the shaded area never change.",
            "Toggle Good / Bad basis in 3D and rotate: the &lambda;&#8321; sphere "
            "stays put because the lattice is identical.",
            "Scrub the LLL steps: a long skewed basis untangles back into short "
            "vectors and the Hadamard ratio climbs above 0.75.",
        ],
    },
}

_ACT_META.update({
    3: {
        "num": 3,
        "title": "LWE: whisper with exactly the right static",
        "tagline": "Noise protects the receiver and blinds the attacker.",
        "chips": [
            ("Goldilocks noise", "amber"),
            ("152-bit payload", "cyan"),
            ("q = 97", "violet"),
        ],
        "analogy": (
            "You must carry <span class='pqc-mono'>ALERT:OH2_TEMP_HIGH</span> "
            "across a noisy factory floor. Whisper too clearly and everyone hears "
            "it; shout through heavy static and your own receiver misses it. LWE "
            "lives in the narrow band between: enough noise that the attacker's "
            "linear system dissolves, little enough that decryption still works."
        ),
        "try": [
            "Drag &sigma; from 0 to 25 and watch the 152 decryption residuals "
            "approach and then cross the &plusmn;24.25 failure wall.",
            "At &sigma; = 0 the attacker solves the system exactly &mdash; the "
            "alert is cracked with zero bit errors.",
            "At &sigma; = 1.5 the receiver still reads the full alert while the "
            "attacker's bit error rate jumps past 25 %.",
        ],
    },
    4: {
        "num": 4,
        "title": "The showdown: RSA vs LWE under one QFT",
        "tagline": "One spectrum spikes. The other melts.",
        "chips": [
            ("8-qubit Statevector", "cyan"),
            ("SNR + entropy", "violet"),
            ("Real Qiskit circuit", "emerald"),
        ],
        "analogy": (
            "Point the same quantum prism at two locks. RSA's period is a clean "
            "repeating signal, so a sharp spike survives the transform. LWE's "
            "period is buried under encryption noise, so the spike smears into a "
            "flat haze and the quantum computer learns nothing it can use."
        ),
        "try": [
            "Drag the &sigma; slider: the RSA panel keeps its spikes while the "
            "LWE peak-to-noise ratio collapses.",
            "Watch normalized spectral entropy rise toward 1.0 &mdash; a flat "
            "spectrum is maximum uncertainty for the attacker.",
            "Check the gate counts: both panels run the same explicit h, cp, swap "
            "QFT, so the difference is the data, not the maths.",
        ],
    },
    5: {
        "num": 5,
        "title": "Play it back: crack the lattice, then prove it",
        "tagline": "Two minutes of hands-on, then a three-question check.",
        "chips": [
            ("Canvas mini-game", "cyan"),
            ("Instant scoring", "emerald"),
            ("Judge-ready recap", "amber"),
        ],
        "analogy": (
            "You have seen the ideas; now break and defend them yourself. Pick a "
            "basis, hunt for the shortest vector, round to the nearest lattice "
            "point, and then answer the three questions a judge is most likely to "
            "ask about this project."
        ),
        "try": [
            "Crack the Lattice: land inside the &lambda;&#8321; = &radic;17 ring "
            "with the good basis, then try the same hunt with the skewed one.",
            "Press <b>Babai round</b> on both bases and compare the distance to the "
            "target (1.803 versus 17.13).",
            "Finish the 3-question check &mdash; the score updates instantly and "
            "every option carries an explanation.",
        ],
    },
})

_MATH_BLOCKS = {
    0: [
        (
            "Qubit state on the Bloch sphere",
            '<div class="pqc-math">$$|\\psi(\\theta,\\phi)\\rangle='
            "\\cos\\tfrac{\\theta}{2}|0\\rangle+e^{i\\phi}\\sin\\tfrac{\\theta}{2}|1\\rangle$$</div>"
            '<div class="pqc-math">$$x=\\sin\\theta\\cos\\phi,\\quad '
            "y=\\sin\\theta\\sin\\phi,\\quad z=\\cos\\theta,\\quad "
            "x^2+y^2+z^2=1$$</div>"
            "<p>&theta; sets how much of the state leans toward |1&rang; and "
            "&phi; sets its phase. The slider moves &phi; only, so the arrow sweeps "
            "a latitude circle and |&psi;&rang; never changes length.</p>",
        ),
        (
            "Why phase is invisible until you interfere it",
            '<div class="pqc-math">$$R_z(\\phi)=\\begin{pmatrix}'
            "e^{-i\\phi/2}&0\\\\0&e^{i\\phi/2}\\end{pmatrix}"
            "\\;\\equiv\\;\\begin{pmatrix}1&0\\\\0&e^{i\\phi}\\end{pmatrix}$$</div>"
            "<p>The two matrices differ only by the global phase "
            "$e^{-i\\phi/2}$, which no measurement can see. Relative phase survives "
            "interference, and that is exactly what Shor exploits.</p>",
        ),
        (
            "Interference after H, RZ and H",
            '<div class="pqc-math">$$H\\,R_z(\\phi)\\,H='
            "\\begin{pmatrix}\\cos\\tfrac{\\phi}{2}&-i\\sin\\tfrac{\\phi}{2}\\\\"
            "-i\\sin\\tfrac{\\phi}{2}&\\cos\\tfrac{\\phi}{2}\\end{pmatrix}$$</div>"
            '<div class="pqc-math">$$P_{\\mathrm{interf}}(0)=\\cos^2\\tfrac{\\phi}{2},'
            "\\qquad P_{\\mathrm{interf}}(1)=\\sin^2\\tfrac{\\phi}{2}$$</div>"
            "<p>At &phi; = 0 the two paths add constructively into P(0) = 1; at "
            "&phi; = &pi; they cancel into P(1) = 1. Those two bars below the sphere "
            "are this equation, computed by Qiskit and cross-checked against NumPy "
            "to 1e-9.</p>",
        ),
    ],
    1: [
        (
            "The Quantum Fourier Transform",
            '<div class="pqc-math">$$\\mathrm{QFT}_M|x\\rangle='
            "\\frac{1}{\\sqrt{M}}\\sum_{k=0}^{M-1}e^{2\\pi i\\,xk/M}|k\\rangle,"
            "\\qquad M=2^{n}$$</div>"
            "<p>Built explicitly from Hadamards, controlled-phase gates "
            "$\\mathrm{CP}(\\pi/2^{j})$ and bit-reversal swaps &mdash; no Aer, no "
            "transpile. The NumPy fallback is "
            "$\\mathrm{ifft}(\\psi,\\ \\mathrm{norm}='ortho')$.</p>",
        ),
        (
            "Why the peaks encode the period r",
            '<div class="pqc-math">$$\\frac{1}{\\sqrt{M}}\\sum_{x=0}^{M-1}'
            "|x\\rangle\\,|a^{x}\\bmod N\\rangle$$</div>"
            "<p>Measuring the second register collapses the pair to "
            "$x\\equiv x_0 \\pmod r$, leaving the uniform comb "
            "$\\frac{1}{\\sqrt L}\\sum_{j=0}^{L-1}|x_0+jr\\rangle$. After the QFT:</p>"
            '<div class="pqc-math">$$\\alpha(k)=\\frac{1}{L}\\sum_{j=0}^{L-1}'
            "e^{2\\pi i\\,(x_0+jr)k/M}$$</div>"
            "<p>&alpha;(k) is maximal exactly when $r k / M\\in\\mathbb{Z}$, so "
            "probability piles up near $k\\approx m\\,M/r$ and the spacing between "
            "spikes is $M/r$.</p>",
        ),
        (
            "Continued fractions recover m/r, then the factors",
            '<div class="pqc-math">$$\\left|\\frac{k}{M}-\\frac{m}{r}\\right|'
            "\\le\\frac{1}{2M}\\;\\Longrightarrow\\;\\frac{m}{r}\\text{ is a "
            "convergent of }\\frac{k}{M}$$</div>"
            '<div class="pqc-math">$$p=\\gcd\\!\\left(a^{r/2}-1,\\,N\\right),'
            "\\qquad q=\\gcd\\!\\left(a^{r/2}+1,\\,N\\right)$$</div>"
            "<p>Candidate denominators are verified with $a^{r}\\equiv 1 "
            "\\pmod N$ before use. Honest failure modes are surfaced instead of "
            "hidden: k = 0 carries no period, odd r cannot be halved, and a trivial "
            "root means the sampled k was unlucky &mdash; each emits its own "
            "RETRY_* status and a fresh shot.</p>",
        ),
    ],
    2: [
        (
            "Lattice, determinant and unimodular invariance",
            '<div class="pqc-math">$$\\mathcal{L}(B)=\\left\\{zB\\;:\\;'
            "z\\in\\mathbb{Z}^{d}\\right\\},\\qquad \\det\\mathcal{L}=|\\det B|$$</div>"
            '<div class="pqc-math">$$U\\in\\mathbb{Z}^{d\\times d},\\;\\det U=\\pm 1'
            "\\;\\Longrightarrow\\;U^{-1}\\in\\mathbb{Z}^{d\\times d},\\;"
            "\\mathcal{L}(UB)=\\mathcal{L}(B)$$</div>"
            "<p>Basis vectors are the <b>rows</b> of B. Multiplying by a unimodular "
            "U re-describes the identical lattice and preserves the determinant "
            "&mdash; which is why the shaded parallelogram keeps its area while its "
            "shape collapses.</p>",
        ),
        (
            "Hadamard ratio: a quality score for a basis",
            '<div class="pqc-math">$$h(B)=\\left(\\frac{|\\det B|}{'
            "\\prod_{i=1}^{d}\\|b_i\\|_2}\\right)^{1/d}\\in(0,1]$$</div>"
            '<div class="pqc-math">$$h\\!\\begin{pmatrix}4&1\\\\1&4\\end{pmatrix}'
            "=\\sqrt{\\tfrac{15}{17}}\\approx 0.939,\\qquad "
            "h\\!\\begin{pmatrix}43&22\\\\13&7\\end{pmatrix}\\approx 0.145$$</div>"
            "<p>Both bases have det = 15 and generate the same points, yet one "
            "scores 0.939 and the other 0.145. h = 1 means perfectly orthogonal; "
            "LLL pushes a basis back toward the top of this range.</p>",
        ),
        (
            "SVP, CVP and why Babai rounding fails on a skewed basis",
            '<div class="pqc-math">$$\\lambda_1=\\min_{v\\in\\mathcal{L},\\,v\\neq 0}'
            "\\|v\\|_2=\\sqrt{17}\\approx 4.123$$</div>"
            '<div class="pqc-math">$$\\hat z=\\mathrm{round}\\!\\left(TB^{-1}'
            "\\right),\\qquad p_B=\\hat z B,\\qquad "
            "\\|T-p_B\\|\\le\\tfrac12\\sum_i\\|b_i^{*}\\|$$</div>"
            "<p>With $T=(6.8,\\,5.1)$: the good basis rounds to $\\hat z=(1,1)$, "
            "point (5, 5), error <b>1.803</b> &le; &lambda;&#8321;/2 = 2.062. The "
            "skewed basis rounds to $\\hat z=(-1,5)$, point (22, 13), error "
            "<b>17.13</b>. Same lattice, same target, 9.5&times; the error.</p>",
        ),
        (
            "LLL conditions and the hardness escalation",
            '<div class="pqc-math">$$|\\mu_{k,j}|\\le\\tfrac12\\quad(d>j),\\qquad '
            "\\|b_k^{*}\\|^2\\ge(\\delta-\\mu_{k,k-1}^{2})\\,\\|b_{k-1}^{*}\\|^2,"
            "\\quad \\delta=0.75$$</div>"
            '<div class="pqc-math">$$\\log_2 \\text{ops}_{\\text{classical}}'
            "\\approx 0.292\\,d,\\qquad \\log_2 \\text{ops}_{\\text{quantum}}"
            "\\approx 0.265\\,d$$</div>"
            "<p>For ML-KEM-768, $d=768$ gives $\\approx 2^{203}$ quantum "
            "operations &mdash; the toy grids in 2D and 3D exist to make that wall "
            "visible, not to imply it is climbable.</p>",
        ),
    ],
}

_MATH_BLOCKS[3] = [
    (
        "Learning With Errors: the key equation",
        '<div class="pqc-math">$$\\mathbf{t}=A\\mathbf{s}+\\mathbf{e}\\bmod q,'
        "\\qquad A\\in\\mathbb{Z}_q^{m\\times n},\\;\\mathbf{s}\\in\\{-1,0,1\\}^n,"
        "\\;q=97,\\;n=8,\\;m=12$$</div>"
        "<p>Every public row is a linear equation deliberately polluted with a "
        "small error. Recovering $\\mathbf{s}$ without the error is easy; "
        "recovering it with the error is the LWE problem.</p>",
    ),
    (
        "Encrypting one bit, and the noise that survives decryption",
        '<div class="pqc-math">$$\\mathbf{u}_j=A^{\\top}\\mathbf{r}_j+\\mathbf{e}_1,'
        "\\qquad v_j=\\mathbf{t}^{\\top}\\mathbf{r}_j+e_2+\\mu_j\\lfloor q/2\\rfloor"
        "\\pmod q$$</div>"
        '<div class="pqc-math">$$d_j=v_j-\\mathbf{u}_j^{\\top}\\mathbf{s}'
        "=\\mu_j\\lfloor q/2\\rfloor+\\Delta_j,\\qquad "
        "\\Delta_j=\\mathbf{e}^{\\top}\\mathbf{r}_j-\\mathbf{s}^{\\top}\\mathbf{e}_1+e_2$$</div>"
        '<div class="pqc-math">$$\\mathrm{Var}(\\Delta)=\\sigma^2\\|\\mathbf{r}\\|^2'
        "+\\sigma^2\\|\\mathbf{s}\\|^2+\\sigma^2=(3+4+1)\\sigma^2,\\qquad "
        "\\mathrm{SD}(\\Delta)=\\sqrt{8}\\,\\sigma$$</div>"
        "<p>With $\\|\\mathbf{r}\\|_1=3$ and $2\\le\\|\\mathbf{s}\\|_1\\le4$ the "
        "residual is a sum of three independent Gaussian terms &mdash; that factor "
        "$\\sqrt{8}$ is the whole safety margin.</p>",
    ),
    (
        "The decode threshold and the Goldilocks band",
        '<div class="pqc-math">$$\\hat\\mu_j=\\begin{cases}0,&|d_j-\\mu_j'
        "\\lfloor q/2\\rfloor|\\le q/4=24.25\\\\ 1,&\\text{otherwise}\\end{cases}"
        "$$</div>"
        '<div class="pqc-math">$$\\sigma=0:\\;\\Delta=0\\;\\Rightarrow\\;'
        "\\text{receiver and attacker both exact (BREACHED)}$$</div>"
        '<div class="pqc-math">$$\\sigma=1.5:\\;\\mathrm{SD}(\\Delta)=4.24,\\;'
        "\\text{wall }23=5.42\\,\\mathrm{SD}\\;\\Rightarrow\\;"
        "\\text{receiver 0 bit errors}$$</div>"
        "<p>The 19-character payload is 152 bits. At $\\sigma=1.5$ all 152 bits "
        "decode, while the attacker's $\\mathbb{F}_{97}$ solve is scrambled past a "
        "25 % bit error rate. Push $\\sigma\\ge q/4$ and the residual crosses the "
        "wall for everyone: decryption failure, not security.</p>",
    ),
    (
        "Why the attacker cannot just solve the system",
        '<div class="pqc-math">$$A_{[:n]}\\hat{\\mathbf{s}}=\\mathbf{t}_{[:n]}'
        "\\pmod{97}\\;\\Longrightarrow\\;\\hat{\\mathbf{s}}=\\mathbf{s}+"
        "A_{[:n]}^{-1}\\mathbf{e}_{[:n]}$$</div>"
        "<p>Gaussian elimination over $\\mathbb{F}_{97}$ is exact and cheap &mdash; "
        "it is only correct when $\\mathbf{e}_{[:n]}=\\mathbf{0}$. Any non-zero "
        "noise is amplified by the inverse matrix and spreads uniformly across "
        "$\\mathbb{Z}_{97}^{8}$, which is why $\\sigma=0$ is a demonstration and "
        "$\\sigma=1.5$ is a defence.</p>",
    ),
]

_MATH_BLOCKS[4] = [
    (
        "Same QFT, two very different inputs",
        '<div class="pqc-math">$$\\mathrm{QFT}_M\\,\\frac{1}{\\sqrt{M}}'
        "\\sum_{x=0}^{M-1}e^{-2\\pi i\\,(\\langle a(x),\\mathbf{s}\\rangle+"
        "e_x\\bmod q)/q}\\,|x\\rangle$$</div>"
        "<p>For RSA the phase is exactly periodic in x, so amplitudes add "
        "coherently and probability concentrates near $k=mM/r$. For LWE the "
        "$\\bmod\\,q$ wrap and the noise $e_x$ destroy that periodicity, so the "
        "phases are effectively random.</p>",
    ),
    (
        "Peaks for RSA, a flat haze for LWE",
        '<div class="pqc-math">$$\\alpha_{\\mathrm{RSA}}(k)=\\frac1L\\sum_{j=0}^{L-1}'
        "e^{2\\pi i\\,(x_0+jr)k/M}\\;\\Rightarrow\\;"
        "\\left|\\alpha_{\\mathrm{RSA}}\\right|^2\\text{ spikes at }k\\approx mM/r$$</div>"
        '<div class="pqc-math">$$\\mathrm{SNR}=\\frac{P_{\\max}}'
        "{\\overline{P}_{k\\neq k^{*}}},\\qquad "
        "H_{\\mathrm{norm}}=\\frac{-\\sum_k P_k\\log_2 P_k}{\\log_2 M}$$</div>"
        "<p>RSA keeps a high SNR and low entropy at every noise level; LWE starts "
        "sharp at $\\sigma=0$ and melts toward SNR &rarr; 1 and "
        "$H_{\\mathrm{norm}}\\rightarrow 1$ as $\\sigma$ grows.</p>",
    ),
    (
        "Why RSA is on the clock and ML-KEM is not",
        '<div class="pqc-math">$$T_{\\text{Shor}}(n_{\\text{bits}})='
        "\\mathrm{poly}(n_{\\text{bits}}),\\qquad "
        "T_{\\text{best classical}}=\\exp\\!\\left(O(n^{1/3}\\log^{2/3}n)\\right)$$</div>"
        "<p>Doubling an RSA key only doubles a polynomial &mdash; it does not "
        "restore exponential hardness. Lattice problems have no known "
        "polynomial-time quantum algorithm, which is why NIST standardised ML-KEM "
        "(FIPS 203) on Module-LWE instead of patching RSA.</p>",
    ),
]

_CLOSING_BODY = (
    '<div class="pqc-act">'
    '<div class="pqc-act-head"><span class="pqc-act-num">Close</span>'
    "<div><h2>What this changes for a cloud digital twin</h2>"
    '<p class="pqc-muted">Classical, quantum and lattice-PQC side by side.</p>'
    "</div></div>"

    '<div class="pqc-scroll"><table class="pqc-table">'
    "<thead><tr><th>Scheme</th><th>Hardness assumption</th>"
    "<th>Broken by Shor?</th><th>Typical sizes</th><th>Action</th></tr></thead>"
    "<tbody>"
    "<tr><td><b>RSA-2048</b></td><td>Integer factorisation</td>"
    '<td class="pqc-bad">Yes &mdash; polynomial time</td>'
    "<td>256 B public key</td><td>Migrate</td></tr>"
    "<tr><td><b>ECC-256</b></td><td>Elliptic-curve discrete log</td>"
    '<td class="pqc-bad">Yes &mdash; polynomial time</td>'
    "<td>32 B public key</td><td>Hybrid only</td></tr>"
    "<tr><td><b>ML-KEM-768</b> (Kyber)</td><td>Module-LWE, dimension 768</td>"
    '<td class="pqc-good">No known quantum attack</td>'
    "<td>1184 B key &middot; 1088 B ciphertext</td>"
    "<td>NIST FIPS 203 (2024)</td></tr>"
    "</tbody></table></div>"

    '<div class="pqc-grid">'
    '<div class="pqc-card"><h3>Three things to take away</h3>'
    "<ul>"
    "<li><b>Phase is the resource.</b> Superposition is the headline, but "
    "interference is the mechanism &mdash; Shor's QFT steers it.</li>"
    "<li><b>Bases are descriptions.</b> The lattice never changes; a skewed basis "
    "only hides the short vectors that rounding needs.</li>"
    "<li><b>Noise is armour.</b> LWE keeps the receiver's residual far inside "
    "&plusmn;q/4 while the attacker's solve dissolves.</li>"
    "</ul></div>"
    '<div class="pqc-card"><h3>Migration path for the OH2 twin</h3>'
    "<ul>"
    "<li>Inventory every telemetry link and label its harvest-now risk.</li>"
    "<li>Deploy <b>hybrid X25519 + ML-KEM-768</b> so a break needs both problems "
    "solved at once.</li>"
    "<li>Keep crypto-agile key rotation: algorithm changes should be a config "
    "push, not a firmware project.</li>"
    "</ul></div>"
    "</div>"

    '<p class="pqc-foot">Framing: Intrino &mdash; &quot;Two Frontiers, One New '
    'Dimension&quot;. Digital Twin &times; Spatial Technologies &times; AI '
    "&times; Quantum Computing, with the &#8377;75 Lakhs / 13-minute OH2 downtime "
    "risk as the business anchor. All visuals are standard "
    "<code>go.Figure</code> outputs plus inline JS, so the saved Kaggle view stays "
    "interactive without a kernel.</p></div>"
)

