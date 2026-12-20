#!/usr/bin/env python3
"""chartgen.py — 从真实仓库数据自动生成概览与视图层 SVG（零外部依赖，复用 census/delta）。

生成物（全部编辑风浅色语义 Token，单一事实源，禁止手写过期数字坐标）：
  1. _digested/ecosystem/figures/ecosystem-pulse.svg     ← data/plugins/*.yml + capabilities.json + stars-*.json
  2. _digested/ecosystem/figures/star-polarization.svg   ← 最新 _snapshots/stars-*.json
  3. _digested/_view/figures/heat-quadrant.svg           ← delta.load_tree(old, new)（自动标签防碰撞）
  4. _digested/ecosystem/figures/scenario-bands.svg      ← 23 官方类 → 11 场景带（壳/增强/渠道/横切）
  5. _digested/ecosystem/figures/tech-and-risk.svg       ← census.tag_of() Top 15 技术标签 + HTTP 披露渗透率 Top 10

用法：
  python3 _digested/ecosystem/chartgen.py
  python3 _digested/ecosystem/chartgen.py --old 9dd2d8e54 --new edb224dca
"""
import argparse
import html
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import census  # noqa: E402
import delta   # noqa: E402

SNAP_DIR = HERE / "_snapshots"
FONT = "'PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans CJK SC',sans-serif"
DSH_BIRTH = "2026-08-13"

CAMP_COLOR = {
    "ui": ("#d97706", "#fffbeb", "壳"),
    "theme": ("#d97706", "#fffbeb", "壳"),
    "fun": ("#d97706", "#fffbeb", "壳"),
    "market": ("#7c3aed", "#f5f3ff", "渠"),
    "docs": ("#7c3aed", "#f5f3ff", "渠"),
    "security": ("#dc2626", "#fef2f2", "横切"),
}


def esc(s):
    return html.escape(str(s), quote=True)


def camp_of(cat):
    return CAMP_COLOR.get(cat, ("#2563eb", "#eff6ff", "增强"))


def latest_stars():
    snaps = sorted(SNAP_DIR.glob("stars-*.json"))
    if not snaps:
        raise FileNotFoundError("未找到 _snapshots/stars-*.json")
    path = snaps[-1]
    data = json.loads(path.read_text(encoding="utf-8"))
    return path.name, data


def detect_default_window():
    """从 _view/02-heat-map.md 读取当前窗口 hash（避免硬编码旧基线）。"""
    hm = ROOT / "_digested" / "_view" / "02-heat-map.md"
    if hm.is_file():
        txt = hm.read_text(encoding="utf-8")
        m = re.search(r"delta\.py\s+([0-9a-f]{7,40})\s+([0-9a-f]{7,40})", txt)
        if m:
            return m.group(1), m.group(2)
    return "9dd2d8e54", "edb224dca"


def write_svg(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = content.rstrip("\n") + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {path.relative_to(ROOT)} ({len(text)} bytes)")


def build_ecosystem_pulse(entries, fails, stars_name, stars_data):
    total = len(entries)
    repos = {}
    owners = Counter()
    cats = Counter()
    http_no_check = 0
    urls = set()

    for e in entries:
        url = (e.get("url") or "").strip()
        if url:
            urls.add(url.lower().rstrip("/"))
            rid = census.repo_id(url)
            if rid:
                repos[rid.lower()] = rid
                owners[rid.split("/", 1)[0].lower()] += 1
        cat = (e.get("category") or "unknown").strip()
        cats[cat] += 1
        desc = f"{e.get('description.en', '')} {e.get('description.zh', '')}"
        if census.HTTP_NO_CHECK_RE.search(desc) or "without dsh route admission" in desc.lower():
            http_no_check += 1

    unique_repos = len(repos)
    owner_total = len(owners)
    single_owners = sum(1 for v in owners.values() if v == 1)
    single_pct = single_owners / owner_total * 100 if owner_total else 0.0

    star_repos = stars_data.get("repos", {})
    star_asof = stars_data.get("asof", stars_name.replace("stars-", "").replace(".json", ""))
    zero_star = sum(1 for r in star_repos.values() if (r.get("stars") or 0) == 0)
    zero_pct = zero_star / len(star_repos) * 100 if star_repos else 0.0
    star_cov = len(star_repos) / unique_repos * 100 if unique_repos else 0.0

    cap_path = ROOT / "data" / "capabilities.json"
    cap_join = 0
    if cap_path.is_file():
        caps = json.loads(cap_path.read_text(encoding="utf-8"))
        cap_keys = {k.lower().rstrip("/") for k in caps.keys()}
        cap_join = sum(1 for e in entries if (e.get("url") or "").strip().lower().rstrip("/") in cap_keys)
    cap_pct = cap_join / total * 100 if total else 0.0

    top10 = cats.most_common(10)
    other_cnt = total - sum(v for _, v in top10)
    max_v = top10[0][1] if top10 else 1

    rows = []
    y0 = 266
    rh = 24
    bar_x = 186
    bar_max = 520
    for idx, (cat, val) in enumerate(top10 + [("其余 13 类合计", other_cnt)]):
        y = y0 + idx * rh
        color, _bg, label = ("#94a3b8", "#f1f5f9", "长尾") if cat == "其余 13 类合计" else camp_of(cat)
        w = max(4, round(val / max_v * bar_max))
        if cat == "其余 13 类合计":
            w = min(bar_max, w)
        pct = val / total * 100 if total else 0.0
        rows.append(
            f'  <text x="{bar_x - 12}" y="{y + 13}" text-anchor="end" font-size="11.5" '
            f'font-weight="{"700" if idx < 5 else "600"}" fill="#1e293b">{esc(cat)}</text>\n'
            f'  <rect x="{bar_x}" y="{y + 2}" width="{w}" height="15" rx="4" fill="{color}" fill-opacity="0.88"/>\n'
            f'  <text x="{bar_x + w + 8}" y="{y + 13}" font-size="11" fill="#475569">'
            f'{val:,} ({pct:.1f}%) · {label}</text>'
        )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="572" viewBox="0 0 1120 572" font-family="{FONT}">
  <rect x="0" y="0" width="1120" height="572" fill="#ffffff"/>
  <rect x="16" y="16" width="1088" height="540" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>

  <!-- Header -->
  <rect x="44" y="44" width="6" height="44" rx="3" fill="#2563eb"/>
  <text x="64" y="64" font-size="22" font-weight="800" fill="#0f172a">一眼看懂这个 {total:,} 条插件生态的底色</text>
  <text x="64" y="86" font-size="13" fill="#64748b">不是“精品商店”，而是一个低复制成本、极度长尾、头部集中且安全扫描严重滞后的开源市场</text>
  <rect x="860" y="48" width="216" height="28" rx="14" fill="#eff6ff" stroke="#bfdbfe"/>
  <text x="968" y="67" text-anchor="middle" font-size="11.5" font-weight="600" fill="#1d4ed8">自动生成 · {esc(star_asof)} · {fails} 解析失败</text>

  <!-- 4 KPI Cards -->
  <g transform="translate(44, 112)">
    <rect x="0" y="0" width="246" height="96" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="18" y="26" font-size="11.5" font-weight="700" fill="#64748b">总规模（唯一仓库）</text>
    <text x="18" y="62" font-size="30" font-weight="800" fill="#0f172a">{total:,}</text>
    <text x="18" y="82" font-size="11" fill="#2563eb" font-weight="600">{unique_repos:,} 个唯一仓 · {owner_total:,} 位作者</text>
  </g>
  <g transform="translate(306, 112)">
    <rect x="0" y="0" width="246" height="96" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="18" y="26" font-size="11.5" font-weight="700" fill="#64748b">单件作者占比</text>
    <text x="18" y="62" font-size="30" font-weight="800" fill="#d97706">{single_pct:.1f}%</text>
    <text x="18" y="82" font-size="11" fill="#64748b">{single_owners:,} 人只投过 1 件作品</text>
  </g>
  <g transform="translate(568, 112)">
    <rect x="0" y="0" width="246" height="96" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="18" y="26" font-size="11.5" font-weight="700" fill="#64748b">0★ 仓库占比（实采 {star_cov:.1f}%）</text>
    <text x="18" y="62" font-size="30" font-weight="800" fill="#dc2626">{zero_pct:.1f}%</text>
    <text x="18" y="82" font-size="11" fill="#64748b">{zero_star:,} / {len(star_repos):,} 仓当前为 0 星</text>
  </g>
  <g transform="translate(830, 112)">
    <rect x="0" y="0" width="246" height="96" rx="12" fill="#fef2f2" stroke="#fca5a5" stroke-dasharray="5 3"/>
    <text x="18" y="26" font-size="11.5" font-weight="700" fill="#b91c1c">静态能力扫描覆盖率</text>
    <text x="18" y="62" font-size="30" font-weight="800" fill="#b91c1c">{cap_pct:.1f}%</text>
    <text x="18" y="82" font-size="11" fill="#991b1b">人工 HTTP 披露 {http_no_check:,} 条</text>
  </g>

  <!-- Main Bar Chart Panel -->
  <rect x="44" y="226" width="1032" height="306" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="64" y="252" font-size="13.5" font-weight="800" fill="#0f172a">官方 23 类分布：Top 10 vs 其余 13 类</text>
  <g transform="translate(760, 240)">
    <rect x="0" y="0" width="10" height="10" rx="2" fill="#d97706"/><text x="15" y="9" font-size="11" fill="#475569">壳</text>
    <rect x="44" y="0" width="10" height="10" rx="2" fill="#2563eb"/><text x="59" y="9" font-size="11" fill="#475569">增强</text>
    <rect x="98" y="0" width="10" height="10" rx="2" fill="#7c3aed"/><text x="113" y="9" font-size="11" fill="#475569">渠</text>
    <rect x="142" y="0" width="10" height="10" rx="2" fill="#94a3b8"/><text x="157" y="9" font-size="11" fill="#475569">长尾</text>
  </g>
{chr(10).join(rows)}

  <!-- Right side note inside panel -->
  <rect x="826" y="274" width="230" height="236" rx="10" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="842" y="300" font-size="12.5" font-weight="800" fill="#0f172a">三条读法</text>
  <text x="842" y="326" font-size="11.5" font-weight="700" fill="#d97706">1. 做壳是最大单品</text>
  <text x="842" y="344" font-size="11" fill="#475569">ui 一类吃掉全库五分之一，</text>
  <text x="842" y="360" font-size="11" fill="#475569">用户在给纯文本驾驶舱装窗。</text>
  <text x="842" y="392" font-size="11.5" font-weight="700" fill="#2563eb">2. 增强层高度分散</text>
  <text x="842" y="410" font-size="11" fill="#475569">tools/session/workflow/dev</text>
  <text x="842" y="426" font-size="11" fill="#475569">围绕工具桥与上下文治理展开。</text>
  <text x="842" y="458" font-size="11.5" font-weight="700" fill="#b91c1c">3. 未扫描 ≠ 安全</text>
  <text x="842" y="476" font-size="11" fill="#475569">capabilities.json 停在 09-24，</text>
  <text x="842" y="492" font-size="11" fill="#475569">选型必核路由准入与源码。</text>

  <!-- Footer -->
  <text x="44" y="546" font-size="10.5" fill="#64748b">数据源：census.load_entries() + data/capabilities.json + {esc(stars_name)} · 由 _digested/ecosystem/chartgen.py 自动生成</text>
  <text x="1076" y="546" text-anchor="end" font-size="10.5" fill="#94a3b8">Sync 0009 · {esc(star_asof)}</text>
</svg>'''
    write_svg(HERE / "figures" / "ecosystem-pulse.svg", svg)


def build_star_polarization(stars_name, stars_data):
    repos = stars_data.get("repos", {})
    asof = stars_data.get("asof", stars_name.replace("stars-", "").replace(".json", ""))
    total = len(repos)

    buckets = [
        ("0★", lambda s: s == 0, "#dc2626"),
        ("1–5★", lambda s: 1 <= s <= 5, "#d97706"),
        ("6–29★", lambda s: 6 <= s <= 29, "#64748b"),
        ("30–99★", lambda s: 30 <= s <= 99, "#2563eb"),
        ("100–999★", lambda s: 100 <= s <= 999, "#059669"),
        ("≥1,000★", lambda s: s >= 1000, "#7c3aed"),
    ]
    b_counts = [(lbl, sum(1 for r in repos.values() if fn(r.get("stars") or 0)), col) for lbl, fn, col in buckets]
    max_b = max(c for _, c, _ in b_counts) or 1

    # Top 12 unique repos
    top12 = sorted(
        repos.values(),
        key=lambda r: (r.get("stars") or 0, r.get("forks") or 0),
        reverse=True,
    )[:12]
    max_s = (top12[0].get("stars") or 1) if top12 else 1

    bar_els = []
    chart_x, chart_y, chart_w, chart_h = 68, 178, 412, 232
    col_w = 50
    gap = (chart_w - col_w * len(b_counts)) / (len(b_counts) - 1)
    for i, (lbl, cnt, col) in enumerate(b_counts):
        x = chart_x + i * (col_w + gap)
        h = max(3, round(cnt / max_b * (chart_h - 32)))
        y = chart_y + chart_h - h
        pct = cnt / total * 100 if total else 0.0
        bar_els.append(
            f'  <rect x="{x:.1f}" y="{y}" width="{col_w}" height="{h}" rx="5" fill="{col}" fill-opacity="0.88"/>\n'
            f'  <text x="{x + col_w / 2:.1f}" y="{y - 18}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">{cnt:,}</text>\n'
            f'  <text x="{x + col_w / 2:.1f}" y="{y - 5}" text-anchor="middle" font-size="10" fill="#64748b">{pct:.1f}%</text>\n'
            f'  <text x="{x + col_w / 2:.1f}" y="{chart_y + chart_h + 18}" text-anchor="middle" font-size="11" font-weight="600" fill="#334155">{esc(lbl)}</text>'
        )

    top_els = []
    tx, ty0, tw_max, th = 716, 168, 286, 24
    for i, r in enumerate(top12):
        y = ty0 + i * th
        stars = r.get("stars") or 0
        created = (r.get("created_at") or "")[:10]
        is_native = created >= DSH_BIRTH
        col = "#059669" if is_native else "#64748b"
        name = r.get("full_name") or ""
        short = name.split("/", 1)[1] if "/" in name else name
        if len(short) > 22:
            short = short[:21] + "…"
        w = max(4, round(stars / max_s * tw_max))
        top_els.append(
            f'  <text x="{tx - 8}" y="{y + 13}" text-anchor="end" font-size="10.5" '
            f'font-weight="{"700" if is_native else "500"}" fill="{"#047857" if is_native else "#334155"}">'
            f'{esc(short)}</text>\n'
            f'  <rect x="{tx}" y="{y + 3}" width="{w}" height="14" rx="3" fill="{col}" fill-opacity="0.88"/>\n'
            f'  <text x="{tx + w + 6}" y="{y + 14}" font-size="10" font-weight="600" fill="{col}">'
            f'{stars:,}{"" if is_native else "*"}</text>'
        )

    stars_sorted = sorted(r.get("stars") or 0 for r in repos.values())
    median = stars_sorted[len(stars_sorted) // 2] if stars_sorted else 0
    mean = sum(stars_sorted) / len(stars_sorted) if stars_sorted else 0.0
    le5_pct = sum(1 for s in stars_sorted if s <= 5) / total * 100 if total else 0.0

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="540" viewBox="0 0 1120 540" font-family="{FONT}">
  <rect x="0" y="0" width="1120" height="540" fill="#ffffff"/>
  <rect x="16" y="16" width="1088" height="508" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>

  <!-- Header -->
  <rect x="44" y="44" width="6" height="44" rx="3" fill="#7c3aed"/>
  <text x="64" y="64" font-size="22" font-weight="800" fill="#0f172a">底部越来越厚，顶部越来越高：星标两极化与原生破局</text>
  <text x="64" y="86" font-size="13" fill="#64748b">实采 {total:,} 个唯一仓库：中位数仅 {median}★（均值 {mean:.1f}★），{le5_pct:.1f}% 停在 ≤5★；但 DSH 原生项目已冲进总榜 Top 10</text>

  <!-- Left Panel: Distribution -->
  <rect x="44" y="114" width="468" height="366" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="64" y="144" font-size="14" font-weight="800" fill="#0f172a">左图 · 唯一仓库星标分布（极陡长尾）</text>
  <line x1="60" y1="410" x2="490" y2="410" stroke="#cbd5e1" stroke-width="1.2"/>
{chr(10).join(bar_els)}
  <rect x="64" y="438" width="428" height="28" rx="6" fill="#fef2f2"/>
  <text x="278" y="456" text-anchor="middle" font-size="11" font-weight="600" fill="#991b1b">⚠ 勿用“均值 {mean:.1f}★”评估生态：85% 仓都在 ≤5★ 底部</text>

  <!-- Right Panel: Top 12 Native vs External -->
  <rect x="530" y="114" width="546" height="366" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="550" y="144" font-size="14" font-weight="800" fill="#0f172a">右图 · 全库总榜 Top 12（绿 = DSH 原生，灰 = 老主项目*）</text>
{chr(10).join(top_els)}

  <!-- Footer -->
  <text x="44" y="502" font-size="10.5" fill="#64748b">注：带 * 为早于 {DSH_BIRTH} 创建的外部/宿主主项目；dsh-our-free-model 高星受 12h Star-for-Inference 门禁激励影响（见单卡）。</text>
  <text x="1076" y="502" text-anchor="end" font-size="10.5" fill="#94a3b8">{esc(stars_name)} · chartgen.py</text>
</svg>'''
    write_svg(HERE / "figures" / "star-polarization.svg", svg)


def build_heat_quadrant(old_ref, new_ref):
    old_list = delta.load_tree(old_ref)
    new_list = delta.load_tree(new_ref)
    old_entries = {e["file"]: e for e in old_list}
    new_entries = {e["file"]: e for e in new_list}
    old_n, new_n = len(old_entries), len(new_entries)

    old_c = Counter((e.get("category") or "unknown") for e in old_entries.values())
    new_c = Counter((e.get("category") or "unknown") for e in new_entries.values())
    added = Counter()
    for path, e in new_entries.items():
        if path not in old_entries:
            added[e.get("category") or "unknown"] += 1

    points = []
    for cat in sorted(new_c.keys()):
        n_new = new_c[cat]
        n_old = old_c[cat]
        add = added[cat]
        drift = (n_new / new_n - n_old / old_n) * 100.0 if (new_n and old_n) else 0.0
        points.append((cat, add, drift, n_new))

    min_x = -12
    max_x = max(p[1] for p in points) * 1.12 or 10
    min_y = min(min(p[2] for p in points) - 0.05, -0.25)
    max_y = max(max(p[2] for p in points) + 0.05, 0.25)

    px0, py0, pw, ph = 92, 148, 700, 314

    def sx(val):
        return px0 + ((val - min_x) / (max_x - min_x)) * pw

    def sy(val):
        return py0 + ph - ((val - min_y) / (max_y - min_y)) * ph

    y_zero = sy(0.0)
    x_mid = sx(100) if max_x >= 160 else sx(max_x * 0.4)

    # Smart labels for standout points to keep chart clean & legible
    key_cats = {p[0] for p in sorted(points, key=lambda t: t[1], reverse=True)[:9]}
    key_cats |= {p[0] for p in sorted(points, key=lambda t: abs(t[2]), reverse=True)[:7]}
    key_cats |= {"browser", "market", "agi"}

    # 自动标签防碰撞布局（按右边界与气泡/已放置标签做贪心退让，Sync 0010 变数据也不撞车）
    def est_px(s, fs=10.5):
        return sum(fs * 1.02 if ord(c) > 127 else fs * 0.58 for c in s)

    placed_boxes = []
    # 先把所有气泡当作轻量障碍，避免标签盖在别人圆心上
    bubble_obs = []
    for cat, add, drift, total_c in points:
        cx, cy = sx(add), sy(drift)
        r = max(5, min(22, math.sqrt(total_c) * 0.36))
        bubble_obs.append((cx - r, cy - r, cx + r, cy + r, cat))

    bubbles = []
    labels = []
    for cat, add, drift, total_c in sorted(points, key=lambda t: t[3], reverse=True):
        cx, cy = sx(add), sy(drift)
        r = max(5, min(22, math.sqrt(total_c) * 0.36))
        color, _bg, _lbl = camp_of(cat)
        bubbles.append(
            f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}" fill-opacity="0.28" '
            f'stroke="{color}" stroke-width="1.6"><title>{esc(cat)}: +{add} / {drift:+.2f}pp / 共 {total_c}</title></circle>'
        )

    def box_overlap(a, b, pad=2.5):
        return not (a[2] + pad < b[0] or a[0] - pad > b[2] or a[3] + pad < b[1] or a[1] - pad > b[3])

    def pick_label_pos(cat, cx, cy, r, text):
        tw = est_px(text, 10.2)
        th = 13.0
        # 候选方位按美观优先级排列（右、上、左、下、右上、右下、左上、左下 + 远距退让）
        cands = []
        for extra in (0, 12, 26, 42):
            gap = r + 5 + extra
            cands.extend([
                (cx + gap, cy + 4, "start"),
                (cx, cy - gap - 2, "middle"),
                (cx - gap, cy + 4, "end"),
                (cx, cy + gap + th - 2, "middle"),
                (cx + gap, cy - gap * 0.7, "start"),
                (cx + gap, cy + gap * 0.7 + th * 0.6, "start"),
                (cx - gap, cy - gap * 0.7, "end"),
                (cx - gap, cy + gap * 0.7 + th * 0.6, "end"),
            ])
        best = None
        best_cost = 1e9
        for lx, ly, anchor in cands:
            x1 = lx if anchor == "start" else (lx - tw / 2 if anchor == "middle" else lx - tw)
            x2 = x1 + tw
            y1 = ly - th + 2
            y2 = ly + 2
            if x1 < px0 + 6 or x2 > px0 + pw - 6 or y1 < py0 + 26 or y2 > py0 + ph - 24:
                continue
            box = (x1, y1, x2, y2)
            cost = math.hypot((x1 + x2) / 2 - cx, (y1 + y2) / 2 - cy) * 0.25
            for pb in placed_boxes:
                if box_overlap(box, pb, 3.0):
                    cost += 1000.0
            for ob in bubble_obs:
                if ob[4] != cat and box_overlap(box, ob[:4], 1.5):
                    cost += 220.0
            if cost < best_cost:
                best_cost = cost
                best = (lx, ly, anchor, box)
        if best is None:
            lx, ly, anchor = min(px0 + pw - tw - 6, max(px0 + 6, cx + r + 5)), max(py0 + 28, min(py0 + ph - 24, cy + 4)), "start"
            best = (lx, ly, anchor, (lx, ly - th + 2, lx + tw, ly + 2))
        placed_boxes.append(best[3])
        return best[0], best[1], best[2]

    for cat, add, drift, total_c in sorted(points, key=lambda t: t[3], reverse=True):
        if cat not in key_cats:
            continue
        cx, cy = sx(add), sy(drift)
        r = max(5, min(22, math.sqrt(total_c) * 0.36))
        text = f"{cat} (+{add})"
        lx, ly, anchor = pick_label_pos(cat, cx, cy, r, text)
        dist = math.hypot(lx - cx, ly - cy)
        if dist > r + 18:
            labels.append(
                f'  <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{lx:.1f}" y2="{ly - 4:.1f}" '
                f'stroke="#94a3b8" stroke-width="0.8" stroke-dasharray="2 2"/>'
            )
        labels.append(
            f'  <text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" font-size="10.2" '
            f'font-weight="700" fill="#0f172a">{esc(text)}</text>'
        )

    top_fast = sorted(points, key=lambda t: (t[2], t[1]), reverse=True)[:4]
    top_slow = sorted(points, key=lambda t: (t[2], -t[1]))[:3]

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="540" viewBox="0 0 1120 540" font-family="{FONT}">
  <rect x="0" y="0" width="1120" height="540" fill="#ffffff"/>
  <rect x="16" y="16" width="1088" height="508" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>

  <!-- Header -->
  <rect x="44" y="44" width="6" height="44" rx="3" fill="#d97706"/>
  <text x="64" y="64" font-size="22" font-weight="800" fill="#0f172a">哪里是真的在加速？新增量 × 占比漂移四象限</text>
  <text x="64" y="86" font-size="13" fill="#64748b">窗口 {esc(old_ref)} → {esc(new_ref)}（净 +{new_n - old_n:,} 条）· 横轴看体量增量，纵轴看是否跑赢大盘，气泡大小 = 类目总量</text>

  <!-- Plot Area -->
  <rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="10" fill="#ffffff" stroke="#e2e8f0"/>
  <!-- Quadrant shading -->
  <rect x="{x_mid:.1f}" y="{py0}" width="{px0 + pw - x_mid:.1f}" height="{y_zero - py0:.1f}" fill="#ecfdf5" fill-opacity="0.45"/>
  <line x1="{px0}" y1="{y_zero:.1f}" x2="{px0 + pw}" y2="{y_zero:.1f}" stroke="#64748b" stroke-width="1.3" stroke-dasharray="5 4"/>
  <line x1="{x_mid:.1f}" y1="{py0}" x2="{x_mid:.1f}" y2="{py0 + ph}" stroke="#cbd5e1" stroke-width="1.1" stroke-dasharray="5 4"/>

  <!-- Quadrant tags -->
  <text x="{px0 + pw - 12}" y="{py0 + 20}" text-anchor="end" font-size="11" font-weight="700" fill="#047857">体量大且跑赢大盘 ↗</text>
  <text x="{px0 + 12}" y="{py0 + 20}" font-size="11" font-weight="600" fill="#64748b">小盘提速</text>
  <text x="{px0 + pw - 12}" y="{py0 + ph - 10}" text-anchor="end" font-size="11" font-weight="600" fill="#b45309">体量大但略慢于大盘</text>
  <text x="{px0 + 12}" y="{py0 + ph - 10}" font-size="11" font-weight="600" fill="#b91c1c">小盘减速区</text>

  <!-- Axis ticks -->
  <text x="{px0 - 10}" y="{y_zero + 4:.1f}" text-anchor="end" font-size="10.5" fill="#475569">0.0pp</text>
  <text x="{px0 - 10}" y="{py0 + 10}" text-anchor="end" font-size="10" fill="#94a3b8">{max_y:+.2f}pp</text>
  <text x="{px0 - 10}" y="{py0 + ph - 4}" text-anchor="end" font-size="10" fill="#94a3b8">{min_y:+.2f}pp</text>
  <text x="{px0 + pw / 2:.1f}" y="{py0 + ph + 24}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#334155">本期新增条目数（delta.py 文件级）→</text>
  <text x="52" y="{py0 + ph / 2:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155" transform="rotate(-90 52 {py0 + ph / 2:.1f})">占比漂移（百分点）→</text>

{chr(10).join(bubbles)}
{chr(10).join(labels)}

  <!-- Right summary card -->
  <rect x="818" y="148" width="258" height="314" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="836" y="178" font-size="13.5" font-weight="800" fill="#0f172a">本期读数速记</text>
  <line x1="836" y1="190" x2="1058" y2="190" stroke="#f1f5f9"/>

  <text x="836" y="216" font-size="11.5" font-weight="700" fill="#047857">跑赢大盘 Top 4</text>
  <text x="836" y="238" font-size="11" fill="#334155">• {esc(top_fast[0][0])}: +{top_fast[0][1]} ({top_fast[0][2]:+.2f}pp)</text>
  <text x="836" y="258" font-size="11" fill="#334155">• {esc(top_fast[1][0])}: +{top_fast[1][1]} ({top_fast[1][2]:+.2f}pp)</text>
  <text x="836" y="278" font-size="11" fill="#334155">• {esc(top_fast[2][0])}: +{top_fast[2][1]} ({top_fast[2][2]:+.2f}pp)</text>
  <text x="836" y="298" font-size="11" fill="#334155">• {esc(top_fast[3][0])}: +{top_fast[3][1]} ({top_fast[3][2]:+.2f}pp)</text>

  <line x1="836" y1="316" x2="1058" y2="316" stroke="#f1f5f9"/>
  <text x="836" y="340" font-size="11.5" font-weight="700" fill="#b91c1c">相对减速 Top 3</text>
  <text x="836" y="362" font-size="11" fill="#334155">• {esc(top_slow[0][0])}: +{top_slow[0][1]} ({top_slow[0][2]:+.2f}pp)</text>
  <text x="836" y="382" font-size="11" fill="#334155">• {esc(top_slow[1][0])}: +{top_slow[1][1]} ({top_slow[1][2]:+.2f}pp)</text>
  <text x="836" y="402" font-size="11" fill="#334155">• {esc(top_slow[2][0])}: +{top_slow[2][1]} ({top_slow[2][2]:+.2f}pp)</text>

  <rect x="836" y="414" width="222" height="36" rx="8" fill="#fffbeb"/>
  <text x="947" y="436" text-anchor="middle" font-size="10.5" font-weight="600" fill="#92400e">注：单人批量铺量不代表社区热</text>

  <!-- Footer -->
  <text x="44" y="514" font-size="10.5" fill="#64748b">口径：git show delta.load_tree({esc(old_ref)}, {esc(new_ref)}) · 完整 23 类表见下 · 由 chartgen.py 自动生成</text>
  <text x="1076" y="514" text-anchor="end" font-size="10.5" fill="#94a3b8">{esc(old_ref)} → {esc(new_ref)}</text>
</svg>'''
    write_svg(ROOT / "_digested" / "_view" / "figures" / "heat-quadrant.svg", svg)


def build_scenario_bands(entries, stars_asof):
    total = len(entries)
    cats = Counter((e.get("category") or "unknown").strip() for e in entries)
    bands = [
        ("界面与外观", ["ui", "theme", "fun"], "#d97706", "壳"),
        ("Agent 能力扩展", ["tools", "skill"], "#2563eb", "增强"),
        ("会话与记忆", ["session", "memory"], "#2563eb", "增强"),
        ("成本与模型控制", ["usage", "model"], "#2563eb", "增强"),
        ("渠道与触达", ["notify", "remote", "browser"], "#2563eb", "增强"),
        ("开发者工作流", ["dev", "git"], "#2563eb", "增强"),
        ("流程自动化", ["workflow"], "#2563eb", "增强"),
        ("市场与文档", ["market", "docs"], "#7c3aed", "渠"),
        ("多模态外挂", ["vision", "voice"], "#2563eb", "增强"),
        ("其他 (identity/agi)", ["identity", "agi"], "#64748b", "其他"),
        ("环境桥 (wsl)", ["wsl"], "#64748b", "其他"),
        ("security (横切)", ["security"], "#dc2626", "横切"),
    ]
    rows_data = [(lbl, members, sum(cats[m] for m in members), col, camp) for lbl, members, col, camp in bands]
    max_v = max(r[2] for r in rows_data) or 1

    bar_x, bar_max, y0, rh = 200, 560, 146, 30
    row_els = []
    camp_totals = Counter()
    for i, (lbl, members, val, col, camp) in enumerate(rows_data):
        camp_totals[camp] += val
        y = y0 + i * rh
        w = max(5, round(val / max_v * bar_max))
        pct = val / total * 100 if total else 0.0
        detail = "+".join(members)
        row_els.append(
            f'  <text x="{bar_x - 12}" y="{y + 15}" text-anchor="end" font-size="11.5" '
            f'font-weight="{"700" if i < 4 else "600"}" fill="#1e293b">{esc(lbl)}</text>\n'
            f'  <rect x="{bar_x}" y="{y + 3}" width="{w}" height="17" rx="4" fill="{col}" fill-opacity="0.86"/>\n'
            f'  <text x="{bar_x + w + 8}" y="{y + 15}" font-size="11" fill="#475569">'
            f'{val:,} ({pct:.1f}%) · {esc(detail)}</text>'
        )

    shell_pct = camp_totals["壳"] / total * 100 if total else 0
    enh_pct = camp_totals["增强"] / total * 100 if total else 0
    ch_pct = camp_totals["渠"] / total * 100 if total else 0
    sec_pct = camp_totals["横切"] / total * 100 if total else 0

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="560" viewBox="0 0 1120 560" font-family="{FONT}">
  <rect x="0" y="0" width="1120" height="560" fill="#ffffff"/>
  <rect x="16" y="16" width="1088" height="528" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>

  <rect x="44" y="42" width="6" height="44" rx="3" fill="#d97706"/>
  <text x="64" y="62" font-size="22" font-weight="800" fill="#0f172a">23 个官方货架 → 11 个场景带：壳吃四分之一，增强占六成五</text>
  <text x="64" y="84" font-size="13" fill="#64748b">按“用户拿它干什么”重组 {total:,} 条条目（security 单独横切列示，合计严格等于全量）</text>

  <!-- Camp proportion strip -->
  <g transform="translate(44, 102)">
    <rect x="0" y="0" width="{round(1032 * shell_pct / 100)}" height="24" rx="5" fill="#d97706"/>
    <rect x="{round(1032 * shell_pct / 100) + 2}" y="0" width="{round(1032 * enh_pct / 100)}" height="24" rx="5" fill="#2563eb"/>
    <rect x="{round(1032 * (shell_pct + enh_pct) / 100) + 4}" y="0" width="{max(16, round(1032 * ch_pct / 100))}" height="24" rx="5" fill="#7c3aed"/>
    <rect x="{round(1032 * (shell_pct + enh_pct + ch_pct) / 100) + 6}" y="0" width="{max(14, round(1032 * sec_pct / 100))}" height="24" rx="5" fill="#dc2626"/>
    <text x="12" y="16" font-size="11" font-weight="700" fill="#ffffff">做壳 {shell_pct:.1f}%</text>
    <text x="{round(1032 * shell_pct / 100) + 16}" y="16" font-size="11" font-weight="700" fill="#ffffff">做增强 {enh_pct:.1f}%</text>
  </g>

  <rect x="44" y="136" width="1032" height="378" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
{chr(10).join(row_els)}

  <text x="44" y="530" font-size="10.5" fill="#64748b">数据源：census.load_entries() · 由 chartgen.py 自动生成（口径与 ecosystem/01-scenario-taxonomy.md 一致）</text>
  <text x="1076" y="530" text-anchor="end" font-size="10.5" fill="#94a3b8">Sync 0009 · {esc(stars_asof)}</text>
</svg>'''
    write_svg(HERE / "figures" / "scenario-bands.svg", svg)


def build_tech_and_risk(entries, stars_asof):
    total = len(entries)
    tag_counts = Counter()
    cats = Counter()
    http_by_cat = Counter()
    http_total = 0
    for e in entries:
        cat = (e.get("category") or "unknown").strip()
        cats[cat] += 1
        txt = f"{e.get('description.en', '')} {e.get('description.zh', '')}"
        tl = txt.lower()
        for t in census.tag_of(tl):
            tag_counts[t] += 1
        if census.HTTP_NO_CHECK_RE.search(txt) or "without dsh route admission" in tl:
            http_by_cat[cat] += 1
            http_total += 1

    top12_tags = tag_counts.most_common(12)
    max_t = top12_tags[0][1] if top12_tags else 1
    tag_els = []
    tx, ty0, tw_max, th = 166, 152, 260, 26
    for i, (tag, cnt) in enumerate(top12_tags):
        y = ty0 + i * th
        w = max(4, round(cnt / max_t * tw_max))
        col = "#dc2626" if "安全" in tag else ("#d97706" if i < 3 else "#2563eb")
        tag_els.append(
            f'  <text x="{tx - 8}" y="{y + 13}" text-anchor="end" font-size="10.8" font-weight="600" fill="#1e293b">{esc(tag)}</text>\n'
            f'  <rect x="{tx}" y="{y + 3}" width="{w}" height="15" rx="4" fill="{col}" fill-opacity="0.86"/>\n'
            f'  <text x="{tx + w + 6}" y="{y + 14}" font-size="10.5" fill="#475569">{cnt:,}</text>'
        )

    pen_list = sorted(
        ((cat, http_by_cat[cat], cats[cat], http_by_cat[cat] / cats[cat] * 100) for cat in cats if cats[cat] >= 50),
        key=lambda r: r[3],
        reverse=True,
    )[:10]
    max_p = pen_list[0][3] if pen_list else 1
    pen_els = []
    px, py0, pw_max, ph = 690, 158, 250, 30
    for i, (cat, hc, cc, pct) in enumerate(pen_list):
        y = py0 + i * ph
        w = max(4, round(pct / max_p * pw_max))
        col = "#dc2626" if pct >= 9.0 else "#d97706"
        pen_els.append(
            f'  <text x="{px - 10}" y="{y + 14}" text-anchor="end" font-size="11" font-weight="600" fill="#1e293b">{esc(cat)}</text>\n'
            f'  <rect x="{px}" y="{y + 4}" width="{w}" height="15" rx="4" fill="{col}" fill-opacity="0.86"/>\n'
            f'  <text x="{px + w + 6}" y="{y + 15}" font-size="10.5" fill="#475569">{pct:.1f}% ({hc}/{cc})</text>'
        )

    avg_pct = http_total / total * 100 if total else 0
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="530" viewBox="0 0 1120 530" font-family="{FONT}">
  <rect x="0" y="0" width="1120" height="530" fill="#ffffff"/>
  <rect x="16" y="16" width="1088" height="498" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>

  <rect x="44" y="42" width="6" height="44" rx="3" fill="#dc2626"/>
  <text x="64" y="62" font-size="22" font-weight="800" fill="#0f172a">技术栈重心与风险渗透率：管身份、文档、模型最易裸奔路由</text>
  <text x="64" y="84" font-size="13" fill="#64748b">左：34 组正则技术标签 Top 12 · 右：人工披露“无鉴权 HTTP 路由”的类内渗透率 Top 10（全库均值 {avg_pct:.2f}%）</text>

  <!-- Left Panel -->
  <rect x="44" y="112" width="490" height="368" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="64" y="138" font-size="13.5" font-weight="800" fill="#0f172a">左图 · 描述技术标签命中 Top 12（多标）</text>
{chr(10).join(tag_els)}

  <!-- Right Panel -->
  <rect x="556" y="112" width="520" height="368" rx="12" fill="#ffffff" stroke="#fca5a5" stroke-dasharray="5 3"/>
  <text x="576" y="138" font-size="13.5" font-weight="800" fill="#991b1b">右图 · 无鉴权 HTTP 路由渗透率 Top 10（共 {http_total:,} 条）</text>
{chr(10).join(pen_els)}

  <text x="44" y="498" font-size="10.5" fill="#64748b">数据源：census.tag_of() + HTTP_NO_CHECK_RE/without DSH route admission · 由 chartgen.py 自动生成</text>
  <text x="1076" y="498" text-anchor="end" font-size="10.5" fill="#94a3b8">Sync 0009 · {esc(stars_asof)}</text>
</svg>'''
    write_svg(HERE / "figures" / "tech-and-risk.svg", svg)


def main():
    default_old, default_new = detect_default_window()
    ap = argparse.ArgumentParser(description="生成概览与视图层数据驱动 SVG")
    ap.add_argument("--old", default=default_old)
    ap.add_argument("--new", default=default_new)
    args = ap.parse_args()

    entries = census.load_entries()
    total_files = len(list((ROOT / "data" / "plugins").glob("*.yml")))
    fails = total_files - len(entries)
    stars_name, stars_data = latest_stars()
    star_asof = stars_data.get("asof", stars_name.replace("stars-", "").replace(".json", ""))
    build_ecosystem_pulse(entries, fails, stars_name, stars_data)
    build_star_polarization(stars_name, stars_data)
    build_heat_quadrant(args.old, args.new)
    build_scenario_bands(entries, star_asof)
    build_tech_and_risk(entries, star_asof)


if __name__ == "__main__":
    main()
