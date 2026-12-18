"""Rebuild the profile illustrations with Python 3.10+ and no network."""

from base64 import b64encode
from html import escape
from pathlib import Path
from random import Random
from textwrap import wrap
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
C, B, P, G, W, M = "#00D9FF", "#388BFD", "#A855F7", "#39D98A", "#F0F6FC", "#A9BAD2"
GR = "url(#ice)"
MONO = 'font-family="Consolas,Menlo,monospace"'
STYLE = """
text{font-family:Arial,Helvetica,sans-serif}
text[font-family]{font-family:Consolas,Menlo,monospace}
@keyframes drift{50%{transform:translateY(-5px)}}
@keyframes blink{50%{opacity:.08}}
@keyframes turn{to{transform:rotate(360deg)}}
@keyframes travel{to{stroke-dashoffset:-100}}
@keyframes reveal{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0)}}
@keyframes shine{50%{opacity:1;stroke:#00d9ff}}
.float{animation:drift 5s ease-in-out infinite}
.pulse{animation:blink 4s ease-in-out infinite}
.cursor{animation:blink 1.25s steps(2) infinite}
.spin{animation:turn 28s linear infinite}
.signal{stroke-dasharray:6 94;animation:travel 6s linear infinite}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.motion{display:none}}
"""
DEFS = f"""<defs>
<linearGradient id="ice" x2="1" y2=".25"><stop stop-color="{C}"/><stop offset=".49" stop-color="#639AFF"/><stop offset="1" stop-color="#C17BFF"/></linearGradient>
<linearGradient id="night" x2=".8" y2="1"><stop stop-color="#0D1526"/><stop offset="1" stop-color="#070B14"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#6734B5" stop-opacity=".55"/><stop offset=".63" stop-color="#193D93" stop-opacity=".32"/><stop offset="1" stop-color="#112142" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#6886BD" opacity=".26"/></pattern>
</defs>"""


def txt(x, y, s, size=20, color=W, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" {extra}>{escape(str(s))}</text>'


def box(x, y, w, h, r=12, fill="#111C32", stroke="none", attrs=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {attrs}/>'


def dot(x, y, r=3, c=C, attrs=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {attrs}/>'


def path(d, c=C, width=2, attrs=""):
    return f'<path d="{d}" stroke="{c}" stroke-width="{width}" fill="none" stroke-linejoin="round" stroke-linecap="round" {attrs}/>'


def group(x, y, body, scale=1, attrs=""):
    return f'<g transform="translate({x} {y}) scale({scale})" {attrs}>{body}</g>'


def signal(d, delay=0, speed=6):
    return path(d, "#364D78", 1.5) + path(
        d,
        C,
        2.4,
        f'pathLength="100" class="signal" style="animation-delay:{delay}s;animation-duration:{speed}s"',
    )


def img(data, x, y, w, h, mime="png"):
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/{mime};base64,{b64encode(data).decode()}"/>'


def svg(w, h, title, body, css="", frame=True, gap=0):
    if frame:
        body = (
            box(1, 1, w - 2, h - 2, 20, "url(#night)", "#2D4165")
            + body
            + box(
                1,
                1,
                w - 2,
                h - 2,
                20,
                "none",
                GR,
                'opacity=".72" pathLength="100" class="signal" style="animation-duration:18s"',
            )
        )
    h += gap
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{escape(title)}</title><style>{STYLE}{css}</style>{DEFS}
{body}</svg>
'''


def save(name, data):
    ET.fromstring(data)
    dest = ASSETS / (name + ".svg")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data.encode())


def sky(w, h):
    rng = Random(29)
    out = box(2, 2, w - 4, h - 4, 20, "url(#grid)")
    for i in range(w // 10):
        x, y = rng.randint(14, w - 14), rng.randint(14, h - 14)
        out += dot(
            x,
            y,
            rng.choice([0.6, 0.9, 1.4]),
            rng.choice([C, M, P]),
            f'opacity=".6" class="pulse" style="animation-delay:-{i % 9 * 0.4:.1f}s"',
        )
    for x, y in [(w - 115, 38), (w - 168, h - 55), (20, h - 89)]:
        out += group(
            x,
            y,
            path("M-60 8 0 0 33 27 84 18M0 0 42 -25 33 27", B, 1)
            + dot(0, 0)
            + dot(33, 27, 3, P)
            + dot(42, -25, 2, W),
            attrs='opacity=".42"',
        )
    return out


def waves(w, h, amp):
    lines = ""
    for i in range(22):
        a = i / 22
        d = f"M5 {h - 20 - amp * a:.1f} C{w * 0.32:.0f} {h - amp * 2 + amp * 2.5 * a:.2f} {w * 0.48:.0f} {h + amp * 1.5 - amp * a:.2f} {w - 5} {h - 20 - amp * a:.2f}"
        lines += path(d, GR, 1, 'opacity=".38"')
    return f'<g class="float">{lines}</g>'


def hero(mobile):
    w, h = (520, 576) if mobile else (1000, 390)
    x, y = (260, 155) if mobile else (193, 187)
    ring = dot(0, 0, 194, "url(#halo)") + dot(
        0, 0, 127, "#111931", 'stroke="url(#ice)" stroke-width="3"'
    )
    ring += dot(0, 0, 117, "url(#halo)")
    ring += (
        '<clipPath id="portrait"><circle r="123"/></clipPath><g clip-path="url(#portrait)">'
        + img((ASSETS / "avatar.png").read_bytes(), -160, -129, 320, 265)
        + "</g>"
    )
    ring += (
        '<g class="spin">'
        + dot(0, 0, 136, "none", 'stroke="url(#ice)" stroke-width="2" stroke-dasharray="174 28 55 170"')
        + dot(136, 0, 5, W)
        + dot(-136, 0, 4, C)
        + "</g>"
    )
    ring += (
        '<g class="spin" style="animation-direction:reverse;animation-duration:46s">'
        + dot(0, 0, 157, "none", 'stroke="#5776A8" stroke-dasharray="2 9"')
        + dot(0, -157, 4, P)
        + dot(0, 157, 4, C)
        + "</g>"
    )
    for i, (dx, dy, s) in enumerate([(-126, -94, "</>"), (133, -74, "λ"), (112, 110, "{ }")]):
        ring += group(
            dx,
            dy,
            '<g class="float" style="animation-delay:-'
            + str(i)
            + 's">'
            + box(-22, -20, 44, 40, 12, "#101C36", "#3B5077")
            + txt(0, 6, s, 17, [C, "#CE9BFF", W][i], 700, MONO + ' text-anchor="middle"')
            + "</g>",
        )
    body = sky(w, h) + waves(w, h, 35) + group(x, y, ring, 0.81 if mobile else 1)
    tx, ty = (260, 324) if mobile else (391, 85)
    anchor = 'text-anchor="middle"' if mobile else ""
    body += txt(
        tx,
        ty,
        "AMIRTHAVARSSHAN K   /   @VARSSHANCODER",
        16,
        C,
        600,
        MONO + ' letter-spacing="1" ' + anchor,
    )
    body += f'<text x="{tx}" y="{ty + 74}" {anchor} fill="{W}" font-size="{54 if mobile else 65}" font-weight="700" letter-spacing="-2.6" style="animation:reveal 1s ease-out">Hey, I’m <tspan fill="url(#ice)">Varsshan</tspan></text>'
    roles = [
        "Agentic AI Engineer in Progress",
        "Full-Stack Developer",
        "AI Automation Developer",
        "Future Forward Deployed Engineer",
        "Building Intelligent Systems",
        "Exploring Autonomous AI Agents",
    ]
    css = ""
    for i, role in enumerate(roles):
        size = 21 if mobile else 25
        width = round(len(role) * size * 0.603)
        start = tx - width // 2 if mobile else tx
        # Each frame is a complete label with a static first-frame fallback.
        css += f"@keyframes r{i}{{0%{{opacity:1;clip-path:inset(0 100% 0 0)}}5%,14%{{opacity:1;clip-path:inset(0)}}16.66%,100%{{opacity:0;clip-path:inset(0 100% 0 0)}}}}"
        body += (
            f'<g opacity="{int(i == 0)}" style="transform-box:fill-box;animation:r{i} 36s steps({len(role)}) {i * 6}s infinite">'
            + txt(
                start,
                ty + 123,
                role,
                size,
                C,
                500,
                MONO + f' textLength="{width}" lengthAdjust="spacingAndGlyphs"',
            )
            + box(start + width + 5, ty + 103, 3, 24, 1, C, attrs='class="cursor"')
            + "</g>"
        )
    body += txt(
        tx,
        ty + 168,
        "Building AI systems that understand, reason, and act.",
        19 if mobile else 22,
        W,
        400,
        anchor,
    )
    body += txt(
        tx,
        ty + 208,
        "Chennai, India    /    B.Sc. Computer Science · AI & ML",
        17 if mobile else 19,
        M,
        400,
        anchor,
    )
    save(
        "hero-banner" + ("-mobile" if mobile else ""),
        svg(w, h, "Hey, I'm Varsshan · Aspiring agentic AI engineer", body, css),
    )


def terminal():
    out = box(2, 2, 796, 48, 18, "#101B30") + path("M2 50H798", "#243753", 1)
    for i, c in enumerate([P, B, C]):
        out += dot(28 + i * 19, 26, 5, c)
    out += txt(400, 32, "varsshan  ~  profile.sh", 17, M, 500, MONO + ' text-anchor="middle"')
    rows = [
        ("$ whoami", C),
        ("  Amirthavarsshan K  /  Chennai, India", W),
        ("  B.Sc. Computer Science with AI & ML  ·  BIHER", M),
        ("$ current_focus", C),
        ("  Agentic AI · Harness engineering · MCP servers", W),
        ("  Multi-agent orchestration · Production AI systems", W),
        ("$ career_goal --by 2029", C),
        ("  Agentic AI Engineer + Forward Deployed Engineer", W),
    ]
    for i, (s, c) in enumerate(rows):
        y = 85 + i * 29 + (i >= 3) * 12 + (i >= 6) * 12
        dur = 0.75 if c == C else 0.35
        out += txt(
            28,
            y,
            s,
            21,
            c,
            500,
            MONO
            + f' textLength="{len(s) * 12}" lengthAdjust="spacingAndGlyphs" xml:space="preserve" style="transform-box:fill-box;animation:reveal {dur}s steps({len(s)}) {i * 0.8}s both"',
        )
    out += box(34 + len(rows[-1][0]) * 12, 295, 10, 20, 1, G, attrs='class="cursor"')
    save("terminal-intro", svg(800, 342, "Amirthavarsshan K · Focus and career goals", out))


# Line icons share a 24-unit grid.
ICONS = {
    "flame": "M12 2Q21 9 21 15A9 8 0 0 1 3 15Q3 9 8 6L9 11Q13 8 12 2ZM12 13Q6 21 12 22Q18 21 12 13Z",
    "code": "M7 6 1 12 7 18M17 6 23 12 17 18M14 3 10 21",
    "layers": "M2 7 12 2 22 7 12 12ZM2 12 12 17 22 12M2 17 12 22 22 17",
    "cpu": "M5 5H19V19H5ZM9 9H15V15H9ZM9 2V5M15 2V5M9 19V22M15 19V22M2 9H5M2 15H5M19 9H22M19 15H22",
    "bot": "M12 6V2H9M4 6H20V20H4ZM8 11V13M16 11V13M10 16H14M1 11V15M23 11V15",
    "ui": "M2 4H22V20H2ZM2 9H22M6 6.5H7M9 9V20",
    "db": "M3 6C3 1 21 1 21 6S3 11 3 6V18C3 23 21 23 21 18V6M3 12C3 17 21 17 21 12",
    "plan": "M4 2H16L20 6V22H4ZM8 9H15M8 13H16M8 17H13",
    "check": "M12 2 21 6V12Q20 19 12 22Q4 19 3 12V6ZM8 12 11 15 16 9",
    "chat": "M2 3H22V17H11L5 22V17H2ZM7 9H17M7 12H13",
    "network": "M9 2H15V8H9ZM12 8V12M5 16V12H19V16M2 16H8V22H2ZM16 16H22V22H16Z",
    "tool": "M14 3A6 6 0 0 0 7 10L2 16 7 21 13 15A7 7 0 0 0 21 7L16 11 11 7Z",
    "music": "M2 9V15M6 5V19M10 2V22M14 7V17M18 4V20M22 9V15",
    "school": "M1 8 12 3 23 8 12 13ZM5 11V17Q12 22 19 17V11M23 8V16",
    "cube": "M12 1 22 6V18L12 23 2 18V6ZM2 6 12 12 22 6M12 12V23",
    "mic": "M8 5A4 4 0 0 1 16 5V12A4 4 0 0 1 8 12ZM4 11A8 8 0 0 0 20 11M12 19V23M8 23H16",
    "book": "M12 6Q7 2 1 4V19Q7 17 12 21Q17 17 23 19V4Q17 2 12 6V21",
    "email": "M1 4H23V20H1ZM2 5 12 13 22 5",
    "instagram": "M8 2H16Q22 2 22 8V16Q22 22 16 22H8Q2 22 2 16V8Q2 2 8 2ZM16 12A4 4 0 1 1 8 12A4 4 0 1 1 16 12M17.5 6.5H17.6",
    "linkedin": "M3 8V21H6V8ZM3 4A1.5 1.5 0 1 0 6 4A1.5 1.5 0 1 0 3 4M10 21V8H13V10Q21 4 21 14V21H18V14Q18 9 13 13V21Z",
    "github": "M8 22V19Q8 16 10 16C4 16 1 11 4 6L4 2 9 4Q12 3 15 4L20 2 20 6C23 11 20 16 14 16Q16 16 16 19V22M8 19Q4 20 3 17L1 16",
}


def icon(name, x, y, size, color=C):
    return group(x, y, path(ICONS[name], color, 1.8), size / 24)


PROJECTS = [
    (
        "swaro",
        "SWARO",
        "Design documented",
        "music",
        "A music search agent that takes requests in plain English.",
        "Planned · Listening history, recommendations and weather scenes.",
        [("ui", "Flutter / Dart"), ("code", "TypeScript"), ("cpu", "Groq")],
    ),
    (
        "college-lms",
        "College LMS",
        "In development",
        "school",
        "I coordinate development and write code for our college LMS.",
        "Student, faculty and HOD dashboards for assignments and attendance.",
        [("ui", "React / Redux"), ("code", "Node.js"), ("db", "PostgreSQL")],
    ),
    (
        "varsh-sandbox",
        "Varsh Sandbox",
        "Planned",
        "cube",
        "A workspace for tracing how agents plan tasks and call tools.",
        "Design goals · Isolated execution, shared context and monitoring.",
        [("ui", "Electron"), ("code", "Python / TS"), ("network", "MCP")],
    ),
    (
        "jarvis",
        "JARVIS",
        "Android prototype",
        "mic",
        "A voice assistant that connects Android commands to a Python API.",
        "Next · Desktop control, browser tasks and multi-agent planning.",
        [("code", "Kotlin"), ("network", "FastAPI"), ("bot", "CrewAI")],
    ),
    (
        "student-os",
        "Student OS AI",
        "In development",
        "book",
        "ScholarOS turns course material into notes and flashcards.",
        "Includes tutor chat, attendance tracking and study plans.",
        [("ui", "Next.js"), ("network", "FastAPI"), ("cpu", "Groq")],
    ),
]


def project(item, mobile):
    slug, name, state, mark, desc, detail, stack = item
    w, h = (560, 282) if mobile else (960, 202)
    cx, cy = (61, 56) if mobile else (101, 101)
    out = dot(cx, cy, cy, "url(#halo)")
    art = ""
    for i in range(3):
        art += group(
            0,
            38 - i * 17,
            path(
                "M-72 0 0 -36 72 0 0 36Z", GR, 1.8, f'opacity="{0.36 + 0.26 * i}" style="fill:#0D1A39"'
            ),
        )
    art += path("M-72 4V38M72 4V38M0 40V74", B, 1, 'opacity=".6"')
    art += (
        '<g class="float">' + icon(mark, -30, -51, 60, W) + "</g>" + dot(0, 40, 3, C) + dot(72, 4, 3, P)
    )
    out += group(cx, cy, art, 0.57 if mobile else 1)
    x = 122 if mobile else 210
    out += txt(x, 66 if mobile else 54, name, 36, W, 700)
    size = 16
    color = G if state == "In development" else "#C493FF" if state == "Planned" else C
    out += txt(w - 28, 62 if mobile else 51, state, size, color, 600, 'text-anchor="end"')
    x, y = (25, 124) if mobile else (210, 96)
    for s, c in [(desc, W), (detail, M)]:
        if mobile:
            for line in wrap(s, 50):
                out += txt(x, y, line, 21, c)
                y += 26
        else:
            out += txt(x, y, s, 21, c)
            y += 30
    for i, (symbol, label) in enumerate(stack):
        left = x + i * (173 if mobile else 200)
        out += icon(symbol, left, h - 46 if mobile else h - 47, 22) + txt(
            left + 31, h - 28, label, 18, M, 500
        )
    save(
        "projects/" + slug + ("-mobile" if mobile else ""), svg(w, h, name + " · " + state, out, gap=14)
    )


def skills():
    """Render the toolkit from bundled SVG marks and line icons for concepts."""
    import re

    cards = [
        (
            "languages",
            "Languages",
            "code",
            [
                ("python", "Python"),
                ("typescript", "TypeScript"),
                ("javascript", "JavaScript"),
                ("dart", "Dart"),
                ("kotlin", "Kotlin"),
                ("db", "SQL"),
                ("c", "C"),
                ("cplusplus", "C++"),
                ("java", "Java"),
                ("rust", "Rust"),
            ],
            9,
        ),
        (
            "ai-engineering",
            "AI & machine learning",
            "cpu",
            [
                ("pytorch", "PyTorch"),
                ("tensorflow", "TensorFlow"),
                ("scikitlearn", "scikit-learn"),
                ("numpy", "NumPy"),
                ("pandas", "pandas"),
                ("huggingface", "Hugging Face"),
                ("chat", "NLP"),
                ("check", "LLM eval"),
                ("book", "Adv. RAG"),
            ],
            7,
        ),
        (
            "agentic-ai",
            "Agents & automation",
            "bot",
            [
                ("mcp", "MCP"),
                ("crewai", "CrewAI"),
                ("langchain", "LangChain"),
                ("tool", "Tool calls"),
                ("book", "Retrieval"),
                ("bot", "AI agents"),
                ("langgraph", "LangGraph"),
                ("network", "Harnesses"),
            ],
            6,
        ),
        (
            "infrastructure",
            "Inference",
            "layers",
            [
                ("groq", "Groq"),
                ("gemini", "Gemini API"),
                ("openai", "OpenAI API"),
                ("cpu", "LLMs"),
                ("ollama", "Ollama"),
                ("code", "llama.cpp"),
                ("vllm", "vLLM"),
                ("cube", "GGUF"),
            ],
            4,
        ),
        (
            "frontend",
            "Interfaces",
            "ui",
            [
                ("react", "React"),
                ("nextjs", "Next.js"),
                ("redux", "Redux"),
                ("vitejs", "Vite"),
                ("tailwindcss", "Tailwind"),
                ("html5", "HTML"),
                ("css", "CSS"),
                ("flutter", "Flutter"),
                ("electron", "Electron"),
            ],
            8,
        ),
        (
            "backend",
            "Backend & data",
            "db",
            [
                ("nodejs", "Node.js"),
                ("express", "Express"),
                ("fastapi", "FastAPI"),
                ("network", "REST"),
                ("prisma", "Prisma"),
                ("postgresql", "PostgreSQL"),
                ("supabase", "Supabase"),
                ("flame", "Hono"),
                ("grpc", "gRPC"),
                ("check", "Auth0"),
            ],
            7,
        ),
    ]
    for slug, name, symbol, items, known in cards:
        body = icon(symbol, 23, 20, 25) + txt(61, 41, name, 24, W, 700)
        body += path("M23 60H437", "#263754", 1)
        first = (len(items) + 1) // 2
        for idx, (key, label) in enumerate(items):
            row, col = divmod(idx, first)
            count = len(items) - first if row else first
            x, y = 230 + (col - (count - 1) / 2) * (436 / count), 101 + row * 90
            study = idx >= known
            body += box(
                x - 26,
                y - 26,
                52,
                52,
                14,
                "#201831" if study else "#122039",
                "#B582FF" if study else "#283B57",
                'stroke-width="1.6"',
            )
            if key in ICONS:
                body += icon(key, x - 15, y - 15, 30, "#D2AEFF" if study else C)
            else:
                raw = (ROOT / "scripts" / "icons" / f"{key}.svg").read_text(encoding="utf8")
                raw = raw.replace("currentColor", "#FF815E" if key == "groq" else W)
                raw = (
                    raw.replace("#47848f", "#9FE6FF")
                    .replace("#0074BD", "#57C8FF")
                    .replace("#461816", "#E04E38")
                )
                raw = re.sub(r'(<svg\b[^>]*?) (?:height|width)="[^"]+"', r"\1", raw, count=1)
                raw = re.sub(r'(<svg\b[^>]*?) (?:height|width)="[^"]+"', r"\1", raw, count=1)
                if key in {"express", "rust"}:
                    raw = raw.replace("<svg ", '<svg fill="#F0F6FC" ', 1)
                if key in {"prisma", "pandas", "langchain", "langgraph"}:
                    raw = re.sub(r"#[0123][0-9a-fA-F]{5}\b", "#C5DDF7", raw)
                for ident in re.findall(r'\bid="([^"]+)"', raw):
                    raw = (
                        raw.replace(f'id="{ident}"', f'id="{key}-{ident}"')
                        .replace(f"#{ident})", f"#{key}-{ident})")
                        .replace(f'="#{ident}"', f'="#{key}-{ident}"')
                    )
                body += raw[raw.index("<svg ") :].replace(
                    "<svg ", f'<svg x="{x - 17}" y="{y - 17}" width="34" height="34" ', 1
                )
            body += txt(
                x,
                y + 46,
                label,
                14 if len(label) > 9 else 15,
                "#D6B6FF" if study else W,
                500,
                'text-anchor="middle"',
            )
        save("skills/" + slug, svg(460, 258, name, body, gap=10))


def architecture():
    names = [
        ("chat", "User request"),
        ("network", "AI orchestrator"),
        ("plan", "Planning & reasoning"),
        ("bot", "Specialized AI agents"),
        ("tool", "MCP servers & external tools"),
        ("db", "Memory & knowledge retrieval"),
        ("check", "Execution & verification"),
        ("chat", "Final response"),
    ]
    out = ""
    for i, (symbol, label) in enumerate(names):
        y = 40 + 60 * i
        if i < 7:
            out += signal(f"M50 {y + 15}v30", i - 8, 1) + path(f"M45 {y + 38}l5 6 5 -6", M, 1.6)
        out += dot(50, y, 25, "url(#halo)") + dot(
            50,
            y,
            15,
            "#101E34",
            f'stroke="#456895" stroke-width="2" style="animation:shine 8s {i - 4}s infinite"',
        )
        out += txt(50, y + 5, str(i + 1), 15, C, 600, MONO + ' text-anchor="middle"')
        out += box(
            90,
            y - 24,
            496,
            48,
            12,
            "#0E192E",
            "#223456",
            f'style="animation:shine 8s {i - 4}s infinite"',
        )
        out += icon(symbol, 108, y - 13, 26, C if i % 2 == 0 else "#B699FF") + txt(
            153, y + 8, label, 24, W, 600
        )
    save(
        "agent-architecture", svg(610, 500, "Conceptual workflow from request to verified response", out)
    )


def roadmap(year, mobile=False):
    stages = [
        (
            "Foundations & product development",
            "Computer science, Python, data structures and algorithms",
            "Full-stack projects, AI APIs, SWARO and College LMS",
        ),
        (
            "Agentic AI engineering",
            "ML foundations, advanced RAG, MCP servers and teams of agents",
            "Evaluation, observability and open-source contributions",
        ),
        (
            "Production AI engineering",
            "Distributed systems, cloud deployments and inference tuning",
            "MLOps, LLMOps and internship preparation",
        ),
        (
            "Agentic AI & forward deployment",
            "Build and maintain AI systems with enterprise users",
            "Contribute to open-source infrastructure for AI agents",
        ),
    ]
    body = signal("M30 41V661" if mobile else "M44 64V462", 0, 9)
    for i, (title, a, b) in enumerate(stages):
        y = 63 + i * 132
        current = 2026 + i == year
        col = G if current else "#BE94FF"
        state = "NOW" if current else "GOAL" if 2026 + i > year else "PLAN"
        if mobile:
            y = 41 + i * 207
            if current:
                body += dot(30, y, 20, "#156357", 'class="pulse"')
            body += dot(30, y, 9, col) + txt(61, y + 6, f"{2026 + i}  /  {state}", 20, col, 600, MONO)
            body += txt(61, y + 44, title, 24, W, 700)
            for j, line in enumerate(wrap(a + " · " + b, 42)):
                body += txt(61, y + 78 + j * 27, line, 21, M)
            continue
        if current:
            body += dot(44, y, 23, "#156357", 'class="pulse"')
        body += dot(44, y, 10, col) + txt(74, y + 6, 2026 + i, 25, W, 700)
        body += txt(74, y + 30, state, 15, col, 600, MONO)
        body += (
            txt(174, y - 6, title, 26, W, 600) + txt(174, y + 28, a, 20, M) + txt(174, y + 55, b, 20, M)
        )
    return svg(
        520 if mobile else 830, 836 if mobile else 548, "Learning roadmap · Goals through 2029", body
    )


def main():
    from datetime import date

    for mobile in (True, False):
        hero(mobile)
        for item in PROJECTS:
            project(item, mobile)
    terminal()
    architecture()
    skills()
    save("career-roadmap", roadmap(date.today().year))
    save("career-roadmap-mobile", roadmap(date.today().year, True))
    for name in ["GitHub", "LinkedIn", "Instagram", "Email"]:
        save(
            "social/" + name.lower(),
            svg(178, 58, name, icon(name.lower(), 18, 16, 26) + txt(57, 36, name, 20, W, 600)),
        )
    save(
        "section-divider",
        svg(900, 22, "Section divider", signal("M3 11H897") + dot(450, 11, 5, P), frame=False),
    )
    body = sky(900, 230) + waves(900, 230, 46)
    for y, line, c in [
        (65, "Learning how intelligence works.", W),
        (107, "Building what intelligence can do.", GR),
    ]:
        body += txt(450, y, line, 36, c, 700, 'text-anchor="middle"')
    body += txt(450, 155, "Designed & Built by Varsshan", 19, M, 500, MONO + ' text-anchor="middle"')
    save("footer", svg(900, 230, "Designed and built by Varsshan", body))


if __name__ == "__main__":
    main()
