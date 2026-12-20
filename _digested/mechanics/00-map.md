# mechanics · 注册表机制(评估者速览)

> 基线：`upstream/main@edb224dca`（2026-12-19，Sync 0009）· 窗口 `9dd2d8e54..edb224dca`（详见 [同步记录索引](../_change_log/00-index.md)）· **默认读到本文为止**

管着 16,390 个插件的注册表，其实**没有一台后端数据库**，也不靠人工维护超长 Markdown——整个生态就是一台跑在 GitHub Actions 上的自动流水线，唯一需要人改的只有 `data/plugins/*.yml`。下面这张图能让你 20 秒看清“数据怎么进来、怎么刷新、哪些地方千万别当成安全保证”。

![注册表 PR 到站点全局运转图](./figures/pr-to-site-flow.svg)

## 评估这个项目,机制层面只需要知道三件事

### 1. 名单数据从哪来,能不能信?

唯一人工编辑的是 `data/plugins/*.yml`（**16390 个 / 15788 个唯一仓库**，投稿只带这一个文件）。其余产物全部自动派生：

- **派生面**：双语 README、整站（详情页 + 首页/分类 + **0009 新增 10 篇双语指南与 8 个旗舰分类导语**）、市场索引 `docs/index.json`（0004）、Release 历史分片 `docs/release-history/v1/`（0007）、带 `?v=<ETag>` 版本化的截图 URL（0008）。
- **准入与探针**：PR 合并前 CI 拦形式垃圾（YAML 可解析、只改 README 不算投稿、`owner/repo` 与 `url` 一致；0009 在 `contributing.md:108-114` 补记 pnpm 24h 冷却期与 `allowBuilds` 阻塞）；每夜探针刷新 stars / downloads（0009 起 `probe-downloads.mjs` + `download-window.mjs` 合并 `npmjs.org` + `npmmirror` 同窗口 30 天下载量）/ 截图（`screenshots-v1-` 独立缓存 `#22117`）/ Release 历史。失败只标 incomplete，不毁旧数据。
- **可信边界**：存在性、活跃度、安装通道是真的；**描述文案无事实核查**，当图书馆卡片而非书评用。提交版 `capabilities.json` 仍停在 `2026-09-24`（3789 条，join 覆盖 **22.7%**，无回写 workflow）；虽 0009 已在 `/p/` 渲染能力审计卡，但**静态披露 ≠ 安全审计，未扫描 ≠ 安全**。

### 2. 名单会不会烂?

- **腐烂扫描（decay）**：每周扫描失活/归档/搬家/装不上条目；不确定率 >5% 即熔断不判死，**只开 issue 不自动删库**。0009 落地 `#2976`（`260a6eefb`）一次性人工清退 **64 条死链 / 5 条改指**，证明兜底机制在真运转。
- **线上体检（site-health）**：每日拉取线上站点计页，落后超过 300 条即报警（防静默冻结；曾冻结 18 天）。**0009 计页源从 `/sitemap.xml` 改为 `/catalog.json`**——因为新 SEO 门控将约 90% 长尾页标 `noindex` 移出 sitemap。

### 3. 它是个什么量级的工程?

- **体量**：约 **8971 行** scripts（**54 个 `.mjs`**：顶层 40 + `lib/` 14）+ **10 条 workflow** + **`site/` 11 个顶层文件 + `assets/` 12 个静态文件**；15 个测试（1347 行），CI 实际点名运行 **8 个唯一测试**。纯 GitHub-Native（Actions + Pages + npm OIDC），极度保守，无黑科技。
- **安全与变现**：8 条 workflow 带 fork 安全门（`pr-check` / `pr-gate` 除外），本 fork 合并不再自动部署；0009 上线 SEO 门（`stars >= 15 || downloads >= 5000` 才可索引，长尾 `noindex, follow`），AdSense 收窄至纯原创编辑页，**`/p/` 详情页零广告**。

> **本轮窗口明细**：`9dd2d8e54..edb224dca`（3020 commits / 2417 files / +19754 −3198，含 `data/plugins/` A=1779/D=119/M=487/R=10 + 2 README + 20 工程/站点/边车/文档文件；门禁判据连续第四轮零改动）。

## 六个档案各是什么(按需再翻)

| 档案 | 记了什么 | 什么场景才有必要读 |
|------|----------|--------------------|
| [`system/`](system/00-map.md) | 全局运转图:一条 PR 从提交到上站的生命线(含 0009 规模事实、双源下载与 SEO/AdSense 门控) | 想完整追一遍流程时从这进 |
| [`registry-data/`](registry-data/00-map.md) | YAML schema、5 张提交边车与 7 张 cache-only 边车拓扑、仓库散落遗留物 | ecosystem 里某个统计口径存疑,回查字段定义 |
| [`submission-gates/`](submission-gates/00-map.md) | 门禁逐行精读(3 道准入门 + 2 条保鲜线 + 1 条监督线 = 6 条门禁工作流) | **投稿者**想知道自己的 PR 为什么被拒 |
| [`readme-pipeline/`](readme-pipeline/00-map.md) · [`site-surface/`](site-surface/00-map.md) | README 与站点如何生成(双语 README 齐平 16579 行;站点指南/SEO/AdSense 门与 `/catalog.json` 体检) | 要复现构建或研究双语一致性 |
| [`probes-and-decay/`](probes-and-decay/00-map.md) | 探针家族 + 腐烂扫描 + 能力披露 + 评论线程收编(含双源下载合并与定向探针) | 追问"stars/下载/能力数字怎么来的""上游合并后哪些边车会变" |

> 数字类细节的重跑入口:ecosystem 普查用 [`census.py`](../ecosystem/census.py),实时成熟度信号走三层探针管线——Tier 1 卡片与头部实时快照 [`live_probe.py`](../ecosystem/live_probe.py)、Tier 2/3 分层星标雷达与过线补 npm [`radar_probe.py`](../ecosystem/radar_probe.py),以及历史全量自采脚本 [`fresh_probe.py`](../ecosystem/fresh_probe.py);机制行为的复核流程见 [`_change_log/`](../_change_log/00-index.md);研究工具自身的修复记录见 [`_coverage/00-index.md`](../_coverage/00-index.md) 末节。
