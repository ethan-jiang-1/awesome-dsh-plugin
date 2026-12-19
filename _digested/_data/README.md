# `_data` — 卡片元数据与健康表(生成物)

这个目录是 `_digested` 卡片元数据的**单一数据源**。不要手改;改源后重跑:

```sh
# 1) 卡片 frontmatter 是元数据源;先在卡里改 kind/repo/commit/evidence/status/asof(+ 可选 npm)
python3 _digested/ecosystem/cardmeta.py --check
# 2) 抓实时快照(需要 gh auth;单源 api.npmjs.org 无鉴权;默认禁止 --asof 早于当前 UTC 日期)
python3 _digested/ecosystem/live_probe.py --asof 2026-12-19
# 3) 汇总成 cards.json / summary.json / health.md
python3 _digested/ecosystem/view_data.py
```

| 文件 | 内容 | 谁在用 |
|------|------|--------|
| `cards.json` | 全部已立卡(**共 9 册 74 张,71 ★★★ + 3 ★★**,实时总数以 `summary.json` 为准)的 frontmatter + 实时 stars/pushed_at/downloads/flags | 领域册、选型矩阵、SVG 生成器(`_view/svggen.py`) |
| `summary.json` | 域/状态/证据级计数 + 最新 `live-*.json` 覆盖率(**136/137 仓、57/71 已发布包**,74 卡全覆盖零缺失) | `_view`、`00-index.md`、`verify.mjs`、`check-alignment.mjs` 计数核对 |
| `health.md` | 人读健康表:stars / pushed_at / 下载(单源 npmjs)/ flags | 读者选型、每轮复核 |

口径(0009 基线 `edb224dca`,名单分母 **16,390 条**,2026-12-19):

- `stars` / `downloads` 来自 `_snapshots/live-*.json` 中最新一份(当前 [`live-2026-12-19.json`](../ecosystem/_snapshots/live-2026-12-19.json),`view_data.py` 自动选取,可用 `--snap` 显式覆盖);`—` = 快照未覆盖或 npm 未发布,**不是 0**。
- **frontmatter `npm:` 覆写**:`live_probe.py` 与 `view_data.py` 均优先读取卡片 frontmatter 的可选 `npm:` 字段(`npm: none` 表示明确不绑单一 npm 包,如多子包发行版或非 npm 项目);未声明时才回退到单条目仓缓存或带归属校验的 `package.json` 回源(跳过 `private: true` 根包,防 `openbot`/`nod` 类撞名污染)。
- **日期护栏与异常标记**:`live_probe.py` 默认禁止 `--asof` 倒填早于当前 UTC 日期(除非显式传 `--allow-backdate`);`view_data.py` 对 `pushed_at > asof` 打 `future-pushed-at` 告警,对相对快照 `asof` 超过 90 天且状态仍标 `active`/`watch` 的卡片打 `stale-candidate(>90d)` 待复核标记(非自动判死)。
- **历史边车对照**:卡片正文里偶有保留的 `⚠` 历史边车值来自冻结的 `data/stars.json`(1,403/16,390)与 `data/downloads.json`(594/16,390),实时值一律以本目录 + `live-*.json` 快照为准(注意本目录下载为单源 `api.npmjs.org`,与 0009 上游站点的 `npmjs+npmmirror` 双源合并口径不同)。
