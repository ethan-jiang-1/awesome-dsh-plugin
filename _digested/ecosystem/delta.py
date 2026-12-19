#!/usr/bin/env python3
"""delta.py:两期名单对比,产出 `_view/` 呈现层的原料。

与 census.py(全量普查,档案层)互补:delta 只回答「两期之间发生了什么」,
输出三节——① 冒出来的(新 owner/新苗子)、② 哪里热闹(类目热度变化,含原地改类)、
③ 锚候选(热闹领域的头部条目与 ③b 模仿信号增减)。全部数字可由本脚本复现。

用法:python3 _digested/ecosystem/delta.py <old-ref> <new-ref>
    例:python3 _digested/ecosystem/delta.py 9dd2d8e54 edb224dca
依赖:仅标准库;条目解析复用 census.parse_yml。
"""
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "census", Path(__file__).resolve().parent / "census.py")
census = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(census)

ROOT = Path(__file__).resolve().parents[2]
# 热度锚的最低门槛:类目本期新增少于这个数不认为是「热闹」。
HEAT_NEW_MIN = 40

# ③b 的锚清单:token -> 锚自身仓库(owner/repo,小写)。
# 自排除必须按仓库身份精确匹配;不能用「URL 里含 token」,否则
# `dsh-hindsight-*` / `dsh-openviking-*` 这类同名衍生会被误当成锚自身。
ANCHORS = {
    "hindsight": "vectorize-io/hindsight",
    "openviking": "volcengine/openviking",
    "ouroboros": "q00/ouroboros",
    "mirage": "strukto-ai/mirage",
    "modlens": "liustack/modlens",
    "better-sidebar": "omdsh-dev/dsh-better-sidebar",
    "tongflow": "tong-io/tongflow",
    "engramory": "tinqiao-oss/engramory",
    "misakanet": "ikalus1988/misakanet",
    "mnemon": "omdsh-dev/dsh-mnemon",
    "memento": "perrylink/dsh-memento",
    "agent-teams": "nanmicoder/dsh-agent-teams",
    "dsh-tui": "ccch1mneyyy/dsh-tui",
    "billion-context": "ranxianglei/billion-context",
    "treg": "superdesigndev/treg",
    "genui": "omdsh-dev/dsh-genui",
    "superagent": "deepseek-ai/dsh-superagent-prototype",
    "dsh-market": "dsh-market/dsh-market",
    "dsh-im": "xmanrui/dsh-im",
    "dsh-browser": "omdsh-dev/dsh-browser",
    "dsh-context": "bowenliang123/dsh-context",
    "ds-bot": "fei-craft/ds-bot",
}

# 对存在连字符/下划线写法的 token 使用统一正则,避免 grep 与 delta 出现双口径;
# dsh-im 用负向前瞻排除 dsh-image* 误报。
TOKEN_PATTERNS = {
    "superagent": re.compile(r"super[-_]?agent", re.I),
    "dsh-im": re.compile(r"dsh-im(?![a-z])", re.I),
}


def repo_key(url):
    """把 GitHub URL 或裸 owner/repo 归一成 owner/repo(小写)。

    剥掉 #sub、/tree/... 与 .git;非 GitHub URL 返回 None。
    """
    s = str(url or "").strip()
    m = re.search(r"github\.com[/:]([^/\s#?]+)/([^/\s#?]+)", s, re.I)
    if m:
        owner, repo = m.group(1), m.group(2)
    elif "://" not in s:
        bare = s.split("#", 1)[0].split("/tree/", 1)[0].strip("/")
        parts = [p for p in bare.split("/") if p]
        if len(parts) < 2:
            return None
        owner, repo = parts[0], parts[1]
    else:
        return None
    repo = re.sub(r"\.git$", "", repo, flags=re.I)
    return f"{owner}/{repo}".lower()


def load_tree(ref):
    """把某个 ref 的 data/plugins 解到临时目录并解析(退出即清理,与工作区无关)。"""
    entries = []
    with tempfile.TemporaryDirectory(prefix="delta_") as tmp_s:
        tmp = Path(tmp_s)
        tar_path = tmp / "a.tar"
        with open(tar_path, "wb") as fh:
            subprocess.run(
                ["git", "-C", str(ROOT), "archive", ref, "data/plugins"],
                stdout=fh, check=True,
            )
        subprocess.run(["tar", "-xf", str(tar_path), "-C", str(tmp)], check=True)
        for p in sorted((tmp / "data" / "plugins").glob("*.yml")):
            d = census.parse_yml(p)
            if d and d.get("url"):
                d["file"] = p.name
                rk = repo_key(d.get("url"))
                d["repo"] = rk
                # 与 census.py 统一 owner 小写口径
                d["owner"] = (rk.split("/")[0] if rk else p.name.split("__")[0].lower())
                entries.append(d)
    return entries


def cat_stats(entries, label):
    by = defaultdict(list)
    for e in entries:
        by[e.get("category", "?")].append(e)
    owners = {c: len({e["owner"] for e in es}) for c, es in by.items()}
    single = {c: sum(1 for _, n in Counter(e["owner"] for e in es).items() if n == 1)
              for c, es in by.items()}
    print(f"\n── 类目热度({label},共 {len(entries)} 条)──")
    print(f"{'类目':<10}{'条目':>6}{'占比':>8}{'owners':>8}{'单件占比':>9}")
    for c, es in sorted(by.items(), key=lambda kv: -len(kv[1])):
        print(f"{c:<10}{len(es):>6}{len(es)*100/len(entries):>7.1f}%{owners[c]:>8}"
              f"{single[c]*100/max(owners[c],1):>8.0f}%")
    return by


def _token_match(token, text):
    pat = TOKEN_PATTERNS.get(token)
    if pat is not None:
        return bool(pat.search(text))
    return token in text.lower()


def classify_hits(entries, token, anchor_repo):
    """按仓库身份把命中分成 self / name / mention 三层。

    - self:仓库 == 锚自身(monorepo 的多个子条目都算 self);
    - name:第三方仓库名里带 token(多为 fork / 同名衍生,是最强的候选);
    - mention:只有 name 字段或描述里提到 token。

    注意:这三层只是**候选**,不是采纳。最终采纳数由卡片逐条判定。
    """
    token = token.lower()
    anchor_repo = (anchor_repo or "").lower()
    tiers = {"self": [], "name": [], "mention": []}
    for e in entries:
        text = " ".join([
            str(e.get("name", "")),
            str(e.get("description.en") or ""),
            str(e.get("description.zh") or ""),
        ])
        if not _token_match(token, text):
            continue
        repo = e.get("repo") or repo_key(e.get("url"))
        if repo == anchor_repo:
            tiers["self"].append(e)
        elif repo and _token_match(token, repo.split("/")[-1]):
            tiers["name"].append(e)
        else:
            tiers["mention"].append(e)
    return tiers


def emerging_new_owners(old_entries, added_entries):
    """先排除老作者再统计本期全新 owner(修复旧版 most_common(40) 先截断漏算)。

    返回 (emerging_ge2_sorted, total_new_owners_count)。
    """
    old_owners = {e["owner"].lower() for e in old_entries}
    new_only = Counter(
        e["owner"].lower() for e in added_entries
        if e["owner"].lower() not in old_owners
    )
    ge2 = sorted(
        [(o, n) for o, n in new_only.items() if n >= 2],
        key=lambda kv: (-kv[1], kv[0]),
    )
    return ge2, len(new_only)


def imitation_signals(entries, anchors=None, old_entries=None):
    """③b 模仿信号:按精确仓库身份排除锚自身,再分同名/描述两层输出候选及本期增减。"""
    anchors = anchors or ANCHORS
    print("\n── ③b 模仿信号(按仓库身份排除锚自身;候选分层,采纳以卡内判定为准)──")
    if old_entries is not None:
        print(f"  {'token':<16}{'锚自身':>6}{'同名(Δ)':>12}{'描述(Δ)':>12}{'第三方总(Δ)':>14}")
    else:
        print(f"  {'token':<16}{'锚自身':>6}{'同名候选':>9}{'描述候选':>9}{'第三方候选':>10}")
    for token, anchor_repo in anchors.items():
        tiers = classify_hits(entries, token, anchor_repo)
        self_n, name_n, mention_n = len(tiers["self"]), len(tiers["name"]), len(tiers["mention"])
        tot_n = name_n + mention_n
        if old_entries is not None:
            ot = classify_hits(old_entries, token, anchor_repo)
            dn = name_n - len(ot["name"])
            dm = mention_n - len(ot["mention"])
            dt = tot_n - (len(ot["name"]) + len(ot["mention"]))
            print(
                f"  {token:<16}{self_n:>6}"
                f"{f'{name_n}({dn:+d})':>12}"
                f"{f'{mention_n}({dm:+d})':>12}"
                f"{f'{tot_n}({dt:+d})':>14}"
            )
            old_name_files = {e.get("file", e.get("url")) for e in ot["name"]}
            old_ment_files = {e.get("file", e.get("url")) for e in ot["mention"]}
            new_name_rows = [e for e in tiers["name"] if e.get("file", e.get("url")) not in old_name_files]
            new_ment_rows = [e for e in tiers["mention"] if e.get("file", e.get("url")) not in old_ment_files]
            for label, rows in (("本期新增同名", new_name_rows), ("本期新增描述", new_ment_rows)):
                for e in rows[:8]:
                    print(f"      {label}  {e.get('name', e.get('file'))}  [{e.get('category')}]")
                if len(rows) > 8:
                    print(f"      {label}  …其余 {len(rows) - 8} 条省略")
        else:
            print(f"  {token:<16}{self_n:>6}{name_n:>9}{mention_n:>9}{tot_n:>10}")
            for label, rows in (("同名", tiers["name"]), ("描述", tiers["mention"])):
                for e in rows[:3]:
                    print(f"      {label}  {e.get('name', e.get('file'))}  [{e.get('category')}]")
    print("  注:同名/描述命中是候选;是否算采纳以卡内逐条判定为准"
          "(如 auto-memory、message-edit 都有同名无关条目)。")


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    old_ref, new_ref = sys.argv[1], sys.argv[2]
    old = load_tree(old_ref)
    new = load_tree(new_ref)
    old_repos = {e["repo"] for e in old if e.get("repo")}
    new_repos = {e["repo"] for e in new if e.get("repo")}
    print(f"# delta:{old_ref}({len(old)} 条 / {len(old_repos)} 仓)→ "
          f"{new_ref}({len(new)} 条 / {len(new_repos)} 仓)"
          f",净 {len(new) - len(old):+d} 条({len(new_repos) - len(old_repos):+d} 仓)")

    old_by_file = {e["file"]: e for e in old}
    new_by_file = {e["file"]: e for e in new}
    added = [e for e in new if e["file"] not in old_by_file]
    removed = [e for e in old if e["file"] not in new_by_file]
    recat_in = Counter()
    recat_out = Counter()
    recat_count = 0
    for f, ne in new_by_file.items():
        oe = old_by_file.get(f)
        if oe and oe.get("category") != ne.get("category"):
            recat_count += 1
            recat_out[oe.get("category", "?")] += 1
            recat_in[ne.get("category", "?")] += 1
    print(f"新增 {len(added)} / 删除 {len(removed)} / 净 {len(new) - len(old):+d} / 原地改类 {recat_count}"
          f"(文件级口径;git 会把少数同名仓换 owner 的条目显示为改名,故与 diff 的 A/D 数略有差)")

    new_by = cat_stats(new, "本期")
    old_by = cat_stats(old, "上期")

    print("\n── ② 热度变化(严格按本期新增降序)──")
    print(f"{'类目':<10}{'上期':>6}{'本期':>6}{'新增':>6}{'删除':>6}{'改类净':>7}{'占比漂移':>9}")
    heat = []
    for c in sorted(set(new_by) | set(old_by)):
        es = new_by.get(c, [])
        oes = old_by.get(c, [])
        a = sum(1 for e in added if e.get("category") == c)
        d = sum(1 for e in removed if e.get("category") == c)
        rc = recat_in[c] - recat_out[c]
        shift = len(es) * 100 / max(len(new), 1) - len(oes) * 100 / max(len(old), 1)
        heat.append((c, len(oes), len(es), a, d, rc, shift))
    heat.sort(key=lambda row: (-row[3], -row[2], row[0]))
    for c, old_n, new_n, a, d, rc, shift in heat:
        mark = " ←热闹" if a >= HEAT_NEW_MIN else ""
        rc_str = f"{rc:+d}" if rc else "0"
        print(f"{c:<10}{old_n:>6}{new_n:>6}{a:>6}{d:>6}{rc_str:>7}{shift:>+8.1f}pp{mark}")

    print("\n── ① 新 owner(本期新增条目 ≥2 的全新作者,全量排除老作者后统计)──")
    emerging, total_new_owners = emerging_new_owners(old, added)
    for o, n in emerging[:20]:
        cats = Counter(e.get("category") for e in added if e["owner"] == o).most_common(3)
        print(f"  {o:<28}{n:>3} 条  主要:{', '.join(f'{c}×{k}' for c, k in cats)}")
    print(f"  (共 {len(emerging)} 个新 owner 达到 ≥2 条;单条新 owner {total_new_owners - len(emerging)} 个;"
          f"全部新 owner {total_new_owners} 个)")

    print("\n── ③ 锚候选(热闹类目的头部条目,按 stars 边车 join;⚠ 边车是历史采样)──")
    try:
        stars = json.loads((ROOT / "data" / "stars.json").read_text())
    except OSError:
        stars = {}
    star_of = {u: v.get("stars") for u, v in stars.items() if isinstance(v, dict)}
    for c, _old_n, total, a, _d, _rc, _shift in heat:
        if a < HEAT_NEW_MIN:
            continue
        es = [e for e in new_by[c] if star_of.get(e.get("url"))]
        es.sort(key=lambda e: -(star_of[e["url"]] or 0))
        new_es = [e for e in es if e["file"] not in old_by_file]
        print(f"\n  [{c}] 本期 {total} 条(新增 {a}):")
        print("    存量头部:")
        for e in es[:5]:
            print(f"      {star_of[e['url']]:>7}  {e.get('name', e['file'])}")
        print("    新增头部(本期冒出来的):")
        for e in new_es[:5]:
            print(f"      {star_of[e['url']]:>7}  {e.get('name', e['file'])}")

    imitation_signals(new, old_entries=old)

    print("\n── ①b 标签增长(34 组,按命中增量)──")
    old_tags = Counter(t for e in old for t in census.tag_of(
        (e.get("description.en", "") + " " + e.get("description.zh", "")).lower()))
    new_tags = Counter(t for e in new for t in census.tag_of(
        (e.get("description.en", "") + " " + e.get("description.zh", "")).lower()))
    for t, n in (new_tags - old_tags).most_common(15):
        print(f"  {t:<12}{old_tags.get(t, 0):>5} → {new_tags[t]:>5}(+{n})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
