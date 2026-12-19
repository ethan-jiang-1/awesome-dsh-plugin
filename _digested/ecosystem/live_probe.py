#!/usr/bin/env python3
"""live_probe.py:给卡片/锚抓一次带日期的实时指标快照。

覆盖:
  - 全部 `_digested/view_*/*/[0-9]*.md` 卡片的仓库;
  - `data/stars.json` 里星标最高的若干仓库;
  - `data/downloads.json` 里下载最高的若干仓库。

口径:
  - 仓库:GitHub REST `repos/{owner}/{repo}`(gh CLI 鉴权),星标/archived/pushed_at;
  - 下载:npm `downloads/point/last-month/{pkg}`(无鉴权);
    包名优先级:
      1) 卡片 frontmatter 显式 `npm:`(`none` 表示明确不绑单包,如多子包发行版);
      2) `raw-name-cache.json`(仅单条目仓直接采用;多子包 monorepo 需显式匹配子路径或跳过);
      3) 回源 `package.json`(支持 `#subpath` 与 `/tree/...`、跳过 `private: true` 根包,
         并经 npmjs registry 核验归属以防 `openbot`/`nod` 类撞名污染);
  - 日期护栏:默认禁止 `--asof` 早于当前 UTC 日期(杜绝倒填日期导致 `pushed_at > asof`);
  - 单仓/单包失败只记入 coverage.errors,不写 0,不中断整轮;
    404 的 npm 包记入 coverage.unpublished(未发布 ≠ 异常)。

用法:
  python3 _digested/ecosystem/live_probe.py --asof 2026-12-19
  python3 _digested/ecosystem/live_probe.py --asof 2026-12-19 --max-repos 180 --max-pkgs 180
"""
import argparse
import base64
import importlib.util
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SNAP_DIR = Path(__file__).resolve().parent / "_snapshots"
CARD_GLOB = "_digested/view_*/*/[0-9]*.md"

_spec = importlib.util.spec_from_file_location(
    "delta", Path(__file__).resolve().parent / "delta.py")
delta = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(delta)

_spec_cm = importlib.util.spec_from_file_location(
    "cardmeta", Path(__file__).resolve().parent / "cardmeta.py")
cardmeta = importlib.util.module_from_spec(_spec_cm)
_spec_cm.loader.exec_module(cardmeta)


def card_info(path):
    """返回 (repo_key, explicit_npm_or_None_sentinel, has_explicit_npm, card_url_hint)。"""
    text = path.read_text(encoding="utf-8")
    meta = cardmeta.parse_frontmatter(text)
    raw_repo = meta.get("repo", "")
    repo = delta.repo_key(raw_repo) if raw_repo else None
    if not repo:
        for line in text.splitlines():
            if line.startswith("| 条目") or line.startswith("| 官方条目"):
                m = re.search(r"`([^`]+/[^`]+)`", line)
                if m:
                    raw_repo = m.group(1)
                    repo = delta.repo_key(raw_repo)
                    break
    has_npm = "npm" in meta and bool(meta["npm"].strip())
    explicit_npm = None
    if has_npm:
        val = meta["npm"].strip()
        explicit_npm = None if val.lower() in {"none", "-", "—", "null"} else val
    return repo, explicit_npm, has_npm, raw_repo


def repo_from_card(path):
    return card_info(path)[0]


def load_index():
    """返回 (entries, repo->npm, repo->urls, stars_top, downloads_top)。

    注意:如果一个仓库在 `data/plugins/` 里有多个不同子路径条目(monorepo),
    不把某一个字母序子包的 npm 名错误地挂到整仓 repo_npm 上。
    """
    cache_path = SNAP_DIR / "raw-name-cache.json"
    name_cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    entries = []
    for p in sorted((ROOT / "data" / "plugins").glob("*.yml")):
        d = delta.census.parse_yml(p)
        if d and d.get("url"):
            d["repo"] = delta.repo_key(d["url"])
            entries.append(d)

    repo_urls = {}
    url_npm = {}
    for e in entries:
        if e["repo"]:
            repo_urls.setdefault(e["repo"], []).append(e["url"])
        npm = name_cache.get(e["url"])
        if npm:
            url_npm[e["url"]] = npm

    repo_npm = {}
    for repo, urls in repo_urls.items():
        # 仅当单条目仓或所有条目都指向同一 npm 包时,才归因到 repo 级
        pkgs = {url_npm[u] for u in urls if u in url_npm}
        if len(urls) == 1 and len(pkgs) == 1:
            repo_npm[repo] = next(iter(pkgs))
        elif len(pkgs) == 1 and all(not ("/tree/" in u or "#" in u) for u in urls):
            repo_npm[repo] = next(iter(pkgs))

    def top_from(path, n):
        try:
            data = json.loads(path.read_text())
        except OSError:
            return []
        rows = []
        for url, meta in data.items():
            if not isinstance(meta, dict):
                continue
            repo = delta.repo_key(url)
            if not repo:
                continue
            val = meta.get("stars") if "stars" in meta else meta.get("downloads")
            if val:
                rows.append((repo, val))
        rows.sort(key=lambda kv: -kv[1])
        seen, out = set(), []
        for repo, _val in rows:
            if repo in seen:
                continue
            seen.add(repo)
            out.append(repo)
            if len(out) >= n:
                break
        return out

    return (entries, repo_npm, repo_urls,
            top_from(ROOT / "data" / "stars.json", 80),
            top_from(ROOT / "data" / "downloads.json", 40))


def _npm_registry_owner_matches(pkg, repo):
    """核验 npm 包是否真的归属该 GitHub repo/owner,防 openbot/nod 撞名。"""
    owner = repo.split("/")[0].lower()
    if pkg.lower().startswith(f"@{owner}/"):
        return True
    url = "https://registry.npmjs.org/" + urllib.parse.quote(pkg, safe="")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "dsh-digest-live-probe"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            meta = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return True  # 未发布包交由后续 npm_json 记为 unpublished
        return "dsh" in pkg.lower()
    except Exception:  # noqa: BLE001
        return "dsh" in pkg.lower()

    rep = meta.get("repository")
    if isinstance(rep, str):
        rep_url = rep
    elif isinstance(rep, dict):
        rep_url = rep.get("url") or ""
    else:
        rep_url = ""
    m = re.search(r"github\.com[/:]([^/\s#?]+)/([^/\s#?]+)", rep_url, re.I)
    if m:
        reg_owner = m.group(1).lower()
        return reg_owner == owner
    # registry 没写 repository 时,仅当包名包含 dsh 才放行(避免 nod/openbot 等通用词撞名)
    return "dsh" in pkg.lower()


def _subpath_from_url(url):
    s = str(url or "")
    if "#" in s:
        return s.split("#", 1)[1].strip("/")
    m = re.search(r"/tree/[^/]+/(.+)$", s)
    return m.group(1).strip("/") if m else ""


def resolve_pkg(repo, urls, verify_owner=True):
    """从 package.json 回源 npm 名。跳过 private: true,支持 # 与 /tree/ 子路径并核验归属。"""
    paths = []
    for url in urls:
        sp = _subpath_from_url(url)
        if sp:
            paths.append(sp + "/package.json")
    # 仅在没有多子路径或子路径均无结果时回退根 package.json
    if len(paths) <= 1:
        paths.append("package.json")
    seen = set()
    for path in paths:
        if path in seen:
            continue
        seen.add(path)
        data, _ = gh_json(f"repos/{repo}/contents/{urllib.parse.quote(path, safe='/')}")
        if not data or not data.get("content"):
            continue
        try:
            payload = json.loads(base64.b64decode(data["content"]).decode("utf-8"))
        except Exception:  # noqa: BLE001 - 包清单坏掉就换下一个候选
            continue
        if payload.get("private") is True:
            continue
        name = payload.get("name")
        if isinstance(name, str) and name.strip():
            cand = name.strip()
            if verify_owner and not _npm_registry_owner_matches(cand, repo):
                continue
            return cand
    return None


def gh_json(path, retries=2):
    last = ""
    for attempt in range(retries + 1):
        proc = subprocess.run(
            ["gh", "api", path],
            cwd=ROOT, capture_output=True, text=True, timeout=60,
        )
        if proc.returncode == 0:
            try:
                return json.loads(proc.stdout), None
            except json.JSONDecodeError as exc:
                last = f"JSONDecodeError: {exc}"
        else:
            last = (proc.stderr or proc.stdout or "").strip()[:300]
        if attempt < retries:
            time.sleep(1.5 * (attempt + 1))
    return None, last


def npm_json(pkg):
    url = ("https://api.npmjs.org/downloads/point/last-month/"
           + urllib.parse.quote(pkg, safe=""))
    try:
        with urllib.request.urlopen(url, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8")), None
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None, "unpublished"
        return None, f"HTTPError: HTTP Error {exc.code}: {exc.reason}"
    except Exception as exc:  # noqa: BLE001 - 单包失败必须继续
        return None, f"{type(exc).__name__}: {exc}"


def validate_asof_not_backdated(asof, allow_backdate=False):
    today_utc = datetime.now(timezone.utc).date().isoformat()
    if not allow_backdate and asof < today_utc:
        raise ValueError(
            f"--asof {asof} 早于当前 UTC 日期 {today_utc},会造成 pushed_at 晚于 asof 的时间倒挂;"
            "请使用当日日期(或显式传 --allow-backdate)"
        )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--asof", default=datetime.now(timezone.utc).date().isoformat())
    ap.add_argument("--out", default=None)
    ap.add_argument("--max-repos", type=int, default=200)
    ap.add_argument("--max-pkgs", type=int, default=200)
    ap.add_argument("--skip-npm", action="store_true")
    ap.add_argument("--no-resolve", action="store_true",
                    help="不从 package.json 回源 npm 名(省配额)")
    ap.add_argument("--allow-backdate", action="store_true",
                    help="允许 --asof 早于当前 UTC 日期(默认禁止)")
    args = ap.parse_args()

    try:
        validate_asof_not_backdated(args.asof, allow_backdate=args.allow_backdate)
    except ValueError as exc:
        print(f"✗ {exc}", file=sys.stderr)
        return 2

    entries, repo_npm, repo_urls, stars_top, downloads_top = load_index()
    cards = []
    card_explicit_npm = {}   # repo -> pkg or None (when frontmatter sets npm:)
    card_subpaths = {}       # repo -> [raw_repo_hint]
    for p in sorted(ROOT.glob(CARD_GLOB)):
        repo, exp_npm, has_npm, raw_hint = card_info(p)
        if not repo:
            continue
        cards.append(repo)
        if has_npm:
            card_explicit_npm[repo] = exp_npm
        if "#" in raw_hint or "/tree/" in raw_hint:
            card_subpaths.setdefault(repo, []).append(raw_hint)

    # 卡片 frontmatter 显式 npm: 具有最高优先级
    for repo, exp_npm in card_explicit_npm.items():
        if exp_npm is None:
            repo_npm.pop(repo, None)
        else:
            repo_npm[repo] = exp_npm

    repos = []
    seen = set()
    for repo in cards + stars_top + downloads_top:
        if repo and repo not in seen:
            seen.add(repo)
            repos.append(repo)
    repos = repos[: args.max_repos]

    errors = []
    repo_rows = {}
    for i, repo in enumerate(repos, 1):
        data, err = gh_json(f"repos/{repo}")
        if data is None:
            errors.append({"kind": "repo", "id": repo, "error": err})
            continue
        repo_rows[repo] = {
            "full_name": data.get("full_name"),
            "stars": data.get("stargazers_count"),
            "pushed_at": data.get("pushed_at"),
            "archived": data.get("archived"),
            "default_branch": data.get("default_branch"),
            "html_url": data.get("html_url"),
        }
        if i % 20 == 0:
            print(f"  repo {i}/{len(repos)} ...", file=sys.stderr)

    pkgs = []
    if not args.skip_npm:
        if not args.no_resolve:
            for repo in cards:
                if repo in card_explicit_npm:
                    continue
                if repo in repo_npm:
                    continue
                urls_for_repo = card_subpaths.get(repo) or repo_urls.get(repo, [])
                # 多子包 monorepo 未显式指定 npm: 时不乱猜单包
                if len(urls_for_repo) > 1:
                    continue
                pkg = resolve_pkg(repo, urls_for_repo)
                if pkg:
                    repo_npm[repo] = pkg
        seen_pkg = set()
        for repo in repos:
            pkg = repo_npm.get(repo)
            if pkg and pkg not in seen_pkg:
                seen_pkg.add(pkg)
                pkgs.append(pkg)
        pkgs = pkgs[: args.max_pkgs]

    pkg_rows = {}
    unpublished = []
    for i, pkg in enumerate(pkgs, 1):
        data, err = npm_json(pkg)
        if data is None:
            if err == "unpublished":
                unpublished.append(pkg)
            else:
                errors.append({"kind": "npm", "id": pkg, "error": err})
            continue
        pkg_rows[pkg] = {
            "downloads": data.get("downloads"),
            "start": data.get("start"),
            "end": data.get("end"),
        }
        if i % 20 == 0:
            print(f"  npm {i}/{len(pkgs)} ...", file=sys.stderr)

    out = Path(args.out) if args.out else SNAP_DIR / f"live-{args.asof}.json"
    payload = {
        "asof": args.asof,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "method": ("gh api repos/{repo}; api.npmjs.org downloads/point/last-month/{pkg}; "
                   "repo set = cards + top80 stars sidecar + top40 downloads sidecar; "
                   "skips private:true and validates npm repository ownership"),
        "repos": repo_rows,
        "packages": pkg_rows,
        "repo_packages": {repo: repo_npm[repo] for repo in repos if repo in repo_npm},
        "coverage": {
            "repos": f"{len(repo_rows)}/{len(repos)}",
            "packages": f"{len(pkg_rows)}/{len(pkgs)}",
            "unpublished": unpublished,
            "errors": errors,
        },
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(out.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(out)
    print(f"wrote {out}  repos {len(repo_rows)}/{len(repos)}  "
          f"packages {len(pkg_rows)}/{len(pkgs)}  errors {len(errors)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
