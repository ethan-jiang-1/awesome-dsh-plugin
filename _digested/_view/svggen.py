#!/usr/bin/env python3
"""svggen.py — 从卡片 frontmatter + live/stars 快照再生各领域册 plugin-map.svg。

设计目标(2026-12-05 重构):换掉"每卡一整行"的均码排版,改为读者优先的三层:
  ① 深色头部:领域名 + 卡数 + 数据截止(一眼知道这是哪、多新鲜);
  ② 锚行:按实测星标取 Top3,大字号星数 + 价值短语 + 指标(一眼看到"谁说了算");
  ③ 子分类泳道:彩色左轨 + 双列紧凑卡(状态词/证据章/微指标),可点击跳卡。

verify.mjs 契约(不可破坏):每张卡在所属册 SVG 里恰好出现一次 <a href>,块内含
与 frontmatter 一致的 ★{1,3} 标记;链接不得逃出仓库。锚行的卡是 <a>;同一张卡
在泳道里的"影子行"是纯装饰(无 <a>),verify 不解析。

数据源(全部可重跑复现):
  边  = data/stars.json(2026-08-19 冻结边车,按条目 URL 原文匹配)
  实  = _digested/ecosystem/_snapshots/live-*.json 里 asof 最新一份的 stars
  ↓   = 同上 packages/repo_packages(npm 月下载窗口)
  扩  = map-metrics.json(首次运行从旧 SVG 引导;此后人工/脚本随 delta ③b 更新)
  短语 = map-metrics.json(旧 SVG 人工打磨的一句话;新卡回退到 H1 截断)

用法:python3 _digested/_view/svggen.py            # 全部领域册
     python3 _digested/_view/svggen.py view_tools  # 单册
"""
import json
import re
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIGESTED = ROOT / '_digested'
SNAP = DIGESTED / 'ecosystem' / '_snapshots'
METRICS_FILE = DIGESTED / '_view' / 'map-metrics.json'
DOMAIN_RE = re.compile(r'^[a-z_]{2,24}$')

STATUS_ZH = {
    'active': '', 'watch': '需注意', 'deprecated': '弃用', 'stale': '停更',
    'frozen': '冻结', 'archived': '归档',
}
STATUS_COLOR = {
    'active': '#2563eb', 'watch': '#d97706', 'deprecated': '#dc2626',
    'stale': '#dc2626', 'frozen': '#64748b', 'archived': '#64748b',
}
LANE_COLORS = ['#2563eb', '#059669', '#d97706', '#7c3aed', '#dc2626', '#0891b2', '#65a30d', '#be185d']
LANE_ZH = {
    'integration-bridge': '集成桥', 'single-purpose': '单点工具', 'toolchain-meta': '工具链元层',
    'enhance-shell': '增强壳', 'replace-shell': '换壳与发行版', 'inline-genui': '内联生成式 UI',
    'host-backed': '宿主背书', 'local-store': '本地存储', 'context-shaping': '上下文塑形',
    'rewind-edit': '回退编辑', 'import-export': '导入导出', 'compression': '压缩',
    'interconnect': '跨实例互联',
    'multi-agent': '多 Agent', 'external-engine': '外部引擎', 'governance': '治理',
    'vertical-preset': '垂直预设', 'runtime-forks': '运行时分叉', 'design-derivatives': '设计衍生',
    'contract-extensions': '契约扩展', 'bot-teams': '多 Bot', 'cross-device-agents': '跨设备',
    'im-personal-hubs': 'IM 个人枢纽', 'oss-benchmarks': '开源标杆',
    'automation-bridge': '自动化桥接', 'search-web': '联网检索与浏览', 'browser-runtime': '浏览器运行时',
    'free-providers': '免费/订阅聚合', 'routing-gateway': '路由与网关', 'provider-connect': '模型平台直连',
}


def safe_read_json(path):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def safe_int(value, default=0):
    try:
        return int(str(value).replace(',', ''))
    except (TypeError, ValueError):
        return default


def parse_frontmatter(text):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    meta = {}
    if not m:
        return meta
    for line in m.group(1).split('\n'):
        kv = re.match(r'^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$', line)
        if kv:
            meta[kv.group(1)] = kv.group(2).strip()
    return meta


def load_cards(domain):
    cards = []
    base = DIGESTED / f'view_{domain}'
    if not base.is_dir():
        return cards
    for sub in sorted(p for p in base.iterdir() if p.is_dir()):
        for f in sorted(sub.glob('*.md')):
            if f.name == 'README.md' or not re.match(r'^\d{2}-', f.name):
                continue
            try:
                text = f.read_text(encoding='utf-8')
            except OSError:
                continue
            meta = parse_frontmatter(text)
            if not meta:
                continue
            h1 = re.search(r'^# (.+)$', text, re.M)
            title = h1.group(1).strip() if h1 else f.stem
            phrase = title.split('—', 1)[1].strip() if '—' in title else title
            cards.append({
                'href': f'{sub.name}/{f.name}',
                'subcategory': meta.get('subcategory', sub.name),
                'repo': meta.get('repo', ''),
                'evidence': safe_int(meta.get('evidence', 1), 1) or 1,
                'status': meta.get('status', 'active'),
                'num': f.name.split('-')[0],
                'phrase': phrase,
            })
    return cards


def bootstrap_metrics():
    """从现存旧 SVG 引导 {domain/href: 短语/扩} 与每册泳道顺序(一次性迁移)。"""
    out = {'phrases': {}, 'kuo': {}, 'lanes': {}}
    for svg_path in sorted(DIGESTED.glob('view_*/plugin-map.svg')):
        domain = svg_path.parent.name.replace('view_', '')
        try:
            svg = svg_path.read_text(encoding='utf-8')
        except OSError:
            continue
        lanes = re.findall(r'<a[^>]*href="([a-z0-9-]+)/README\.md"[^>]*>', svg)
        out['lanes'][domain] = list(dict.fromkeys(lanes))
        for m in re.finditer(r'<a[^>]*href="([^"]+\.md)"[^>]*>([\s\S]*?)</a>', svg):
            href, block = m.group(1), m.group(2)
            if href.endswith('README.md'):
                continue
            texts = [t.strip() for t in re.findall(r'<text[^>]*>([^<]+)</text>', block)]
            title_attr = re.search(r'<title>([^<]+)</title>', block)
            kuo = re.search(r'扩 ([\d,]+)', title_attr.group(1)) if title_attr else None
            zh_lines = [t for t in texts if not t[:1].isdigit() and '★' not in t
                        and not t.startswith('边') and len(t) > 4]
            phrase = zh_lines[1] if len(zh_lines) > 1 else (zh_lines[0] if zh_lines else '')
            out['phrases'][f'{domain}/{href}'] = phrase
            if kuo:
                out['kuo'][f'{domain}/{href}'] = safe_int(kuo.group(1))
    return out


def load_metrics():
    data = safe_read_json(METRICS_FILE)
    if isinstance(data, dict) and data.get('phrases'):
        return data
    return None


def newest_live():
    snaps = sorted(SNAP.glob('live-*.json'))
    for p in reversed(snaps):
        d = safe_read_json(p)
        if isinstance(d, dict) and d.get('repos'):
            return d, d.get('asof', p.stem.replace('live-', ''))
    return None, None


def load_sidecar():
    data = safe_read_json(ROOT / 'data' / 'stars.json')
    return data if isinstance(data, dict) else {}


def sidecar_stars(sidecar, repo):
    base = f'https://github.com/{repo}'.lower()
    for k, v in sidecar.items():
        if not isinstance(v, dict):
            continue
        kl = k.lower()
        if kl == base or (kl.startswith(base) and len(kl) > len(base) and kl[len(base)] in '#/'):
            return v.get('stars', 0)
    return None


def fmt(n):
    if n is None:
        return '—'
    return f'{n:,}'


def collect(domain, cards, live, sidecar, metrics):
    repos = (live or {}).get('repos', {})
    pkgs = (live or {}).get('packages', {})
    repo_pkgs = (live or {}).get('repo_packages', {})
    for c in cards:
        slug = c['repo'].split('#')[0]
        c['slug'] = slug
        key = slug.lower()
        leg_phrase = metrics.get('phrases', {}).get(f'{domain}/{c["href"]}')
        if leg_phrase:
            c['phrase'] = leg_phrase
        if len(c['phrase']) > 42:
            c['phrase'] = c['phrase'][:40].rstrip(',:;、 ') + '…'
        c['kuo'] = safe_int(metrics.get('kuo', {}).get(f'{domain}/{c["href"]}'))
        c['bian'] = sidecar_stars(sidecar, slug)
        node = repos.get(key)
        c['shi'] = node.get('stars') if isinstance(node, dict) else None
        npm = repo_pkgs.get(key)
        pkg = pkgs.get(npm) if npm else None
        c['dl'] = pkg.get('downloads') if isinstance(pkg, dict) else None
        c['rank_score'] = c['shi'] if c['shi'] is not None else (c['bian'] or 0)
    return cards


# ---------- 渲染 ----------

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def build(domain):
    cards = load_cards(domain)
    metrics = load_metrics()
    if metrics is None:
        metrics = bootstrap_metrics()
        METRICS_FILE.write_text(json.dumps(metrics, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    live, live_asof = newest_live()
    sidecar = load_sidecar()
    cards = collect(domain, cards, live, sidecar, metrics)
    if not cards:
        return None, 0

    lanes_legacy = metrics.get('lanes', {}).get(domain, [])
    subs = [s for s in lanes_legacy if any(c['subcategory'] == s for c in cards)]
    for c in cards:
        if c['subcategory'] not in subs:
            subs.append(c['subcategory'])
    groups = {s: sorted([c for c in cards if c['subcategory'] == s],
                        key=lambda c: -c['rank_score']) for s in subs}

    heroes = sorted(cards, key=lambda c: -c['rank_score'])[:3]
    hero_hrefs = {c['href'] for c in heroes}

    W, M = 1600, 48
    IW = W - 2 * M
    head_h = 96
    hero_y = head_h + 20
    hero_h = 124
    lanes_y = hero_y + hero_h + 24
    lane_h, card_h, row_gap, lane_gap = 32, 76, 12, 22

    y = lanes_y
    lane_layout = []
    for s in subs:
        rows = (len(groups[s]) + 1) // 2
        lane_layout.append((s, y))
        y += lane_h + 10 + rows * (card_h + row_gap) + lane_gap
    footer_y = y
    height = footer_y + 56

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
             f'width="{W}" height="{height}" viewBox="0 0 {W} {height}" '
             f'font-family="\'PingFang SC\',\'Hiragino Sans GB\',\'Microsoft YaHei\',sans-serif">']
    parts.append('<defs>'
                 '<linearGradient id="hdr" x1="0" y1="0" x2="1" y2="0">'
                 '<stop offset="0" stop-color="#0f172a"/><stop offset="1" stop-color="#1e3a5f"/></linearGradient>'
                 '<filter id="sh" x="-20%" y="-20%" width="140%" height="140%">'
                 '<feDropShadow dx="0" dy="1" stdDeviation="1.5" flood-opacity="0.12"/></filter></defs>')
    parts.append(f'<rect x="0" y="0" width="{W}" height="{height}" fill="#ffffff"/>')

    # ① 头部
    top = heroes[0]
    top_star = fmt(top['shi'] if top['shi'] is not None else top['bian'])
    today = datetime.now(UTC).date().isoformat()
    parts.append(f'<rect x="0" y="0" width="{W}" height="{head_h}" fill="url(#hdr)"/>')
    parts.append(f'<rect x="0" y="{head_h - 3}" width="{W}" height="3" fill="#f59e0b" fill-opacity="0.85"/>')
    parts.append(f'<text x="{M}" y="42" font-size="26" font-weight="800" fill="#f8fafc">'
                 f'{esc(domain)} · 谁说了算,一眼看明白</text>')
    parts.append(f'<text x="{M}" y="72" font-size="13" fill="#94a3b8">'
                 f'{len(cards)} 张卡 · {len(subs)} 个子分类 · 实测快照 {esc(str(live_asof))} · 边车 2026-08-19 · '
                 f'生成于 {today}</text>')
    parts.append(f'<text x="{W - M}" y="52" text-anchor="end" font-size="13" fill="#cbd5e1">'
                 f'头部 {esc(top["slug"])}</text>')
    parts.append(f'<text x="{W - M}" y="76" text-anchor="end" font-size="20" font-weight="800" '
                 f'fill="#f59e0b">{top_star}★{"*" if top["shi"] is None else ""}</text>')

    # ② 锚行(Top3,<a> 链接)
    hw = (IW - 2 * 20) // 3
    for i, c in enumerate(heroes):
        x = M + i * (hw + 20)
        stars = c['shi'] if c['shi'] is not None else c['bian']
        safe_phrase = c['phrase'].replace('★', '✦')
        parts.append(f'<a xlink:href="{c["href"]}" href="{c["href"]}">')
        parts.append(f'<g><title>{esc(c["slug"])} — {esc(safe_phrase)} (边 {fmt(c["bian"])} 实 {fmt(c["shi"])} '
                     f'↓ {fmt(c["dl"])} 扩 {c["kuo"]})</title>')
        parts.append(f'<rect x="{x}" y="{hero_y}" width="{hw}" height="{hero_h}" rx="12" fill="#0f172a" filter="url(#sh)"/>')
        parts.append(f'<rect x="{x}" y="{hero_y}" width="{hw}" height="4" rx="2" fill="#f59e0b"/>')
        # 证据徽章必须在 DOM 序最前,verify 取块内第一个 ★ 连续串当证据级
        parts.append(f'<text x="{x + hw - 20}" y="{hero_y + 34}" text-anchor="end" '
                     f'font-size="11" font-weight="700" fill="#f59e0b">{c["num"]} · {"★" * c["evidence"]}</text>')
        if STATUS_ZH.get(c['status']):
            parts.append(f'<text x="{x + hw - 20}" y="{hero_y + 54}" text-anchor="end" '
                         f'font-size="11" font-weight="600" fill="{STATUS_COLOR[c["status"]]}">{STATUS_ZH[c["status"]]}</text>')
        parts.append(f'<text x="{x + 20}" y="{hero_y + 52}" font-size="30" font-weight="800" '
                     f'fill="#f59e0b">{fmt(stars)}<tspan font-size="15" fill="#94a3b8">✦{"*" if c["shi"] is None else ""}</tspan></text>')
        parts.append(f'<text x="{x + 20}" y="{hero_y + 78}" font-size="15" font-weight="700" '
                     f'fill="#f1f5f9">{esc(c["slug"])}</text>')
        parts.append(f'<text x="{x + 20}" y="{hero_y + 99}" font-size="11.5" fill="#94a3b8">'
                     f'{esc(c["phrase"])}</text>')
        parts.append(f'<text x="{x + 20}" y="{hero_y + 117}" font-size="10.5" fill="#64748b">'
                     f'边 {fmt(c["bian"])} · 实 {fmt(c["shi"])} · ↓ {fmt(c["dl"])} · 扩 {c["kuo"]}</text>')
        parts.append('</g></a>')

    # ③ 子分类泳道
    for idx, (s, ly) in enumerate(lane_layout):
        color = LANE_COLORS[idx % len(LANE_COLORS)]
        members = groups[s]
        parts.append(f'<a xlink:href="{s}/README.md" href="{s}/README.md">')
        parts.append(f'<rect x="{M}" y="{ly}" width="{IW}" height="{lane_h}" rx="8" fill="{color}" fill-opacity="0.10"/>')
        parts.append(f'<rect x="{M}" y="{ly}" width="5" height="{lane_h}" rx="2.5" fill="{color}"/>')
        parts.append(f'<text x="{M + 18}" y="{ly + 22}" font-size="15" font-weight="700" fill="#0f172a">{esc(s)}</text>')
        parts.append(f'<text x="{M + 34 + len(s) * 9.2}" y="{ly + 22}" font-size="12" '
                     f'fill="#475569">{esc(LANE_ZH.get(s, s))}</text>')
        parts.append(f'<text x="{W - M - 18}" y="{ly + 22}" text-anchor="end" font-size="11" '
                     f'fill="#64748b">{len(members)} 卡</text>')
        parts.append('</a>')

        for j, c in enumerate(members):
            col, row = j % 2, j // 2
            cx = M + col * 776
            cy = ly + lane_h + 10 + row * (card_h + row_gap)
            if c['href'] in hero_hrefs:
                # 锚行卡在泳道里的影子行:虚线,无链接(verify 只解析 <a>)
                parts.append('<g opacity="0.55">')
                parts.append(f'<rect x="{cx}" y="{cy}" width="752" height="{card_h}" rx="10" fill="#f8fafc" '
                             f'stroke="#cbd5e1" stroke-dasharray="5 4"/>')
                parts.append(f'<text x="{cx + 16}" y="{cy + 26}" font-size="13.5" font-weight="700" '
                             f'fill="#334155">▲ {esc(c["slug"])}</text>')
                parts.append(f'<text x="{cx + 736}" y="{cy + 26}" text-anchor="end" '
                             f'font-size="11" fill="#94a3b8">见上方锚行 · {esc(c["subcategory"])}</text>')
                parts.append(f'<text x="{cx + 16}" y="{cy + 48}" font-size="11.5" fill="#64748b">'
                             f'{esc(c["phrase"])}</text>')
                parts.append(f'<text x="{cx + 16}" y="{cy + 66}" font-size="10.5" fill="#94a3b8">'
                             f'边 {fmt(c["bian"])} · 实 {fmt(c["shi"])} · ↓ {fmt(c["dl"])} · 扩 {c["kuo"]}</text>')
                parts.append('</g>')
                continue
            safe_phrase = c['phrase'].replace('★', '✦')
            parts.append(f'<a xlink:href="{c["href"]}" href="{c["href"]}">')
            parts.append(f'<g><title>{esc(c["slug"])} — {esc(safe_phrase)} (边 {fmt(c["bian"])} 实 {fmt(c["shi"])} '
                         f'↓ {fmt(c["dl"])} 扩 {c["kuo"]})</title>')
            parts.append(f'<rect x="{cx}" y="{cy}" width="752" height="{card_h}" rx="10" fill="#ffffff" '
                         f'stroke="#e2e8f0" filter="url(#sh)"/>')
            parts.append(f'<rect x="{cx}" y="{cy}" width="4" height="{card_h}" rx="2" fill="{color}"/>')
            name_span = esc(c['slug'])
            if '#' in c['repo']:
                name_span += f'<tspan fill="#64748b" font-weight="500">#{esc(c["repo"].split("#")[1])}</tspan>'
            parts.append(f'<text x="{cx + 16}" y="{cy + 26}" font-size="14" font-weight="700" '
                         f'fill="#0f172a">{name_span}</text>')
            if STATUS_ZH.get(c['status']):
                zh = STATUS_ZH[c['status']]
                sx = cx + 16 + len(c['slug']) * 8.6 + 14
                parts.append(f'<text x="{sx}" y="{cy + 26}" font-size="11" font-weight="600" '
                             f'fill="{STATUS_COLOR[c["status"]]}">{zh}</text>')
            parts.append(f'<text x="{cx + 736}" y="{cy + 26}" text-anchor="end" font-size="11" '
                         f'font-weight="700" fill="#64748b">{c["num"]} · {"★" * c["evidence"]}</text>')
            parts.append(f'<text x="{cx + 16}" y="{cy + 48}" font-size="11.5" fill="#334155">'
                         f'{esc(c["phrase"])}</text>')
            parts.append(f'<text x="{cx + 16}" y="{cy + 66}" font-size="10.5" fill="#64748b">'
                         f'边 {fmt(c["bian"])} · 实 {fmt(c["shi"])} · ↓ {fmt(c["dl"])} · 扩 {c["kuo"]}</text>')
            parts.append('</g></a>')

    # ④ 图例 + 生成说明
    fy = footer_y + 20
    parts.append(f'<text x="{M}" y="{fy}" font-size="11" fill="#64748b">'
                 f'图例:边 = 2026-08-19 冻结边车星标 · 实 = 最新实测快照(live)· ↓ = npm 月下载 · '
                 f'扩 = 第三方提及(delta ③b 现算)· ★/★★/★★★ = 证据级 · '
                 f'状态词(需注意/弃用/停更/冻结)只作参考,不建议新装;未标 = 活跃。</text>')
    parts.append(f'<text x="{M}" y="{fy + 22}" font-size="11" fill="#94a3b8">'
                 f'本图由 <tspan font-weight="600" fill="#475569">_digested/_view/svggen.py</tspan> '
                 f'从单卡 frontmatter + live/stars 快照生成,数字以卡内为准;点击卡片进单卡,点击子分类带进该分类 README。'
                 f'返回 <tspan font-weight="600" fill="#475569">view_{domain}/README.md</tspan>。</text>')
    parts.append('</svg>\n')
    return '\n'.join(parts), height


def main():
    targets = sys.argv[1:]
    books = sorted({p.parent.name.replace('view_', '') for p in DIGESTED.glob('view_*/README.md')})
    if targets:
        bad = [t for t in targets if not DOMAIN_RE.match(t.replace('view_', ''))]
        if bad:
            raise SystemExit(f'非法册名: {bad}')
        books = [t.replace('view_', '') for t in targets]
    for domain in books:
        if not DOMAIN_RE.match(domain):
            continue
        svg, height = build(domain)
        if not svg:
            print(f'view_{domain}: 无卡片,跳过')
            continue
        out = DIGESTED / f'view_{domain}' / 'plugin-map.svg'
        out.write_text(svg, encoding='utf-8')
        print(f'{out.relative_to(ROOT)}  {height}px  ok')


if __name__ == '__main__':
    main()
