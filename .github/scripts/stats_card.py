"""Render an animated GitHub stats card for the profile README.

Runs in GitHub Actions (see .github/workflows/profile-cards.yml) with the
workflow's GITHUB_TOKEN, so it never depends on a public stats service.
Usage: python stats_card.py <output.svg>
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from xml.sax.saxutils import escape

USER = os.environ.get('GH_USER', 'NasamuAlhassan')
TOKEN = os.environ.get('GITHUB_TOKEN', '')

BG = '#0b0f14'; PANEL = '#111821'; BORDER = '#1f2a36'
TEXT = '#e6edf3'; MUTED = '#9aa7b4'; FAINT = '#6b7785'
EMERALD = '#10b981'; MINT = '#34d399'; AMBER = '#f5b841'; SKY = '#38bdf8'
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SERIF = "'Iowan Old Style','Palatino Linotype',Georgia,'Times New Roman',serif"
LEVEL = {'NONE': '#161d27', 'FIRST_QUARTILE': '#0e4429', 'SECOND_QUARTILE': '#006d32',
         'THIRD_QUARTILE': '#26a641', 'FOURTH_QUARTILE': '#39d353'}

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, first: 100) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}
"""


def fetch():
    if os.environ.get('MOCK_DATA'):
        return json.load(open(os.environ['MOCK_DATA']))
    req = urllib.request.Request(
        'https://api.github.com/graphql',
        data=json.dumps({'query': QUERY, 'variables': {'login': USER}}).encode(),
        headers={'Authorization': f'bearer {TOKEN}', 'Content-Type': 'application/json',
                 'User-Agent': 'profile-cards'})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get('errors'):
        raise SystemExit(f"GraphQL error: {data['errors']}")
    return data['data']['user']


def streaks(days):
    counts = [d['contributionCount'] for d in days]
    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0:  # today may not have activity yet
        i -= 1
    current = 0
    while i >= 0 and counts[i] > 0:
        current += 1; i -= 1
    return current, longest


def render(user):
    repos = user['repositories']
    cal = user['contributionsCollection']['contributionCalendar']
    weeks = cal['weeks']
    days = [d for w in weeks for d in w['contributionDays']]
    current, longest = streaks(days)
    stars = sum(n['stargazerCount'] for n in repos['nodes'])
    langs = {}
    for n in repos['nodes']:
        for e in n['languages']['edges']:
            name = e['node']['name']
            langs.setdefault(name, [0, e['node']['color'] or FAINT])
            langs[name][0] += e['size']
    total = sum(v[0] for v in langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]

    W, H = 1000, 290
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{BG}" stroke="{BORDER}"/>',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="{EMERALD}" stroke-width="1.6" '
         f'stroke-dasharray="140 2600" stroke-linecap="round" style="animation:shine 9s linear infinite"/>',
         f'<circle cx="34" cy="36" r="4.5" fill="{EMERALD}" style="animation:pulse 2s ease-in-out infinite"/>',
         f'<text x="46" y="40" class="m" font-size="11" letter-spacing="2" fill="{MINT}">LIVE FROM GITHUB</text>',
         f'<text x="{W-28}" y="40" text-anchor="end" class="m" font-size="11" fill="{FAINT}">updated {dt.date.today():%d %b %Y}</text>']
    tiles = [(f"{cal['totalContributions']:,}", 'contributions in 12 months', EMERALD),
             (f'{current}', 'current streak in days', AMBER),
             (f'{longest}', 'longest streak in days', SKY),
             (f"{repos['totalCount']}", f"public repos · {stars} stars", TEXT)]
    tw, th = 204, 96
    for i, (v, lab, col) in enumerate(tiles):
        x = 28 + (i % 2) * (tw + 12); y = 60 + (i // 2) * (th + 12)
        b.append(f'<g style="animation:rise .7s ease-out {.1+i*.1:.1f}s both">'
                 f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>'
                 f'<text x="{x+16}" y="{y+48}" class="f" font-size="34" font-weight="700" fill="{col}">{escape(v)}</text>'
                 f'<text x="{x+16}" y="{y+74}" class="s" font-size="12" fill="{MUTED}">{escape(lab)}</text></g>')

    # heatmap: last 27 weeks
    hx, hy, cell, gap = 476, 62, 14, 4
    recent = weeks[-27:]
    for wi, w in enumerate(recent):
        for d in w['contributionDays']:
            wd = dt.date.fromisoformat(d['date']).isoweekday() % 7
            x = hx + wi * (cell + gap); y = hy + wd * (cell + gap)
            col = LEVEL.get(d['contributionLevel'], LEVEL['NONE'])
            b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{col}">'
                     f'<title>{d["date"]}: {d["contributionCount"]}</title></rect>'.replace(
                         '>', f' style="animation:pop .4s ease-out {wi*0.035 + wd*0.02:.2f}s both" class="fb">', 1))
    b.append(f'<text x="{hx}" y="{hy+7*(cell+gap)+12}" class="m" font-size="10.5" fill="{FAINT}">last 6 months</text>')
    lx = hx + 27 * (cell + gap) - gap
    for k, lv in enumerate(['NONE', 'FIRST_QUARTILE', 'SECOND_QUARTILE', 'THIRD_QUARTILE', 'FOURTH_QUARTILE']):
        b.append(f'<rect x="{lx - (5-k)*14}" y="{hy+7*(cell+gap)+3}" width="10" height="10" rx="2" fill="{LEVEL[lv]}"/>')

    # language bar
    by = 228; bw = 27 * (cell + gap) - gap; x = hx
    b.append(f'<rect x="{hx}" y="{by}" width="{bw}" height="10" rx="5" fill="{PANEL}"/>')
    segs = []; lx = hx
    for i, (name, (size, color)) in enumerate(top):
        w = bw * size / total
        segs.append(f'<rect x="{x:.1f}" y="{by}" width="{max(w-2, 1):.1f}" height="10" rx="3" fill="{color}" '
                    f'style="transform-origin:{x:.1f}px 0;animation:grow .8s ease-out {0.9+i*.15:.2f}s both"/>')
        x += w
    b.extend(segs)
    lx = hx
    for name, (size, color) in top[:5]:
        label = f'{name} {100*size/total:.0f}%'
        if lx + 13 + len(label) * 6.6 > hx + bw:
            break
        b.append(f'<circle cx="{lx+4}" cy="{by+27}" r="4" fill="{color}"/>'
                 f'<text x="{lx+13}" y="{by+31}" class="s" font-size="11.5" fill="{MUTED}">{escape(label)}</text>')
        lx += len(label) * 6.6 + 26
    css = f'''
.s{{font-family:{SANS}}} .m{{font-family:{MONO}}} .f{{font-family:{SERIF}}}
.fb{{transform-box:fill-box;transform-origin:center}}
@keyframes rise{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:translateY(0)}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.3)}}to{{opacity:1;transform:scale(1)}}}}
@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
@keyframes shine{{to{{stroke-dashoffset:-2740}}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
'''
    title = (f"GitHub activity: {cal['totalContributions']} contributions in the last 12 months, "
             f"current streak {current} days, longest {longest} days, {repos['totalCount']} public repos")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="{escape(title)}"><title>{escape(title)}</title><style>{css}</style>{"".join(b)}</svg>')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'dist/stats.svg'
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    svg = render(fetch())
    with open(out, 'w', encoding='utf-8') as f:
        f.write(svg)
    print(f'wrote {out} ({len(svg)} bytes)')
