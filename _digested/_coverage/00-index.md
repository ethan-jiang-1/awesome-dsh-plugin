# Coverage · 覆盖矩阵

维护用索引：按源码组追踪消化覆盖状态。**未列出的源码文件不隐含任何覆盖承诺。**

状态含义：

- **骨架** — 只有 `00-map.md` 划了范围,无编号正文
- **进行中** — 有部分编号正文
- **已核验** — 结论核对过当前基线源码;「核验 commit」记录最后一次核对点

> **0009 复核方式(2026-12-19)**:合并 `upstream/main@edb224dca`(merge `1afbefebd`,15 天 / 3020 commits / 2417 files / +19754 −3198,其中 `data/plugins/` 2395 文件 A=1779/D=119/M=487/R=10)。`census.py` 修复英文撇号吞行与块标量解析后在 **16,390 条 / 15,788 仓**上零失败重跑,中英文描述均 **100.0%**;上游本轮五条主线——双源 30 天下载(`probe-downloads.mjs` + `download-window.mjs` 合并 `npmjs.org` + `npmmirror`、`413e53fda`)、站点大改版(`build-site.mjs` 1325→1795 行、`site/` 顶层 7→11 文件,10 篇双语指南 + 8 旗舰分类 + `isIndexablePlugin` `stars>=15 || dl>=5000` + 详情页零 AdSense 与第一方能力审计卡片 + `?stack=` 装机单)、`check-site-health.mjs` 改读 `/catalog.json`、`build-site.yml` 补 `screenshots-v1-` 独立缓存(`#22117`)、`contributing.md` 补 24h 冷却期与 `allowBuilds`(`#21964`,门禁判据连续第四轮零改动),以及 `#2976` 衰减清退(−64 死链 / 5 改指)。同轮完成全三层实时探针(`live-2026-12-19`、`radar-0008` 补采、`radar-0009`、`stars-2026-12-19` 99.1%)与研究工具链全面修复。

> **0008 复核方式(历史,2026-12-05;2026-12-19 勘误补采)**:基线 `9dd2d8e54`(14,730 条),上游源码 13 文件(+805/−49)新增定向探针(`PROBE_TARGET_REPO` + `check-probe-target.mjs`)与截图缓存击穿(`screenshot-bust.mjs`),`build-site.yml` 加 Pages artifact 可见性等待,`pr-check.yml` 接两个测试步,`contributing.md` 写清 CI 五项 vs 人读四项。2026-12-19 修正 0008 四项口径(`data/plugins/` 2031 文件 A1626/D32/M363/R10、CI 唯一测试 6→8、新 owner ≥2 条 126、中文描述 100.0%)并补采 0008 雷达(1567/1588 仓,28 个 ≥30★)。

## 按专题

> **视图层(2026-11-18 新增;2026-11-19 加契约;2026-11-27 扩为四块板)**:`_view/`(四块板)+ `view_<领域>/`(领域册 → 子分类 → 单卡)不在下表按源码组追踪——它们的结构数字由 `census.py`/`delta.py` 可再生,卡片级实时值由 `_snapshots/live-*.json` 归档,纪律见 [`../AGENTS.md`](../AGENTS.md) §一/§二;**卡片数量与分型不在此记账**(单一数据源在 [`../_data/summary.json`](../_data/summary.json)),避免每轮重复修改。卡片 frontmatter 是元数据单一源,`cardmeta.py --check` 与 `verify.mjs` 共同校验 frontmatter/八段/SVG 证据级,`check-alignment.mjs` 守跨树对齐。下表仍按七专题追踪档案层。

六个机制专题是**评估视角的辅助档案**,统一收纳在 [`mechanics/`](../mechanics/00-map.md)(其 [00-map](../mechanics/00-map.md) 是浓缩入口);ecosystem 是主轴。

| 专题 | 状态 | 已有正文 | 最近核验 commit |
|------|------|----------|-----------------|
| [`ecosystem`](../ecosystem/00-map.md) | **已核验(结构 + 全库星标 2026-12-19;全量下载仍为历史快照)**(0009:census 覆盖 16,390 条 / 15,788 仓,中英 100.0%;`stars-2026-12-19.json` 99.1%、`live-2026-12-19`、`radar-0008/0009` 全落盘;34 标签修正 ≥1000 归档、补 HTTP 路由披露;全量 16k npm 下载仍标 2026-09-12 边界) | 00-map · 01-scenario-taxonomy · 02-tech-landscape · 03-growth-maturity · 04-value-trend(+ _method/01, 02) | `edb224dca` |
| [`mechanics/system`](../mechanics/system/00-map.md) | **已核验**(0009:scripts 仍 54 个 `.mjs` / 8,971 行、测试 15 个 / CI 唯一接线 8 个、lib 14 个;workflow 10 条仅 `build-site.yml` 有 diff;`site/` 11 顶层 + 12 `assets/`;probe→lib→build 三层拓扑不变) | 仅 map | `edb224dca` |
| [`mechanics/registry-data`](../mechanics/registry-data/00-map.md) | **已核验**(0009:`entries.mjs`/schema 连续四轮零 diff;边车 `stars` 1440、`downloads` 624、`added-dates` 759、`screenshots` 290、`capabilities` 3789 / join 22.7%;0008 `stars`/`screenshots` 悬案结案;中文 100.0%、`icon` 3500、CRLF 98 已核正) | 仅 map | `edb224dca` |
| [`mechanics/readme-pipeline`](../mechanics/readme-pipeline/00-map.md) | **无对应 diff**(0009:`generate-readme.mjs` 215 行连续七轮零改动,`sync-readme.yml` 115 行零 diff;双语 README 涨至 16579/16579 行 `=16390+189`,`56aea0233` 删英文尾空行后双语首次齐平) | 00-map · 01-generate-readme | `edb224dca` |
| [`mechanics/site-surface`](../mechanics/site-surface/00-map.md) | **已核验**(0009:`build-site.mjs` 1325→1795 行、`site/` 增 4 改 6 文件、10 篇双语指南 + 8 旗舰分类 + `isIndexablePlugin` + 详情页零 AdSense 与能力审计卡片 + `?stack=` 装机单;`check-site-health.mjs` 改读 `/catalog.json`;`build-site.yml` 补 `screenshots-v1-` 缓存 `#22117`) | 01-build-site · 02-templates-locales | `edb224dca` |
| [`mechanics/submission-gates`](../mechanics/submission-gates/00-map.md) | **已核验**(0009:门禁判据连续第四轮零改动,六条门禁 workflow 与两个校验脚本全零 diff;仅 `contributing.md` 300→308 行 `#21964` 补 24h 冷却与 `allowBuilds` 实测;事后 HTTP 路由披露 1030/1179 与 0.2.3+ 迁移指南入档) | 01 · 02 · 03 | `edb224dca` |
| [`mechanics/probes-and-decay`](../mechanics/probes-and-decay/00-map.md) | **已核验**(0009:`probe-downloads.mjs` + `download-window.mjs` 合并 `npmjs.org` + `npmmirror` 双源下载与 30 次熔断,`build-site.yml` 增 `screenshots-v1-` 独立缓存 `#22117`;`scan-decay.mjs` 零 diff,`#2976` 人工清退 −64 死链 / 5 改指闭合) | 01 · 02 · 03 | `edb224dca` |

> 核验方式说明:`ecosystem` 结构总数可由 [`census.py`](../ecosystem/census.py)(标准库)重跑,全库星标由 [`radar_probe.py`](../ecosystem/radar_probe.py) 重跑,卡片实时值由 [`live_probe.py`](../ecosystem/live_probe.py) 重跑;03/04 中仅全量 npm 下载占比/转化率保留 2026-09-12(3552 名单)历史基线。仓库提交地板 `data/stars.json` / `downloads.json` / `capabilities.json` 仍分别停留在 2026-08-19(含零星单条 09-04/11-02/08-25)与 2026-09-24(`dsh-trust-check@0.1.13`),均不用于趋势判断。

## 影响面层(`_leverage/`,四册同源独立)

**这一层独立位于仓库根同级目录 [`_leverage/`](../../_leverage/README.md)**(2026-10-31 出册 `leverage/` 与 `leverage-reshape-product/`,2026-11-01 协作域独立为 `leverage-agent-collaboration/`、分发与首启独立成第四册 `leverage-lifecycle/`,**2026-12-19 四册全部完成 Sync 0009 `edb224dca` + DSH `0.3.0-rc.4` 对齐刷新**)。四册平级不合并,自带独立校验器 `node _leverage/verify.mjs`。

| 册 / 域 | 状态(2026-12-19 对齐) | 已有正文 | 证据来源 |
|---------|------------------------|----------|----------|
| [`leverage/`](../../_leverage/leverage/README.md) · [`lever-prove-output`](../../_leverage/leverage/lever-prove-output/README.md) | **成稿(2026-12-19 刷新)**;12 样本,17 个仓库锁 40 位 `repo@commit`,对齐 DSH `0.3.0-rc.4` | 1 宪章 + 10 卡(含溯源卡/手册) | `repo@commit` + 实时抓取 |
| [`leverage/`](../../_leverage/leverage/README.md) · [`lever-draw-limit`](../../_leverage/leverage/lever-draw-limit/README.md) | **成稿(2026-12-19 刷新)**;**11 仓全部按 40 位 `repo@commit` 锁定本地源码复核**(不再是"只锁版本"),补入 0.3.0 多可写根/读围栏缺口、HTTP 路由准入与个人 Agent 出站安全横切对照 | 1 宪章 + 9 卡(01–09,共 29 篇于 `leverage/` 两域) | 40 位 `repo@commit` + DSH `0.3.0-rc.4` + `capabilities.json` |
| [`leverage-agent-collaboration/`](../../_leverage/leverage-agent-collaboration/README.md)(第二册,原 `lever-cross-boundary`) | **成稿(2026-12-19 刷新)**;**四家族 18 个样本**(非旧记 17 样本)逐仓源码核对,对齐 DSH `0.3.0-rc.4`(原生 `dsh-agent-team` 毕业)并补入主动式代理参照系 | 1 规则源 + 4 家族 + 横向卷 + 百科/手册 = **77 篇** | 源码核对 + DSH `0.3.0-rc.4` + 实时 GitHub/npm |
| [`leverage-reshape-product/`](../../_leverage/leverage-reshape-product/README.md)(第三册) | **成稿(2026-12-19 刷新)**;通用插件 / profile 级产品 / 自带宿主三路线,新增 3 张正式样本卡(`dsh-visualize`、`EduWork`、`dsh-Go`)并闭合与第四册的既有矛盾 | 1 规则源 + 3 lever 宪章(28 卡)+ 门/借用/候选池/证据 = **75 篇**(四册加总入口共 **232 篇**) | 源码/实测/README 分级标注 + 实时快照 |
| [`leverage-lifecycle/`](../../_leverage/leverage-lifecycle/README.md)(第四册,分发与首启) | **成稿(2026-12-19 刷新)**;装 / 起 / 配 / 首启四阶段 + `SURFACES`/`REFERENCE`/`CHECKLIST`/`TRAPS`,对齐 Sync 0009 + DSH `0.3.0-rc.4`(含 E0–E31 隔离实测,5 张阶段样本达实测级 + 10 张源码级 + 1 张反例) | 1 规则源 + 4 阶段 + 参考/实操/证据 = **50 篇** | DSH `0.3.0-rc.4` 源码 + E0–E31 隔离实测 |

**准入是人工判断,不是脚本**:证据类型与分级见 [`leverage/horizon.md`](../../_leverage/leverage/horizon.md) 及各册 `00-map.md`。**不设通过率、不跑全库计数**——名单在涨,任何 `N / 总数` 都会过期。

> **当前已闭合与剩余缺口(2026-12-19)**:`lever-draw-limit` 的 `repo@commit` 锁定缺口及 Book 3 与 Book 4 的两处事实矛盾均已在 2026-12-19 闭合;剩余开放议题(如规格独立性、多门禁共存、租约 epoch、安全插件零能力可能性等)见 [`BORROW.md`](../../_leverage/leverage/BORROW.md) 与各册「待答问题」。

## 按源码组(粗粒度,0009 基线 `edb224dca`)

| 源码组 | 归入专题 |
|--------|----------|
| `data/plugins/*.yml`(**16,390 个**,15,788 仓) + `scripts/lib/entries.mjs`(281 行) | registry-data |
| `data/*.json` **5 张**提交边车(`stars` 1440 / `downloads` 624 / `added-dates` 759 / `screenshots` 290 / `capabilities` 3789)+ **7 张** cache-only 边车(`npm-map` / `readmes` / `tarballs` / `updates` 含内部 `$releaseHistoryV1` / `releases` / `screenshots-declared` / `screenshots-live`,其中后两张 0009 起进独立 `screenshots-v1-` 缓存) | registry-data / probes-and-decay(写入方) |
| `scripts/generate-readme.mjs`(215 行)、`.github/workflows/sync-readme.yml`(115 行) | readme-pipeline |
| `scripts/build-site.mjs`(1,795 行)、`site/*`(**11 顶层文件 + `assets/` 12 静态文件**,含 0009 新增 `guides-content.mjs`/`guide-template.html`/`about.{en,zh}.html`)、`scripts/lib/terms.mjs`、`scripts/lib/release-history.mjs`、`scripts/lib/screenshot-bust.mjs`、`scripts/download-window.mjs`、`.github/workflows/site-health.yml`、`scripts/check-site-health.mjs`(156 行,改读 `/catalog.json`) | site-surface |
| `.github/workflows/pr-*.yml`、`regate.yml`、`held-rescan.yml`、`check-submission.mjs`、`check-bleed.mjs` | submission-gates |
| `.github/workflows/build-site.yml`(395 行)、`decay-scan.yml`、`adopt-discussions.yml` | 分别归 site-surface / probes-and-decay 的调度视角 |
| `scripts/probe-*.mjs`(10 个探针脚本,含 0009 双源 `probe-downloads.mjs` 与 0008 定向 `probe-npm`/`probe-readmes` + ETag `probe-screenshots`)、`scripts/lib/{capabilities,npm-name,release-history,probe-target,github-statistics,release-manifest}.mjs`、`check-probe-target.mjs`、`probe-order.mjs`、`probe-updates-graphql.mjs`、`adopt.mjs`、`added-dates.mjs`、`scan-decay.mjs`、`publish-*.mjs`、`adopt-discussions.mjs` | probes-and-decay |
| `scripts/*.test.mjs`(**15 个**,共 1,347 行;**workflow 实际点名接入 CI 的是 8 个唯一测试**:`pr-check.yml` 7 个 + `build-site.yml` 2 个,`targeted-probes.test.mjs` 两处重叠;另有 **7 个未接入 CI**;全仓 `scripts/` 共 **54 个 `.mjs` / 8,971 行** + 3 个非 `.mjs` 脚本/手册) | 随被测模块所属专题 |
| `scripts/migrate-to-yaml.mjs`、`reorder-categories.py`、`prune-legacy-screenshots.mjs`、`maint-rebase.sh`、`targeted-refresh.md` | 历史/迁移/维护工具,分别挂在相关专题下 |
| `contributing.md`(308 行)、PR/Issue 模板 | submission-gates |

## 研究工具自身的变更(0002 → 2026-12-19)

消化材料的数字来自自研脚本,历次修复瞄准的都是"会静默出错"的地方:

| 脚本 | 0002 修复 |
|------|-----------|
| [`census.py`](../ecosystem/census.py) | 行内注释污染(2 条投稿把模板注释粘进 `category:` 行 → 凭空两个类目);新增 ⑧ 节「新队列 vs 存量」(把 04 §4 的口径落盘,此前不可复现) |
| [`fresh_probe.py`](../ecosystem/fresh_probe.py) | 长尾回源被 `RemoteDisconnected`/`IncompleteRead` 整轮打死;失败条目被写进包名缓存 → 一次网络抖动永久固化成「未发布」;缓存只在整轮跑完后落盘。现:重试 + 失败不入缓存 + 每 200 条增量落盘 |

0004:研究工具本身没有改动,输入规模从 4489 条涨至 6704 条。

**0005:`census.py` 补 JSON-in-`.yml` 回退**——两份新条目把 JSON 直接写进 `.yml`,旧解析器跳过漏算,补 `json.loads` 后 7922 → **7924**。

**0006:`census.py` 补多行引号折叠与整文件统一缩进**——修复折叠标量、整文件缩进及子键吞并回归,总数 11743 → **11744**(0 解析失败)。*(2026-12-19 勘误:当时输出中文描述约 95% 并非真实缺译,而是下文 2026-12-19 查实的英文撇号解析缺陷所致,实际中文描述齐备率为 100.0%。)*

**0007:解析器首次零修复通过**——13136 条 0 解析失败。

**2026-10-31(整理轮 & 另册对齐)**:[`verify.mjs`](../verify.mjs) 负责 `_digested/` 与 `_faq_on_digested/` 校验;`_leverage/` 出册后自带独立校验器 `_leverage/verify.mjs`,强制四册 frontmatter / `catalog.md` 双向一致。

**2026-11-19(审查整改轮)**:修复 `delta.py` ③b 仓库身份(`repo_key()` + `test_delta.py`)、卡片 frontmatter 单一源 + `verify.mjs` 契约、建立 Tier 1 `live_probe.py` + `cardmeta.py` + `view_data.py` + `_data/` 单一数据源。

**2026-11-27(体系梳理与分层雷达轮)**:新增三层分层雷达 `radar_probe.py`(`live` / `radar` / `stars`)、`view_data.py` 自动选最新快照、新增 `_view/04-leverage.md` 使 `_view/` 成为四块板、`WRITING.md` 读者优先前三节落地核心锚卡。

**2026-12-19(Sync 0009 工具链修复与跨树对齐轮)**:全面清查并根治研究工具的静默误差,并上线跨树对齐门禁:

| 工具 / 模块 | 2026-12-19 修复与升级 | 验收 |
|-------------|----------------------|------|
| [`census.py`](../ecosystem/census.py) + [`test_census.py`](../ecosystem/test_census.py) | 修复未加引号 `description.en` 中英文撇号(`user's`/`don't`)误触发多行引号、静默吞掉下一行 `zh:`/`icon:` 的解析 bug(终结 0006–0008 "95% 中文" 假结论,实测 16,390/16,390 = **100.0%**);补齐 YAML 块标量(`>`/`|`)解析与 `HTTP_NO_CHECK_RE` 披露统计;新增 6 例回归单测 | `python3 -m unittest discover -s _digested/ecosystem -p 'test_*.py'` |
| [`delta.py`](../ecosystem/delta.py) + [`test_delta.py`](../ecosystem/test_delta.py) | 修复 `emerging_new_owners()` 旧版先 `most_common(40)` 截断再滤老作者的严重漏算(同步勘误 0008 新 owner ≥2 条 25→**126**);新增原地改类 `recat` 统计、锚词扩至 **22 项**(`TOKEN_PATTERNS` 统一正则,含 `dsh-im(?![a-z])`)与 ③b 跨期 `(Δ)` 增减;临时目录改 `TemporaryDirectory` | `test_delta.py` + `.work/delta-0009.txt` |
| [`live_probe.py`](../ecosystem/live_probe.py) + [`radar_probe.py`](../ecosystem/radar_probe.py) | 新增卡片 frontmatter `npm:` 覆写(`none` 哨兵)、monorepo 子路径回源、跳过 `private: true` 根包、npm registry 归属校验(防 `openbot`/`nod` 撞名),以及 `--asof` 倒填日期护栏(`--allow-backdate`) | `live-2026-12-19` + `radar-0008` + `radar-0009` + `stars-2026-12-19`(99.1%) |
| [`fresh_probe.py`](../ecosystem/fresh_probe.py) | 修复 5 处潜伏缺陷:`raw_npm_name` 补 `http.client.HTTPException`、`validate_names` 按 URL 重置 `good=False` 与超时预算立即 `break`(`VALIDATE_WORKERS=6`)、`fetch_downloads` 支持多 URL 共享同包且未知写 `None` 不伪造 `0`、`fetch_stars` 加仓名正则校验 | 源码核验 + `_method/01` 入档 |
| [`cardmeta.py`](../ecosystem/cardmeta.py) + [`view_data.py`](../ecosystem/view_data.py) + [`svggen.py`](../_view/svggen.py) | `cardmeta.py --check` 与 `verify.mjs` 规则完全对齐;`view_data.py` 接入 `resolve_card_npm()` 与 `future-pushed-at` 告警;`svggen.py` 补全 `LANE_ZH`、边车大小写无关匹配与 `0★` 保护 | `cardmeta.py --check` + `test_view_data.py` |
| [`verify.mjs`](../verify.mjs) + [`check-alignment.mjs`](../check-alignment.mjs) | `verify.mjs` 补同文件 `#锚点`、GitHub/legacy 双 slug、`_data/` 完整同步与时间一致性校验;新增跨树对齐门禁 `check-alignment.mjs`(同时校验 `_digested/`、`_faq_on_digested/`、`_leverage/` 与仓库 16,390 真值、四册 `updated` 日期、禁用假结论残留与跨册矛盾) | `node _digested/verify.mjs` + `node _digested/check-alignment.mjs` |

**后续(开放跟进)**:

- 剩余未立卡的原生高星新仓(`dsh-purge` 20,277★、`dsh-wallpaper-engine` 10,216★、`answer-me-with-html` 7,037★、`dsh-routing-suite` 6,991★、`ds-harness-remote` 4,883★ 等;原列 `dsh-our-free-model` 与 `dsh-ops` 已于 0009 升格为 ★★★ 源码卡)下轮择优评估;
- 50 条新条目质量抽样(高频批量作者维护持续性/模板化/README/测试)与上游双源(`npmjs+npmmirror`)下载 bot 噪声跟踪。

上游合入后,把受影响的专题标为「需复核」再逐个降回；流程见 [`_change_log/`](../_change_log/00-index.md)。
