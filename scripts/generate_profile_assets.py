"""Generate the self-contained SVG visuals used by the profile README."""

from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
PROJECTS = ASSETS / "projects"

NAVY = "#0B1220"
PANEL = "#111C2E"
IVORY = "#F5F1E8"
MUTED = "#AAB7CA"
BLUE = "#4DA3FF"
CYAN = "#77D6FF"


def write_svg(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def header_svg() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-labelledby="title description">
  <title id="title">Muskan Chaudhary — Data Analyst and Business Analyst</title>
  <desc id="description">A dark navy animated banner with an analytics-inspired orbit and blue accent.</desc>
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{NAVY}"/>
      <stop offset="1" stop-color="#142642"/>
    </linearGradient>
    <linearGradient id="glow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0"/>
      <stop offset=".5" stop-color="{CYAN}" stop-opacity=".85"/>
      <stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="300" rx="26" fill="url(#background)"/>
  <circle cx="1030" cy="140" r="96" fill="none" stroke="{BLUE}" stroke-opacity=".16" stroke-width="1"/>
  <circle cx="1030" cy="140" r="66" fill="none" stroke="{CYAN}" stroke-opacity=".22" stroke-width="1"/>
  <circle cx="1030" cy="140" r="36" fill="{BLUE}" fill-opacity=".08"/>
  <g fill="{CYAN}">
    <circle cx="1030" cy="44" r="4"/>
    <circle cx="1126" cy="140" r="3"/>
    <circle cx="963" cy="207" r="3"/>
  </g>
  <circle r="5" fill="{CYAN}">
    <animateMotion dur="9s" repeatCount="indefinite" path="M1030 44 A96 96 0 1 1 1029.9 44"/>
  </circle>
  <path d="M845 221 C900 191 927 225 973 199 S1040 174 1090 192 S1144 204 1180 174" fill="none" stroke="url(#glow)" stroke-width="3">
    <animate attributeName="stroke-dasharray" values="0 420;190 230;0 420" dur="6s" repeatCount="indefinite"/>
  </path>
  <text x="74" y="91" fill="{BLUE}" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="700" letter-spacing="4">DATA · BUSINESS · INSIGHTS</text>
  <text x="70" y="157" fill="{IVORY}" font-family="Segoe UI, Arial, sans-serif" font-size="48" font-weight="700">Muskan Chaudhary</text>
  <text x="74" y="202" fill="{MUTED}" font-family="Segoe UI, Arial, sans-serif" font-size="30">Junior Data Analyst  |  Business Analyst</text>
  <rect x="74" y="234" width="288" height="3" rx="2" fill="{BLUE}">
    <animate attributeName="width" values="64;288;64" dur="5s" repeatCount="indefinite"/>
  </rect>
</svg>"""


def skills_svg() -> str:
    skills = [
        ("Excel", "01"),
        ("SQL", "02"),
        ("Power BI", "03"),
        ("Python", "04"),
        ("Data cleaning", "05"),
        ("Data analysis", "06"),
        ("Dashboards & reporting", "07"),
        ("Business insights", "08"),
    ]
    cards = []
    for index, (label, number) in enumerate(skills):
        x = 14 + (index % 2) * 198
        y = 18 + (index // 2) * 71
        cards.append(
            f'<g transform="translate({x} {y})">'
            f'<rect width="190" height="56" rx="14" fill="{PANEL}" stroke="#263952"/>'
            f'<circle cx="25" cy="28" r="12" fill="{BLUE}" fill-opacity=".16"/>'
            f'<text x="25" y="32" text-anchor="middle" fill="{CYAN}" font-family="Segoe UI, Arial, sans-serif" font-size="9" font-weight="700">{number}</text>'
            f'<text x="45" y="33" fill="{IVORY}" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="600">{escape(label)}</text>'
            "</g>"
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="420" height="320" viewBox="0 0 420 320" role="img" aria-labelledby="title description">
  <title id="title">Skills and analytics toolkit</title>
  <desc id="description">Eight skill cards on a dark navy background with a gently animated blue accent.</desc>
  <defs>
    <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0"/>
      <stop offset=".5" stop-color="{CYAN}"/>
      <stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="420" height="320" rx="22" fill="{NAVY}"/>
  {''.join(cards)}
  <rect x="20" y="302" width="380" height="2" rx="1" fill="url(#line)">
    <animate attributeName="opacity" values=".25;1;.25" dur="4s" repeatCount="indefinite"/>
  </rect>
</svg>"""


def svg_text_lines(lines: list[str], x: int, y: int, line_height: int) -> str:
    tspans = "".join(
        f'<tspan x="{x}" dy="{0 if index == 0 else line_height}">{escape(line)}</tspan>'
        for index, line in enumerate(lines)
    )
    return f"<text x=\"{x}\" y=\"{y}\">{tspans}</text>"


def project_card(
    title: list[str],
    description: list[str],
    tools: list[str],
    highlights: list[str],
    index: str,
) -> str:
    title_text = svg_text_lines(title, 20, 62, 20)
    title_label = " ".join(title)
    description_text = svg_text_lines(description, 20, 112, 19)
    tools_text = svg_text_lines(tools, 20, 198, 17)
    highlights_text = svg_text_lines(highlights, 34, 260, 20)
    description_label = " ".join(description)
    tools_label = " · ".join(tools)
    highlights_label = " ".join(highlights)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="360" height="320" viewBox="0 0 360 320" role="img" aria-labelledby="title description">
  <title id="title">{escape(title_label)}</title>
  <desc id="description">{escape(description_label)} Technologies: {escape(tools_label)}. {escape(highlights_label)}</desc>
  <defs>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{BLUE}" stop-opacity=".15"/>
      <stop offset=".5" stop-color="{CYAN}" stop-opacity=".9"/>
      <stop offset="1" stop-color="{BLUE}" stop-opacity=".15"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="358" height="318" rx="18" fill="{NAVY}" stroke="#263952" stroke-width="2"/>
  <rect x="1" y="1" width="358" height="5" rx="2" fill="{BLUE}"/>
  <text x="20" y="31" fill="{BLUE}" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="700" letter-spacing="1.5">FEATURED PROJECT  {index}</text>
  <g fill="{IVORY}" font-family="Segoe UI, Arial, sans-serif" font-size="17" font-weight="700">{title_text}</g>
  <g fill="{MUTED}" font-family="Segoe UI, Arial, sans-serif" font-size="12">{description_text}</g>
  <path d="M20 157 H340" stroke="#263952"/>
  <text x="20" y="178" fill="{BLUE}" font-family="Segoe UI, Arial, sans-serif" font-size="10" font-weight="700" letter-spacing="1">TECHNOLOGIES</text>
  <g fill="{CYAN}" font-family="Segoe UI, Arial, sans-serif" font-size="11">{tools_text}</g>
  <text x="20" y="238" fill="{BLUE}" font-family="Segoe UI, Arial, sans-serif" font-size="10" font-weight="700" letter-spacing="1">ANALYTICS / FEATURES</text>
  <circle cx="23" cy="256" r="3" fill="{BLUE}"/>
  <circle cx="23" cy="276" r="3" fill="{BLUE}"/>
  <g fill="{IVORY}" font-family="Segoe UI, Arial, sans-serif" font-size="11">{highlights_text}</g>
  <path d="M20 313 H340" stroke="url(#accent)" stroke-width="2">
    <animate attributeName="opacity" values=".3;1;.3" dur="5s" repeatCount="indefinite"/>
  </path>
  <path d="M312 27 l7 7 12-15" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" opacity=".8">
    <animate attributeName="opacity" values=".35;1;.35" dur="3.5s" repeatCount="indefinite"/>
  </path>
</svg>"""


def main() -> None:
    write_svg(ASSETS / "profile-header.svg", header_svg())
    write_svg(ASSETS / "skills.svg", skills_svg())
    projects = [
        {
            "filename": "insightq.svg",
            "title": ["InsightQ — Automated Analytics", "Platform"],
            "description": [
                "Browser-based CSV and Excel analysis",
                "from dashboards to executive reports.",
            ],
            "tools": ["React · TypeScript · Pyodide", "Python · AlaSQL"],
            "highlights": [
                "RFM cohorts, SQL/Python lab, forecasts",
                "Results checked against Python references",
            ],
            "index": "01",
        },
        {
            "filename": "saas-growth.svg",
            "title": ["Product Analytics & SaaS Growth"],
            "description": [
                "End-to-end acquisition, product funnel,",
                "retention and revenue analysis on synthetic data.",
            ],
            "tools": ["Python · DuckDB · PostgreSQL", "SQL · Power BI"],
            "highlights": [
                "24 SQL queries; 3-page Power BI report",
                "Associations, not causal findings",
            ],
            "index": "02",
        },
        {
            "filename": "ecommerce-profitability.svg",
            "title": ["E-Commerce Revenue Decline", "& Profitability Analysis"],
            "description": [
                "Explores customer activity, discount-margin",
                "patterns and cart-to-checkout drop-off.",
            ],
            "tools": ["Python · MySQL · Power BI", "Power Query"],
            "highlights": [
                "2025 active customers: -14.14%",
                "Margin 19.43% at 20% vs 35.53% at 0%",
            ],
            "index": "03",
        },
        {
            "filename": "bank-conversion.svg",
            "title": ["Bank Campaign Conversion", "Analysis"],
            "description": [
                "41,188 contacts; customer segments",
                "and term-deposit campaign response.",
            ],
            "tools": ["Python · Pandas · scikit-learn", "Jupyter · Excel"],
            "highlights": [
                "11.27% overall; 65.1% prior-success",
                "Recall 0.52; duration leakage caveat",
            ],
            "index": "04",
        },
        {
            "filename": "twitter-sentiment.svg",
            "title": ["Brand Sentiment Analysis", "Across 32 Entities"],
            "description": [
                "Explores 74,682 pre-labeled tweets",
                "and sentiment patterns by entity.",
            ],
            "tools": ["Python · Pandas · NLTK", "Seaborn · WordCloud"],
            "highlights": [
                "MaddenNFL: 71.2% negative labels",
                "Balanced sample; not live market share",
            ],
            "index": "05",
        },
        {
            "filename": "urban-traffic.svg",
            "title": ["Urban Traffic Analytics", "& Congestion Patterns"],
            "description": [
                "2,976 observations across 31 days",
                "of interval traffic and vehicle mix.",
            ],
            "tools": ["Python · Pandas · scikit-learn", "Jupyter · Excel"],
            "highlights": [
                "16:00 intervals: 76.6% labeled heavy",
                "Descriptive only; label is count-derived",
            ],
            "index": "06",
        },
    ]
    for project in projects:
        filename = project.pop("filename")
        write_svg(PROJECTS / filename, project_card(**project))


if __name__ == "__main__":
    main()
