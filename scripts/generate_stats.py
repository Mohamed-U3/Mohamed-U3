#!/usr/bin/env python3
"""Generate a cohesive PCB-styled GitHub stats & top languages SVG card."""

import json
import os
import subprocess
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "Mohamed-U3")
OUTPUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "stats.svg"

# Filter out KiCad interactive BOM exports / project files misclassified by Linguist
IGNORED_LANGUAGES = {
    "HTML",
    "Prolog",
    "Batchfile",
    "Inno Setup",
    "AGS Script",
    "Gherkin",
    "Procfile",
    "PowerShell",
    "Makefile",
    "CMake",
    "CSS",
}

LANGUAGE_COLORS = {
    "C": "#38bdf8",
    "C++": "#f472b6",
    "Rust": "#fb923c",
    "Python": "#facc15",
    "JavaScript": "#34d399",
    "Java": "#a78bfa",
    "Assembly": "#94a3b8",
    "Shell": "#4ade80",
}

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        forkCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
    }
  }
}
"""


def fetch_github_data() -> dict:
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        payload = json.dumps(
            {"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}
        ).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "Mohamed-U3-Profile-Stats",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))

    # Local fallback using authenticated gh CLI
    result = subprocess.run(
        [
            "gh",
            "api",
            "graphql",
            "-F",
            f"login={USERNAME}",
            "-f",
            f"query={GRAPHQL_QUERY}",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def build_svg(data: dict) -> str:
    user = data["data"]["user"]
    repos = user["repositories"]["nodes"]
    total_repos = user["repositories"]["totalCount"]
    total_stars = sum(r["stargazerCount"] for r in repos)
    total_forks = sum(r["forkCount"] for r in repos)
    followers = user["followers"]["totalCount"]

    contrib = user["contributionsCollection"]
    yearly_contribs = (
        contrib["totalCommitContributions"]
        + contrib["totalPullRequestContributions"]
        + contrib["totalIssueContributions"]
        + contrib["restrictedContributionsCount"]
    )

    lang_bytes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in IGNORED_LANGUAGES:
                continue
            lang_bytes[name] = lang_bytes.get(name, 0) + edge["size"]
            if name not in lang_colors:
                lang_colors[name] = LANGUAGE_COLORS.get(
                    name, edge["node"].get("color") or "#38bdf8"
                )

    top_langs = sorted(lang_bytes.items(), key=lambda item: item[1], reverse=True)[:6]
    total_bytes = sum(size for _, size in top_langs) or 1

    # Build stacked progress bar segments
    bar_x = 482.0
    bar_width = 382.0
    bar_segments = []
    cursor_x = bar_x
    for idx, (lang, size) in enumerate(top_langs):
        seg_w = (size / total_bytes) * bar_width
        if idx == len(top_langs) - 1:
            seg_w = max(0.0, (bar_x + bar_width) - cursor_x)
        color = lang_colors[lang]
        bar_segments.append(
            f'    <rect x="{cursor_x:.2f}" y="62" width="{seg_w:.2f}" height="10" fill="{color}" />'
        )
        cursor_x += seg_w

    # Build 2-column language legend
    legend_items = []
    for idx, (lang, size) in enumerate(top_langs):
        pct = (size / total_bytes) * 100.0
        col = idx % 2
        row = idx // 2
        lx = 482 + col * 196
        ly = 104 + row * 28
        color = lang_colors[lang]
        safe_lang = lang.replace("&", "&amp;")
        legend_items.append(
            f'    <circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}" />\n'
            f'    <text x="{lx + 18}" y="{ly}" fill="#e2e8f0" font-family="\'Segoe UI\', Ubuntu, Arial, sans-serif" font-size="13" font-weight="600">{safe_lang}</text>\n'
            f'    <text x="{lx + 172}" y="{ly}" text-anchor="end" fill="#94a3b8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12">{pct:.1f}%</text>'
        )

    stats_rows = [
        ("Public Repositories", str(total_repos), "#38bdf8"),
        ("Total Stars Earned", str(total_stars), "#facc15"),
        ("Contributions (Past Year)", str(yearly_contribs), "#34d399"),
        ("Total Forks", str(total_forks), "#a78bfa"),
        ("GitHub Followers", str(followers), "#f472b6"),
    ]

    stats_svg_rows = []
    for idx, (label, value, dot_color) in enumerate(stats_rows):
        y = 66 + idx * 26
        stats_svg_rows.append(
            f'    <circle cx="42" cy="{y - 4}" r="3.5" fill="{dot_color}" />\n'
            f'    <text x="56" y="{y}" fill="#cbd5e1" font-family="\'Segoe UI\', Ubuntu, Arial, sans-serif" font-size="13" font-weight="500">{label}</text>\n'
            f'    <text x="412" y="{y}" text-anchor="end" fill="#f8fafc" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13.5" font-weight="700">{value}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 198" width="900" height="198" role="img" aria-label="{USERNAME} GitHub Stats and Top Languages">
  <defs>
    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1120" />
      <stop offset="100%" stop-color="#0f172a" />
    </linearGradient>
    <linearGradient id="topAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" />
      <stop offset="100%" stop-color="#34d399" />
    </linearGradient>
    <clipPath id="barClip">
      <rect x="482" y="62" width="382" height="10" rx="5" />
    </clipPath>
  </defs>

  <!-- Left Card: GitHub Stats -->
  <rect x="1" y="1" width="438" height="196" rx="14" fill="url(#cardBg)" stroke="#1e293b" stroke-width="1.5" />
  <rect x="28" y="1" width="120" height="2.5" rx="1.25" fill="url(#topAccent)" />
  <text x="36" y="36" fill="#38bdf8" font-family="'Segoe UI', Ubuntu, Arial, sans-serif" font-size="15.5" font-weight="700">GitHub Overview</text>
  <line x1="36" y1="46" x2="412" y2="46" stroke="#1e293b" stroke-width="1" />
  <g>
{chr(10).join(stats_svg_rows)}
  </g>

  <!-- Right Card: Top Languages -->
  <rect x="455" y="1" width="444" height="196" rx="14" fill="url(#cardBg)" stroke="#1e293b" stroke-width="1.5" />
  <rect x="482" y="1" width="120" height="2.5" rx="1.25" fill="url(#topAccent)" />
  <text x="482" y="36" fill="#38bdf8" font-family="'Segoe UI', Ubuntu, Arial, sans-serif" font-size="15.5" font-weight="700">Most Used Languages</text>
  <line x1="482" y1="46" x2="864" y2="46" stroke="#1e293b" stroke-width="1" />

  <!-- Stacked Language Bar -->
  <rect x="482" y="62" width="382" height="10" rx="5" fill="#1e293b" />
  <g clip-path="url(#barClip)">
{chr(10).join(bar_segments)}
  </g>

  <!-- Language Legend -->
  <g>
{chr(10).join(legend_items)}
  </g>
</svg>
"""


def main() -> None:
    data = fetch_github_data()
    svg = build_svg(data)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(svg, encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
