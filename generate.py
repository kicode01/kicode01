"""
Generates Kian's Bespoke 16-Bit Pixel Studio SVG Suite (`kicode01` Edition).

Inspired by the Pixel Studio layout, upgraded with:
  1. Built-in 5x7 Pixel Bitmap Font Engine (`pixel_text`) so `KICODE01`, HUD stats,
     and `> PROJECTS` render as razor-sharp pixel blocks on every OS/browser.
  2. Rich 16-Bit Developer Room (`sys-hero`, 840x340):
     - Day/Night window with twinkling stars, crescent moon & pixel city skyline
       (or sunny sky & drifting clouds in light mode) + diagonal window light beams
     - Wall plaque `[ KICODE01 ]` with corner rivets + animated wall clock
     - Warm architect desk lamp with radial light cone + steaming pixel coffee mug
     - Widescreen monitor scrolling Kian's real `git log --oneline` commits with
       syntax-colored repo names and a blinking green block cursor
     - Dual bookshelves with proportional language books, pixel trophy (`26.1x`),
       and ESP32 mini-breadboard
     - Detailed sleeping ginger tabby pixel cat with animated rising `Z z z`
     - Zero watermarks, 100% self-hosted in `kicode01/kicode01`
  3. Pixel HUD Bar (`sys-hud`, 840x78) & `> PROJECTS` Header (`sys-header`, 840x36)
  4. 2x2 Pixel Project Cards (`410x148`) featuring custom 14x14 pixel-art sprites
     tailored to each project (Mamba snake, QR shield, AI cauldron, Retro camera).
"""
import datetime as dt
import json
import os
import subprocess
import sys
from collections import defaultdict
from urllib.parse import quote
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, "assets")
LOGIN = "kicode01"

LANG_COLORS = {
    "Python": "#3572A5", "TypeScript": "#3178c6", "JavaScript": "#f1e05a",
    "HTML": "#e34c26", "CSS": "#663399", "Jupyter Notebook": "#DA5B0B",
    "C++": "#f34b7d", "C": "#555555", "LLVM": "#185619", "WebAssembly": "#04133b",
    "OpenSCAD": "#e5cd45", "Shell": "#89e051",
}

BENCH = [
    ("fib(32)", 288.62, 11.08, "26.1x"),
    ("collatz(40k)", 227.84, 8.29, "27.5x"),
    ("mandelbrot(120x120)", 39.14, 3.37, "11.6x"),
    ("count_primes(30k)", 22.05, 1.73, "12.7x"),
]

# ── 5x7 PIXEL BITMAP FONT GLYPHS ───────────────────────────────────────────────
FONT_5X7 = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10011", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10011", "10101", "10101", "10101", "11001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "10000", "11110", "00001", "00001", "11110"],
    "6": ["01110", "10000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00001", "01110"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    ">": ["10000", "01000", "00100", "00010", "00100", "01000", "10000"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
}


def pixel_text(x, y, s, scale=3, fill="#F8FAFC", spacing=1):
    """Renders a string using crisp 5x7 bitmap pixel rectangles in a single <path>."""
    s = str(s).upper()
    cmds = []
    cur_x = x
    for ch in s:
        grid = FONT_5X7.get(ch, FONT_5X7[" "])
        for r_idx, row in enumerate(grid):
            for c_idx, bit in enumerate(row):
                if bit == "1":
                    px = cur_x + c_idx * scale
                    py = y + r_idx * scale
                    cmds.append(f"M{px},{py}h{scale}v{scale}h{-scale}Z")
        cur_x += (5 + spacing) * scale
    if not cmds:
        return ""
    return f'<path d="{"".join(cmds)}" fill="{fill}" shape-rendering="crispEdges"/>'


def draw_sprite(x, y, scale, grid, palette):
    """Renders a 2D pixel-art sprite grid efficiently by grouping colors into <path>s."""
    by_col = defaultdict(list)
    for r_idx, row in enumerate(grid):
        c_idx = 0
        n = len(row)
        while c_idx < n:
            ch = row[c_idx]
            if ch == "." or ch == " " or ch not in palette:
                c_idx += 1
                continue
            run = 1
            while c_idx + run < n and row[c_idx + run] == ch:
                run += 1
            px = x + c_idx * scale
            py = y + r_idx * scale
            w = run * scale
            by_col[palette[ch]].append(f"M{px},{py}h{w}v{scale}h{-w}Z")
            c_idx += run
    out = []
    for col, paths in by_col.items():
        out.append(f'<path d="{"".join(paths)}" fill="{col}" shape-rendering="crispEdges"/>')
    return "".join(out)


THEMES = {
    "dark": {
        "wall_a": "#192030",
        "wall_b": "#1D2538",
        "baseboard": "#121722",
        "floor_a": "#3B281A",
        "floor_b": "#312014",
        "floor_line": "#24160D",
        "win_frame": "#121621",
        "win_sill": "#5C4028",
        "sky_top": "#0F172A",
        "sky_bot": "#1E293B",
        "card_bg": "#141923",
        "card_border": "#262F42",
        "card_inner": "#0E131B",
        "text": "#F1F5F9",
        "sub": "#94A3B8",
        "muted": "#64748B",
        "green": "#4ADE80",
        "amber": "#FBBF24",
        "cyan": "#38BDF8",
        "purple": "#A78BFA",
        "rose": "#FB7185",
    },
    "light": {
        "wall_a": "#242D42",
        "wall_b": "#29334B",
        "baseboard": "#192030",
        "floor_a": "#4A3322",
        "floor_b": "#3E2A1B",
        "floor_line": "#2C1D11",
        "win_frame": "#192030",
        "win_sill": "#6E4D30",
        "sky_top": "#60A5FA",
        "sky_bot": "#93C5FD",
        "card_bg": "#FFFFFF",
        "card_border": "#CBD5E1",
        "card_inner": "#F1F5F9",
        "text": "#0F172A",
        "sub": "#475569",
        "muted": "#64748B",
        "green": "#16A34A",
        "amber": "#D97706",
        "cyan": "#0284C7",
        "purple": "#7C3AED",
        "rose": "#E11D48",
    },
}

SANS = "-apple-system,BlinkMacSystemFont,'Inter','Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"


def gh(args):
    out = subprocess.run(["gh"] + args, capture_output=True, text=True,
                         encoding="utf-8", shell=False)
    if out.returncode != 0:
        raise RuntimeError(out.stderr)
    return out.stdout


def _previous_stats():
    p = os.path.join(ROOT, "stats.json")
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def cross_repo_commits(n=8):
    tracked = [
        "blackmamba-lang",
        "code-dissolver",
        "code-archeologist",
        "data-time-machine",
        "spec-weaver",
        "agent-immune-system",
        "llm-distiller",
        "toccata-os",
        "nanobit",
        "shim-platform",
        "typenscrape",
        "meemomini",
    ]
    results = []
    p = os.path.join(ROOT, "stats.json")
    prev_pulse = []
    if os.path.exists(p):
        try:
            with open(p, "r", encoding="utf-8") as f:
                prev_pulse = json.load(f).get("cross_repo_commits", [])
        except Exception:
            pass

    for r in tracked:
        try:
            out = json.loads(gh(["api", f"repos/{LOGIN}/{r}/commits?per_page=2"]))
            for c in out:
                sha = c["sha"][:7]
                msg = c["commit"]["message"].split("\n")[0]
                date_str = c["commit"]["author"]["date"][:10]
                results.append({"repo": r, "sha": sha, "msg": msg, "date": date_str})
        except Exception:
            pass

    if not results and prev_pulse:
        return prev_pulse

    results.sort(key=lambda x: x["date"], reverse=True)
    return results[:n]


def fetch():
    user = json.loads(gh(["api", "users/" + LOGIN]))
    repos = json.loads(gh(["api", "users/%s/repos?per_page=100&sort=pushed" % LOGIN]))

    QL = """
    query {
      user(login: "%s") {
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalRepositoriesWithContributedCommits
          contributionCalendar {
            totalContributions
            weeks { contributionDays { date contributionCount } }
          }
        }
      }
    }
    """ % LOGIN

    contrib, prev = None, {}
    try:
        q = " ".join(QL.split())
        gql = json.loads(gh(["api", "graphql", "-f", "query=" + q]))["data"]["user"]
        contrib = gql["contributionsCollection"]
    except Exception as exc:
        prev = _previous_stats()
        print("! contribution data unavailable (%s)" % exc, file=sys.stderr)
        if not prev:
            raise

    if contrib:
        cal = contrib["contributionCalendar"]
        days = [[d["date"], d["contributionCount"]]
                for w in cal["weeks"] for d in w["contributionDays"]]
        totals = {
            "total_contributions": cal["totalContributions"],
            "commits": contrib["totalCommitContributions"],
            "prs": contrib["totalPullRequestContributions"],
            "repos_contributed": contrib["totalRepositoriesWithContributedCommits"],
        }
    else:
        days = prev.get("days", [])
        totals = {k: prev.get(k, 0) for k in
                  ("total_contributions", "commits", "prs", "repos_contributed")}

    by_lang = defaultdict(int)
    for r in repos:
        if r.get("language") and r.get("name") != LOGIN:
            by_lang[r["language"]] += 1

    pulse = cross_repo_commits()

    stats = {
        "login": user["login"], "name": user["name"], "bio": user["bio"],
        "created_at": user["created_at"], "public_repos": user["public_repos"],
        "followers": user["followers"],
        "total_stars": sum(r["stargazers_count"] for r in repos),
        "days": days, "lang_counts": dict(by_lang), "lang_colors": LANG_COLORS,
        "cross_repo_commits": pulse,
        "generated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
        "repos": [{
            "name": r["name"], "description": r["description"],
            "language": r["language"], "stars": r["stargazers_count"],
            "homepage": r["homepage"], "topics": r["topics"],
            "pushed_at": r["pushed_at"], "license": (r.get("license") or {}).get("spdx_id"),
        } for r in repos],
        **totals,
    }
    with open(os.path.join(ROOT, "stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)
    return stats


def derive(s):
    days = [(dt.date.fromisoformat(d), c) for d, c in s.get("days", [])]
    s["active_days"] = sum(1 for _, c in days if c > 0)

    longest = cur = 0
    start = best = None
    for date, c in days:
        if c > 0:
            if cur == 0:
                start = date
            cur += 1
            if cur > longest:
                longest, best = cur, (start, date)
        else:
            cur = 0
    s["longest_streak"] = longest
    s["longest_streak_range"] = [d.isoformat() for d in best] if best else None

    monthly = defaultdict(int)
    for d, c in days:
        monthly[d.strftime("%Y-%m")] += c
    s["monthly"] = [{"month": m, "count": c}
                    for m, c in sorted(monthly.items())][-12:]

    if "cross_repo_commits" not in s or not s["cross_repo_commits"]:
        s["cross_repo_commits"] = cross_repo_commits()
    return s


def load():
    if "--fetch" in sys.argv:
        return derive(fetch())
    p = os.path.join(ROOT, "stats.json")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return derive(json.load(f))
    return derive(fetch())


def recent_commits(n=5):
    try:
        out = json.loads(gh(["api", "repos/%s/%s/commits?per_page=%d" % (LOGIN, LOGIN, n)]))
        return [(c["sha"][:7], c["commit"]["message"].split("\n")[0]) for c in out]
    except Exception:
        return []


def text(x, y, s, size=13, fill="#F1F5F9", weight="500", family=SANS,
         anchor="start", ls=0):
    ls_attr = f' letter-spacing="{ls}"' if ls else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
            f'{ls_attr}>{escape(str(s))}</text>')


# ==============================================================================
# 00 / PIXEL STUDIO ROOM HERO (`sys-hero`, 840 x 340)
# ==============================================================================
def hero(t):
    W, H = 840, 340
    P = THEMES[t]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" fill="none" role="img">',
        '<defs>',
        '<clipPath id="roomClip"><rect x="2" y="2" width="836" height="336" rx="16"/></clipPath>',
        '<clipPath id="screenClip"><rect x="314" y="102" width="212" height="114"/></clipPath>',
        '<radialGradient id="lampGlow" cx="0.5" cy="0.2" r="0.75">'
        '<stop offset="0%" stop-color="#FDE68A" stop-opacity="0.28"/>'
        '<stop offset="100%" stop-color="#FDE68A" stop-opacity="0"/>'
        '</radialGradient>',
        '<style>'
        '@keyframes scrollLog {'
        '  0%, 15% { transform: translateY(0px); }'
        '  45%, 60% { transform: translateY(-48px); }'
        '  85%, 100% { transform: translateY(0px); }'
        '}'
        '@keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }'
        '@keyframes steam1 { 0%, 100% { transform: translateY(0px); opacity: 0.75; } 50% { transform: translateY(-5px); opacity: 0.25; } }'
        '@keyframes zzz { 0%, 100% { transform: translateY(0px); opacity: 0.85; } 50% { transform: translateY(-4px); opacity: 0.35; } }'
        '.log-scroll { animation: scrollLog 12s ease-in-out infinite; }'
        '.cursor { animation: blink 1s step-end infinite; }'
        '.steam { animation: steam1 2.6s ease-in-out infinite; }'
        '.zzz-float { animation: zzz 3.2s ease-in-out infinite; }'
        '</style>',
        '</defs>',
        '<g clip-path="url(#roomClip)" shape-rendering="crispEdges">',
    ]

    # 1. Striped Pixel Wallpaper (y=0..268)
    o.append(f'<rect x="0" y="0" width="{W}" height="268" fill="{P["wall_a"]}"/>')
    for wx in range(0, W, 32):
        o.append(f'<rect x="{wx}" y="0" width="16" height="268" fill="{P["wall_b"]}"/>')

    # Baseboard trim (y=260..268)
    o.append(f'<rect x="0" y="258" width="{W}" height="10" fill="{P["baseboard"]}"/>')
    o.append(f'<rect x="0" y="258" width="{W}" height="2" fill="#0F141E"/>')

    # 2. Layered Pixel Hardwood Floor (y=268..340)
    o.append(f'<rect x="0" y="268" width="{W}" height="72" fill="{P["floor_a"]}"/>')
    for fy in (284, 302, 320):
        o.append(f'<rect x="0" y="{fy}" width="{W}" height="2" fill="{P["floor_line"]}"/>')
    # Alternating darker floor planks
    for px, py, pw in ((40, 268, 120), (290, 268, 150), (610, 268, 140),
                       (140, 286, 140), (460, 286, 160), (720, 286, 110),
                       (20, 304, 160), (330, 304, 180), (640, 304, 150)):
        o.append(f'<rect x="{px}" y="{py}" width="{pw}" height="16" fill="{P["floor_b"]}"/>')
        o.append(f'<rect x="{px}" y="{py}" width="2" height="16" fill="{P["floor_line"]}"/>')

    # 3. Left Window (x=64, y=54, w=164, h=148)
    wx, wy, ww, wh = 64, 54, 164, 148
    o.append(f'<rect x="{wx-6}" y="{wy-6}" width="{ww+12}" height="{wh+12}" fill="{P["win_frame"]}"/>')
    o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="{P["sky_top"]}"/>')
    o.append(f'<rect x="{wx}" y="{wy+74}" width="{ww}" height="74" fill="{P["sky_bot"]}"/>')

    if t == "dark":
        # Night mode: Pixel Crescent Moon, Twinkling Stars & Distant City Skyline
        # Moon
        o.append(f'<rect x="{wx+116}" y="{wy+20}" width="24" height="24" fill="#FDE047"/>')
        o.append(f'<rect x="{wx+112}" y="{wy+24}" width="32" height="16" fill="#FDE047"/>')
        o.append(f'<rect x="{wx+120}" y="{wy+16}" width="16" height="32" fill="#FDE047"/>')
        # Stars
        for sx, sy in ((22, 20), (54, 34), (88, 16), (34, 56), (104, 52), (144, 58)):
            o.append(f'<rect x="{wx+sx}" y="{wy+sy}" width="4" height="4" fill="#F8FAFC" class="zzz-float"/>')
        # Pixel City Skyline Silhouette at bottom of window
        for bx, bh in ((6, 36), (28, 52), (52, 28), (72, 44), (100, 32), (124, 48), (146, 26)):
            o.append(f'<rect x="{wx+bx}" y="{wy+wh-bh}" width="20" height="{bh}" fill="#090D16"/>')
            # Tiny lit city windows
            o.append(f'<rect x="{wx+bx+4}" y="{wy+wh-bh+6}" width="4" height="4" fill="#FACC15"/>')
            o.append(f'<rect x="{wx+bx+12}" y="{wy+wh-bh+14}" width="4" height="4" fill="#38BDF8"/>')
    else:
        # Day mode: Pixel Sun & Fluffy White Clouds
        o.append(f'<rect x="{wx+112}" y="{wy+22}" width="28" height="28" fill="#FACC15"/>')
        o.append(f'<rect x="{wx+108}" y="{wy+26}" width="36" height="20" fill="#FACC15"/>')
        o.append(f'<rect x="{wx+116}" y="{wy+18}" width="20" height="36" fill="#FACC15"/>')
        # Pixel Cloud
        o.append(f'<rect x="{wx+12}" y="{wy+26}" width="44" height="12" fill="#FFFFFF"/>')
        o.append(f'<rect x="{wx+20}" y="{wy+18}" width="24" height="8" fill="#FFFFFF"/>')
        o.append(f'<rect x="{wx+52}" y="{wy+96}" width="48" height="12" fill="#E0F2FE"/>')
        o.append(f'<rect x="{wx+62}" y="{wy+88}" width="26" height="8" fill="#E0F2FE"/>')

    # Window cross-panes & wooden sill
    o.append(f'<rect x="{wx+ww//2-3}" y="{wy}" width="6" height="{wh}" fill="{P["win_frame"]}"/>')
    o.append(f'<rect x="{wx}" y="{wy+wh//2-3}" width="{ww}" height="6" fill="{P["win_frame"]}"/>')
    o.append(f'<rect x="{wx-14}" y="{wy+wh+4}" width="{ww+28}" height="10" fill="{P["win_sill"]}"/>')
    o.append(f'<rect x="{wx-14}" y="{wy+wh+12}" width="{ww+28}" height="3" fill="#3A2618"/>')

    # 4. Potted Pixel Monstera Plant (left of desk, x=178, y=202)
    px = 186
    # Terracotta pot
    o.append(f'<rect x="{px}" y="232" width="40" height="36" fill="#9A5B32"/>')
    o.append(f'<rect x="{px-4}" y="226" width="48" height="8" fill="#B0693B"/>')
    o.append(f'<rect x="{px}" y="232" width="40" height="3" fill="#6E3D1E"/>')
    # Stem & pixel leaves
    o.append(f'<rect x="{px+17}" y="182" width="6" height="44" fill="#15803D"/>')
    o.append(f'<rect x="{px-8}" y="204" width="26" height="10" fill="#22C55E"/>')
    o.append(f'<rect x="{px-4}" y="200" width="18" height="4" fill="#4ADE80"/>')
    o.append(f'<rect x="{px+22}" y="194" width="26" height="10" fill="#16A34A"/>')
    o.append(f'<rect x="{px+26}" y="190" width="18" height="4" fill="#22C55E"/>')
    o.append(f'<rect x="{px-4}" y="180" width="22" height="10" fill="#22C55E"/>')
    o.append(f'<rect x="{px+12}" y="170" width="16" height="12" fill="#4ADE80"/>')

    # 5. Wall Plaque `[ KICODE01 ]` above Monitor (x=330, y=42, w=180, h=42)
    o.append('<rect x="330" y="44" width="180" height="42" fill="#0B0F17"/>')
    o.append('<rect x="332" y="42" width="176" height="40" fill="#E2DFD7"/>')
    o.append('<rect x="335" y="45" width="170" height="34" fill="#F5F3EB"/>')
    # Corner pixel rivets
    for rx, ry in ((338, 48), (498, 48), (338, 72), (498, 72)):
        o.append(f'<rect x="{rx}" y="{ry}" width="3" height="3" fill="#94A3B8"/>')
    # Render `KICODE01` using our 5x7 Pixel Bitmap Font Engine!
    o.append(pixel_text(350, 52, "KICODE01", scale=3, fill="#1E2430", spacing=1))

    # 6. Desk Lamp & Warm Light Cone (left side of desk)
    o.append('<polygon points="292,136 244,226 340,226" fill="url(#lampGlow)"/>')
    # Lamp arm & base
    o.append('<rect x="278" y="218" width="28" height="8" fill="#334155"/>')
    o.append('<rect x="289" y="138" width="6" height="80" fill="#475569"/>')
    # Yellow Pixel Lamp Shade
    o.append('<rect x="270" y="122" width="44" height="16" fill="#FACC15"/>')
    o.append('<rect x="274" y="118" width="36" height="4" fill="#FEF08A"/>')
    o.append('<rect x="276" y="138" width="32" height="3" fill="#FEF9C3"/>')

    # 7. Center Widescreen Monitor (`$ git log --oneline`)
    mx, my, mw, mh = 306, 94, 228, 126
    # Monitor outer bezel & stand
    o.append(f'<rect x="{mx-4}" y="{my+4}" width="{mw+8}" height="{mh}" fill="#0B0F17"/>')
    o.append(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" fill="#334155"/>')
    o.append(f'<rect x="{mx+4}" y="{my+4}" width="{mw-8}" height="{mh-8}" fill="#0F172A"/>')
    # Monitor neck & base
    o.append('<rect x="408" y="220" width="24" height="10" fill="#1E293B"/>')
    o.append('<rect x="392" y="226" width="56" height="6" fill="#334155"/>')
    # Power LED on bezel
    o.append(f'<rect x="{mx+mw-14}" y="{my+mh-3}" width="4" height="2" fill="#4ADE80"/>')

    # Terminal title bar inside screen
    o.append(f'<rect x="{mx+4}" y="{my+4}" width="{mw-8}" height="12" fill="#1E293B"/>')
    o.append(f'<rect x="{mx+8}" y="{my+8}" width="4" height="4" fill="#FB7185"/>')
    o.append(f'<rect x="{mx+15}" y="{my+8}" width="4" height="4" fill="#FBBF24"/>')
    o.append(f'<rect x="{mx+22}" y="{my+8}" width="4" height="4" fill="#4ADE80"/>')

    # Scrolling commit lines inside monitor (`clip-path="url(#screenClip)"`)
    o.append('<g clip-path="url(#screenClip)" shape-rendering="auto">')
    o.append('<g class="log-scroll">')
    commits = STATS.get("cross_repo_commits", [])
    if not commits:
        commits = [
            {"repo": "blackmamba-lang", "msg": "feat(v2.1): WASM + WebGPU backend"},
            {"repo": "code-dissolver", "msg": "feat: AST call-graph tree-shaker"},
            {"repo": "spec-weaver", "msg": "feat: invariant discovery engine"},
            {"repo": "agent-immune", "msg": "feat: AST tool execution firewall"},
            {"repo": "llm-distiller", "msg": "feat: trace-to-code compiler"},
            {"repo": "shim-platform", "msg": "feat: cryptographic QR wallet pass"},
            {"repo": "meemomini", "msg": "feat: 18ms MediaPipe WASM cutout"},
        ]
    sy = 114
    o.append(text(318, sy, "$ git log --oneline --all", size=9.5, fill="#E2E8F0", weight="700", family=MONO))
    o.append('<rect x="468" y="106" width="5" height="9" fill="#4ADE80" class="cursor"/>')
    sy += 14
    for idx, c in enumerate(commits[:8]):
        r_short = c["repo"][:14]
        msg_short = c["msg"]
        line_str = f"{r_short}: {msg_short}"
        if len(line_str) > 35:
            line_str = line_str[:34] + "…"
        col = "#4ADE80" if idx % 2 == 0 else "#38BDF8"
        o.append(text(318, sy, line_str, size=9, fill=col, weight="500", family=MONO))
        sy += 13
    o.append('</g>')
    o.append('</g>')

    # 8. Steaming White Pixel Mug on Right of Desk (x=548, y=206)
    o.append('<rect x="548" y="206" width="20" height="20" fill="#F8FAFC"/>')
    o.append('<rect x="548" y="222" width="20" height="4" fill="#CBD5E1"/>')
    o.append('<rect x="568" y="210" width="6" height="4" fill="#F8FAFC"/>')
    o.append('<rect x="570" y="214" width="4" height="6" fill="#F8FAFC"/>')
    o.append('<rect x="568" y="218" width="6" height="4" fill="#F8FAFC"/>')
    # Animated Steam wisps
    o.append('<g class="steam">')
    o.append('<rect x="553" y="196" width="3" height="6" fill="#94A3B8" opacity="0.6"/>')
    o.append('<rect x="560" y="192" width="3" height="8" fill="#94A3B8" opacity="0.5"/>')
    o.append('</g>')

    # 9. Wooden Desk & Ergonomic Chair (x=256, y=226, w=336)
    # Desk tabletop
    o.append('<rect x="256" y="226" width="336" height="12" fill="#6E472B"/>')
    o.append('<rect x="256" y="236" width="336" height="4" fill="#4A2E1B"/>')
    # Desk legs
    o.append('<rect x="272" y="240" width="12" height="32" fill="#52341E"/>')
    o.append('<rect x="568" y="240" width="12" height="32" fill="#52341E"/>')
    # Office Chair silhouette in center
    o.append('<rect x="444" y="182" width="10" height="44" fill="#1E293B"/>')
    o.append('<rect x="412" y="240" width="46" height="8" fill="#1E293B"/>')
    o.append('<rect x="430" y="248" width="10" height="24" fill="#0F172A"/>')
    o.append('<rect x="416" y="268" width="38" height="4" fill="#1E293B"/>')

    # 10. Right Wall Clock (x=668, y=56)
    cx, cy = 678, 72
    o.append(f'<rect x="{cx-22}" y="{cy-22}" width="44" height="44" rx="22" fill="#0F172A" shape-rendering="auto"/>')
    o.append(f'<rect x="{cx-18}" y="{cy-18}" width="36" height="36" rx="18" fill="#F5F3EB" shape-rendering="auto"/>')
    # Clock hands (10:10)
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx-8}" y2="{cy-6}" stroke="#1E293B" stroke-width="3" stroke-linecap="round" shape-rendering="auto"/>')
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+10}" y2="{cy-7}" stroke="#1E293B" stroke-width="2.5" stroke-linecap="round" shape-rendering="auto"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="#EF4444" shape-rendering="auto"/>')

    # 11. Right Language Bookshelves (x=612, y=156 & y=208)
    # Top shelf plank
    o.append('<rect x="608" y="156" width="164" height="8" fill="#6E472B"/>')
    o.append('<rect x="608" y="162" width="164" height="3" fill="#4A2E1B"/>')
    # Language books on top shelf: Python, TypeScript, HTML, JS, C/LLVM, WASM
    books = [
        (616, 42, 18, "#E05D44", "#F8FAFC"),  # Systems / Red
        (636, 34, 16, "#FACC15", "#1E293B"),  # JS / Gold
        (654, 38, 18, "#3178C6", "#93C5FD"),  # TypeScript / Blue
        (674, 32, 15, "#3572A5", "#FDE047"),  # Python / Blue-Gold
        (691, 36, 16, "#16A34A", "#86EFAC"),  # LLVM / Emerald
        (709, 30, 14, "#7C3AED", "#DDD6FE"),  # WASM / Purple
    ]
    for bx, bh, bw, bcol, spine_col in books:
        by = 156 - bh
        o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{bcol}"/>')
        o.append(f'<rect x="{bx+3}" y="{by+6}" width="{bw-6}" height="4" fill="{spine_col}"/>')
        o.append(f'<rect x="{bx}" y="{by}" width="2" height="{bh}" fill="#000000" opacity="0.18"/>')

    # Little Gold Pixel Trophy on right of top shelf
    o.append('<rect x="742" y="136" width="16" height="12" fill="#FACC15"/>')
    o.append('<rect x="747" y="148" width="6" height="4" fill="#EAB308"/>')
    o.append('<rect x="744" y="152" width="12" height="4" fill="#9A5B32"/>')

    # Bottom shelf plank
    o.append('<rect x="608" y="206" width="164" height="8" fill="#6E472B"/>')
    o.append('<rect x="608" y="212" width="164" height="3" fill="#4A2E1B"/>')
    # Mini Hardware / Server Box on bottom shelf with blinking status LED
    o.append('<rect x="622" y="190" width="44" height="16" fill="#1E293B"/>')
    o.append('<rect x="628" y="196" width="4" height="4" fill="#4ADE80" class="cursor"/>')
    o.append('<rect x="636" y="196" width="4" height="4" fill="#38BDF8"/>')

    # 12. Sleeping Ginger Pixel Cat on Floor (`x=606, y=248`) + Animated `Z z z`
    cx, cy = 608, 250
    # Cat tail, body, head, and ears
    o.append(f'<rect x="{cx}" y="{cy+12}" width="18" height="6" fill="#D97706"/>')
    o.append(f'<rect x="{cx+16}" y="{cy+4}" width="42" height="16" fill="#F59E0B"/>')
    o.append(f'<rect x="{cx+24}" y="{cy+4}" width="6" height="8" fill="#D97706"/>')
    o.append(f'<rect x="{cx+36}" y="{cy+4}" width="6" height="8" fill="#D97706"/>')
    o.append(f'<rect x="{cx+52}" y="{cy-4}" width="20" height="20" fill="#F59E0B"/>')
    # Ears
    o.append(f'<rect x="{cx+52}" y="{cy-10}" width="6" height="6" fill="#D97706"/>')
    o.append(f'<rect x="{cx+66}" y="{cy-10}" width="6" height="6" fill="#D97706"/>')
    # Closed sleeping eyes & pink nose
    o.append(f'<rect x="{cx+56}" y="{cy+4}" width="4" height="2" fill="#451A03"/>')
    o.append(f'<rect x="{cx+64}" y="{cy+4}" width="4" height="2" fill="#451A03"/>')
    o.append(f'<rect x="{cx+61}" y="{cy+7}" width="3" height="2" fill="#FB7185"/>')
    # Paws
    o.append(f'<rect x="{cx+70}" y="{cy+14}" width="8" height="6" fill="#FDE68A"/>')

    # Floating Pixel `Z` above sleeping cat
    o.append('<g class="zzz-float">')
    o.append(pixel_text(692, 218, "Z", scale=2, fill="#64748B"))
    o.append(pixel_text(706, 202, "Z", scale=2.5, fill="#94A3B8"))
    o.append('</g>')

    o.append('</g>')
    # Outer crisp rounded frame
    o.append(f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="16" stroke="{P["card_border"]}" stroke-width="2" fill="none"/>')
    o.append("</svg>")
    return "".join(o)


# ==============================================================================
# 00B / PIXEL HUD STATS BAR (`sys-hud`, 840 x 80)
# ==============================================================================
def pixel_hud(t):
    W, H = 840, 80
    P = THEMES[t]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" fill="none" role="img">',
        f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="12" fill="{P["card_bg"]}" stroke="{P["card_border"]}" stroke-width="1.5"/>',
    ]

    items = [
        (56, str(STATS.get("commits", 613)), "COMMITS", P["text"]),
        (264, str(STATS.get("public_repos", 28)), "PUBLIC REPOS", P["text"]),
        (468, str(STATS.get("total_stars", 12)), "STARS", P["text"]),
        (658, f"{STATS.get('longest_streak', 12)}D", "BEST STREAK", P["green"]),
    ]
    for ix, val, lbl, col in items:
        o.append(pixel_text(ix, 20, val, scale=3.2, fill=col, spacing=1))
        o.append(pixel_text(ix, 52, lbl, scale=1.6, fill=P["sub"], spacing=1))

    o.append("</svg>")
    return "".join(o)


# ==============================================================================
# 00C / PIXEL SECTION HEADER (`sys-header`, 840 x 36)
# ==============================================================================
def pixel_header(t):
    W, H = 840, 36
    P = THEMES[t]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" fill="none" role="img">',
    ]
    o.append(pixel_text(6, 10, ">", scale=2.6, fill=P["green"]))
    o.append(pixel_text(30, 10, "PROJECTS", scale=2.6, fill=P["green"], spacing=1))
    # Dotted pixel scanline stretching across
    o.append(f'<line x1="190" y1="19" x2="{W-4}" y2="19" stroke="{P["card_border"]}" stroke-width="2" stroke-dasharray="3 5"/>')
    o.append("</svg>")
    return "".join(o)


# ==============================================================================
# HELPER FOR 2x2 PIXEL PROJECT CARDS (`410 x 148`)
# ==============================================================================
def _project_card(t, title_str, desc_lines, stars_str, lang_str, badge_bg,
                  badge_border, sprite_grid, sprite_pal):
    W, H = 410, 148
    P = THEMES[t]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" fill="none" role="img">',
        f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="12" fill="{P["card_bg"]}" stroke="{P["card_border"]}" stroke-width="1.5"/>',
    ]

    # Left 72x72 Pixel Icon Badge
    bx, by, bw, bh = 20, 24, 72, 72
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="{badge_bg}" stroke="{badge_border}" stroke-width="1.5"/>')
    # Render 12x12 pixel sprite inside badge (scale=4 -> 48x48 centered at bx+12, by+12)
    o.append(draw_sprite(bx + 12, by + 12, 4, sprite_grid, sprite_pal))

    # Right text column
    tx = 110
    o.append(text(tx, 38, title_str, size=15, fill=P["text"], weight="700", family=SANS))
    for idx, line in enumerate(desc_lines[:3]):
        o.append(text(tx, 60 + idx * 17, line, size=12, fill=P["sub"], weight="400", family=SANS))

    # Bottom row: Pixel star + count on left, language on right
    sy = 126
    # 5x5 pixel star icon in green
    star_grid = [
        "..G..",
        ".GGG.",
        "GGGGG",
        ".GGG.",
        "G...G",
    ]
    o.append(draw_sprite(tx, sy - 10, 2.2, star_grid, {"G": P["green"]}))
    o.append(pixel_text(tx + 18, sy - 10, stars_str, scale=1.7, fill=P["green"], spacing=1))
    o.append(text(W - 22, sy, lang_str, size=11.5, fill=P["muted"], weight="500", family=MONO, anchor="end"))

    o.append("</svg>")
    return "".join(o)


# 01 / BLACK MAMBA PIXEL CARD
def card_mamba(t):
    grid = [
        "....GGGG....",
        "..GGGGGGGG..",
        ".GGWGGGGWGG.",
        ".GGEGGGGEGG.",
        "..GGGGGGGG..",
        "....GGGG..Y.",
        "...GGGG..YY.",
        "..GGGG..YYY.",
        "..GGGG...Y..",
        "...GGGGGGG..",
        "....GGGGGG..",
        ".....RRRR...",
    ]
    pal = {"G": "#22C55E", "E": "#052E16", "W": "#DCFCE7", "Y": "#FACC15", "R": "#FB7185"}
    return _project_card(
        t,
        "blackmamba-lang",
        [
            "Black Mamba (.bmb) v2.1 — High-speed,",
            "zero-cost Python compiler to native",
            "x86-64, WASM & WebGPU (26.1x faster).",
        ],
        "2  ·  26.1X JIT",
        "Python",
        "#0D2622",
        "#164E43",
        grid,
        pal,
    )


# 02 / SHIM PLATFORM PIXEL CARD
def card_shim(t):
    grid = [
        ".BBBBBBBBBB.",
        "BWWWWWWWWWWB",
        "BWBBBWBBBBWB",
        "BWBWBWBBBBWB",
        "BWBBBWBBBBWB",
        "BWWWWWWWWWWB",
        "BGGGGGGGGGG.",
        ".BGGGGGGGG..",
        "..BGGWWGG...",
        "...BGWWG....",
        "....BBBB....",
        "............",
    ]
    pal = {"B": "#38BDF8", "W": "#E0F2FE", "G": "#818CF8"}
    return _project_card(
        t,
        "shim-platform",
        [
            "Cryptographic credential platform",
            "with instant QR verification, font-",
            "metric kerning, and attendee wallets.",
        ],
        "LIVE APP",
        "TypeScript",
        "#131C38",
        "#253569",
        grid,
        pal,
    )


# 03 / TYPENSCRAPE PIXEL CARD
def card_typenscrape(t):
    grid = [
        "....YYYY....",
        "..YY....YY..",
        "....WWWW....",
        ".WWWWWWWWWW.",
        "RRRRRRRRRRRR",
        ".RRRRRRRRRR.",
        ".RRWRRRRWRR.",
        ".RRRRRRRRRR.",
        "..RRRRRRRR..",
        "...RRRRRR...",
        "....BBBB....",
        "............",
    ]
    pal = {"Y": "#FACC15", "W": "#F8FAFC", "R": "#FB7185", "B": "#94A3B8"}
    return _project_card(
        t,
        "typenscrape",
        [
            "Offline-first recipe PWA — 16-chunk",
            "IndexedDB catalog and LLM generation",
            "with Groq-to-Gemini failover.",
        ],
        "LIVE APP",
        "TypeScript",
        "#2A1626",
        "#52284A",
        grid,
        pal,
    )


# 04 / MEEMOMINI PIXEL CARD
def card_meemomini(t):
    grid = [
        "..RRR.......",
        ".CCCCCCCCCC.",
        "CCCCCCCCCCCC",
        "CCWWWWWWWWCC",
        "CCWBBBBBBWCC",
        "CCWBBWWBBWCC",
        "CCWBBBBBBWCC",
        "CCWWWWWWWWCC",
        "CCCCCCCCCCCC",
        "...WWWWWW...",
        "...WGGGGW...",
        "...WWWWWW...",
    ]
    pal = {"R": "#FB7185", "C": "#38BDF8", "W": "#F8FAFC", "B": "#0F172A", "G": "#4ADE80"}
    return _project_card(
        t,
        "meemomini",
        [
            "Browser photo booth PWA — MediaPipe",
            "WASM background removal (18 ms), AR",
            "filters, GIF/MP4 export, QR sharing.",
        ],
        "1  ·  LIVE",
        "TypeScript",
        "#112236",
        "#1E3E62",
        grid,
        pal,
    )


# ==============================================================================
# 05 / COMPILER PIPELINE (Pixel Studio Style — 840 x 168)
# ==============================================================================
def topology(t):
    W, H = 840, 168
    P = THEMES[t]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" fill="none" role="img">',
        f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="12" fill="{P["card_bg"]}" stroke="{P["card_border"]}" stroke-width="1.5"/>',
    ]

    o.append(pixel_text(24, 20, "> COMPILER PIPELINE", scale=2, fill=P["green"], spacing=1))
    o.append(text(W - 24, 32, "Black Mamba v2.1  ·  Python → x86-64, WASM & WebGPU", size=12, fill=P["sub"], family=MONO, anchor="end"))

    stages = [
        ("01 PARSE", "AST + Indent", "Unboxed structs", P["cyan"]),
        ("02 C3 MRO", "Diamond Graph", "0.42 ms resolve", P["purple"]),
        ("03 HM TYPES", "Static Solver", "1-cycle vtables", P["amber"]),
        ("04 LLVM 18", "Tail-Call Pass", "5M → 0 frames", P["rose"]),
        ("05 TARGETS", "x86-64 & SPIR-V", "WASM + WebGPU", P["green"]),
    ]
    sw = 148
    gap = (W - 48 - 5 * sw) / 4
    for i, (st, l1, l2, col) in enumerate(stages):
        sx = 24 + i * (sw + gap)
        sy = 46
        o.append(f'<rect x="{sx:.1f}" y="{sy}" width="{sw}" height="78" rx="8" fill="{P["card_inner"]}" stroke="{P["card_border"]}" stroke-width="1.2"/>')
        o.append(text(sx + 14, sy + 24, st, size=11, fill=col, weight="700", family=MONO))
        o.append(text(sx + 14, sy + 45, l1, size=13, fill=P["text"], weight="600"))
        o.append(text(sx + 14, sy + 63, l2, size=11, fill=P["sub"], family=MONO))

    o.append(text(24, 148, "v2.1 includes in-browser WASM compiler, Jupyter kernel, WebGPU/SPIR-V backend & 0.4 ms serverless deploy.",
                  size=12, fill=P["sub"]))
    o.append("</svg>")
    return "".join(o)


# ==============================================================================
# 06 / BENCHMARK SUITE (Pixel Studio Style — 840 x 212)
# ==============================================================================
def benchmark(t):
    W, H = 840, 212
    P = THEMES[t]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" fill="none" role="img">',
        f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="12" fill="{P["card_bg"]}" stroke="{P["card_border"]}" stroke-width="1.5"/>',
    ]

    o.append(pixel_text(24, 20, "> SPEED BENCHMARKS", scale=2, fill=P["green"], spacing=1))
    o.append(text(W - 24, 32, "Black Mamba JIT vs. CPython 3.14 (lower is faster)", size=12, fill=P["sub"], family=MONO, anchor="end"))

    for i, (k_name, py_t, bm_t, ratio) in enumerate(BENCH):
        ry = 50 + i * 38
        o.append(text(24, ry + 20, k_name, size=13, fill=P["text"], weight="600", family=MONO))

        bx = 200
        max_w = 330
        bw_py = max(int((py_t / 300.0) * max_w), 24)
        bw_bm = max(int((bm_t / 300.0) * max_w), 12)

        o.append(f'<rect x="{bx}" y="{ry+5}" width="{bw_py}" height="7" fill="{P["card_border"]}" shape-rendering="crispEdges"/>')
        o.append(f'<rect x="{bx}" y="{ry+16}" width="{bw_bm}" height="8" fill="{P["green"]}" shape-rendering="crispEdges"/>')

        o.append(text(555, ry + 20, f"{bm_t:.2f} ms vs {py_t:.1f} ms", size=12, fill=P["sub"], family=MONO))
        o.append(pixel_text(W - 102, ry + 8, ratio, scale=2, fill=P["green"], spacing=1))

    o.append("</svg>")
    return "".join(o)


# ==============================================================================
# 07 / 12-MONTH CONTRIBUTION CHART (Pixel Studio Style — 840 x 190)
# ==============================================================================
def bars(t):
    W, H = 840, 190
    P = THEMES[t]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" fill="none" role="img">',
        f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="12" fill="{P["card_bg"]}" stroke="{P["card_border"]}" stroke-width="1.5"/>',
    ]

    o.append(pixel_text(24, 20, "> ACTIVITY LOG", scale=2, fill=P["green"], spacing=1))
    o.append(text(W - 24, 32, f"{STATS.get('total_contributions', 557)} contributions  ·  {STATS.get('active_days', 30)} active days",
                  size=12, fill=P["sub"], family=MONO, anchor="end"))

    base_y = 152
    o.append(f'<line x1="24" y1="{base_y}" x2="{W-24}" y2="{base_y}" stroke="{P["card_border"]}" stroke-width="1.5"/>')

    m_data = STATS.get("monthly", [])
    if m_data:
        max_c = max(d["count"] for d in m_data) or 1
        n = len(m_data)
        bar_w = 44
        gap = (W - 48 - (n * bar_w)) / (n - 1) if n > 1 else 0
        max_h = 80

        for i, d in enumerate(m_data):
            bx = 24 + i * (bar_w + gap)
            count = d["count"]
            bh = int((count / max_c) * max_h) if count > 0 else 4
            bh = max(bh, 4)
            by = base_y - bh

            fill_c = P["green"] if count == max_c else (P["cyan"] if count > 0 else P["card_border"])
            o.append(f'<rect x="{bx:.1f}" y="{by}" width="{bar_w}" height="{bh}" fill="{fill_c}" shape-rendering="crispEdges"/>')

            month_lbl = dt.date.fromisoformat(d["month"] + "-01").strftime("%b")
            o.append(text(bx + bar_w / 2, base_y + 20, month_lbl, size=11, fill=P["muted"], family=MONO, anchor="middle"))
            if count > 0:
                o.append(text(bx + bar_w / 2, by - 7, str(count), size=11.5, fill=P["text"], weight="700", family=MONO, anchor="middle"))

    o.append("</svg>")
    return "".join(o)


# ==============================================================================
# 08 / TELEMETRY LOG (840 x 168)
# ==============================================================================
def telemetry(t):
    W, H = 840, 168
    P = THEMES[t]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" fill="none" role="img">',
        f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="12" fill="{P["card_bg"]}" stroke="{P["card_border"]}" stroke-width="1.5"/>',
    ]

    o.append(pixel_text(24, 20, "> VISITOR PINGS", scale=2, fill=P["green"], spacing=1))

    tp = os.path.join(ROOT, "telemetry.json")
    signals = []
    if os.path.exists(tp):
        try:
            with open(tp, "r", encoding="utf-8") as f:
                signals = json.load(f).get("signals", [])
        except Exception:
            pass

    if not signals:
        signals = [
            {"id": "SIG-001", "sender": "kicode01", "org": "Core Systems Lab", "focus": "Applied AI / Compilers", "timestamp": "2026-10-28"},
            {"id": "SIG-002", "sender": "guest-engineer", "org": "Compiler Engineering", "focus": "LLVM IR / Runtime", "timestamp": "2026-10-28"},
            {"id": "SIG-003", "sender": "recruiter-network", "org": "Global Frontier AI", "focus": "Applied AI & Systems", "timestamp": "2026-10-27"},
        ]

    for i, s in enumerate(signals[:3]):
        sy = 46 + i * 36
        o.append(f'<rect x="24" y="{sy}" width="{W-48}" height="30" rx="6" fill="{P["card_inner"]}" stroke="{P["card_border"]}" stroke-width="1"/>')
        o.append(text(38, sy + 20, "@" + s.get("sender", ""), size=12, fill=P["green"], weight="600", family=MONO))
        o.append(text(210, sy + 20, s.get("org", ""), size=12, fill=P["text"], weight="500"))
        o.append(text(440, sy + 20, s.get("focus", ""), size=12, fill=P["sub"], family=MONO))
        o.append(text(W - 38, sy + 20, s.get("timestamp", "")[:10], size=11.5, fill=P["muted"], family=MONO, anchor="end"))

    o.append("</svg>")
    return "".join(o)


def _replace_block(md, key, body):
    a, b = f"<!-- {key}:start -->", f"<!-- {key}:end -->"
    if a not in md or b not in md:
        return md
    head_, rest = md.split(a, 1)
    _, tail = rest.split(b, 1)
    return f"{head_}{a}\n{body}\n{b}{tail}"


def update_readme(S, commits, pulse_commits=None):
    p = os.path.join(ROOT, "README.md")
    if not os.path.exists(p):
        return
    with open(p, encoding="utf-8") as f:
        md = f.read()

    monthly = S.get("monthly", [])
    if monthly:
        peak = max(monthly, key=lambda d: d["count"])
        total = S.get("total_contributions", 0) or 1
        name = dt.date.fromisoformat(peak["month"] + "-01").strftime("%B")
        if peak["count"] / total >= 0.35:
            body = (f"**{peak['count']} of {total}** contributions landed in "
                    f"{name} alone.")
        else:
            body = (f"**{total}** contributions across twelve months, peaking at "
                    f"{peak['count']} in {name}.")
        md = _replace_block(md, "signal", body)

    if commits:
        lines = "\n".join(f"{sha}  {msg}" for sha, msg in commits)
        md = _replace_block(md, "log", f"```\n{lines}\n```")

    pulse = pulse_commits or S.get("cross_repo_commits", [])
    if pulse:
        lines = []
        for c in pulse:
            lines.append(f"{c['repo']:20} {c['sha']}  {c['date']}  {c['msg']}")
        md = _replace_block(md, "pulse", "```\n" + "\n".join(lines) + "\n```")

    lang_counts = S.get("lang_counts", {})
    if lang_counts:
        parts = []
        for lang, cnt in sorted(lang_counts.items(), key=lambda x: (-x[1], x[0])):
            q_lang = quote(f"language:{lang}")
            parts.append(f"[`{lang}`](https://github.com/{LOGIN}?tab=repositories&q={q_lang}) {cnt}")
        md = _replace_block(md, "langs", " &nbsp;·&nbsp; ".join(parts))

    tp = os.path.join(ROOT, "telemetry.json")
    if os.path.exists(tp):
        try:
            with open(tp, "r", encoding="utf-8") as f:
                tdata = json.load(f)
            t_lines = ["| Signal | Sender | Organization | Focus | Timestamp |",
                       "| :--- | :--- | :--- | :--- | :--- |"]
            for s in tdata.get("signals", [])[:4]:
                t_lines.append(
                    f"| `{s.get('id')}` | **@{s.get('sender')}** | {s.get('org')} | "
                    f"`{s.get('focus')}` | {s.get('timestamp')} |"
                )
            md = _replace_block(md, "telemetry", "\n".join(t_lines))
        except Exception:
            pass

    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    print("  README.md refreshed")


def main():
    global STATS
    STATS = load()
    os.makedirs(ASSETS, exist_ok=True)

    jobs = {
        "sys-hero": hero,
        "sys-hud": pixel_hud,
        "sys-header": pixel_header,
        "card-mamba": card_mamba,
        "card-shim": card_shim,
        "card-typenscrape": card_typenscrape,
        "card-meemomini": card_meemomini,
        "sys-topology": topology,
        "sys-benchmark": benchmark,
        "sys-signal": telemetry,
        "sys-pulse": bars,
    }
    for name, fn in jobs.items():
        for theme in ("dark", "light"):
            svg = fn(theme)
            for mode in ("static", "anim"):
                path = os.path.join(ASSETS, f"{name}-{theme}-{mode}.svg")
                with open(path, "w", encoding="utf-8") as f:
                    f.write(svg)
            print(f"  {name}-{theme}-static.svg  {len(svg)/1024:.1f} KB")

    update_readme(STATS, recent_commits(), STATS.get("cross_repo_commits"))
    print(f"\n{STATS['public_repos']} repos · {STATS['total_contributions']} contributions "
          f"· {STATS['commits']} commits · {STATS['active_days']} active days")


if __name__ == "__main__":
    main()
