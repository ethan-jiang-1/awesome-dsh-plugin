# mechanics · 注册表机制(评估者速览)

> **默认读到本文为止。** 下面六个子目录是机制档案(投稿者/维护者视角的逐行笔记,共 ~1700 行),对"理解这个项目有什么用"贡献很小。评估所需的全部数字与解读在 [`ecosystem/`](../ecosystem/00-map.md)。
> 结论基线:`upstream/main@edb224dca`,2026-12-19(**0009 已同步**;窗口 `9dd2d8e54..edb224dca`,3020 commits / 2417 files / +19754 −3198,其中 `data/plugins/` A=1779/D=119/M=487/R=10 + 2 份 README + 20 个非插件工程/站点/边车/文档文件。本轮核心变化:`probe-downloads` 合并 npmjs + npmmirror 双源、站点新增 10 篇双语原创指南与 SEO/AdSense 门控、`check-site-health` 改读 `/catalog.json`、`contributing.md` 补 24h 冷却期与 `allowBuilds` 实测、`#2976` decay 清理 −64 条失效条目;门禁判据连续第四轮零改动。详见 [同步记录索引](../_change_log/00-index.md))。

## 评估这个项目,机制层面只需要知道三件事

**1. 名单数据从哪来,能不能信?**
唯一人工编辑的东西是 `data/plugins/*.yml` 一个插件一个小文件(**16390 个 / 15788 个唯一仓库**;投稿只带这一个文件,README 由 main 合并后自动重生成);README、整站(详情 HTML + 首页/分类 HTML/catalog JSON + **0009 新增的 10 篇双语原创指南与 8 个旗舰分类编辑导语**)、0004 新增的市场索引 `docs/index.json`、0007 新增的每仓 Release 历史分片 `docs/release-history/v1/<owner>/<repo>.json`、以及 0008 新增的截图 URL 版本化(`docs/plugins.json` 的 `screenshots` 值可带 `?v=<ETag 前 12 字符>`,治 weserv 一年缓存换图不生效)都是它生成的派生物。收录前有 CI 门禁挡格式垃圾与内容越界(0001 删了提交数门槛;0002 加三条:只改 README 行不算投稿、条目文件必须能被 YAML 解析、`name` 写成 owner/repo 必须与 url 一致;**0009 在 `contributing.md:108-114` 补记发版后两项安装实测:pnpm 24 小时冷却期与 `allowBuilds` 阻塞整 profile**),收录后探针每夜刷新 stars/downloads/截图/**能力披露**/Release 历史等外部事实(采集失败只标 incomplete 不会毁掉旧数据,"unknown ≠ dead";0007 为 `tests4gptplay/dsh-dots` 加 `publishedNpmName()` 例外并给 tarball 命令补 `-w`;0008 探针新增 `PROBE_TARGET_REPO` 定向单仓模式 + 90%/50% 缓存覆盖率门;**0009 `probe-downloads.mjs` + `download-window.mjs` 合并 `npmjs.org` 与 `npmmirror` 同窗口 30 天下载量**并在 `docs/plugins.json` 透传分项,同时 `build-site.yml` 为 `screenshots-declared/live.json` 增设独立 `screenshots-v1-` 缓存防 targeted refresh 发空截图 `#22117`)。→ **含义**:收进来的项目存在性、活跃度、安装通道是真的;描述文案本身没有事实核查,当作图书馆卡片而不是书评来用。**能力披露口径**:每个插件的"碰了什么"(十种能力 + redLines)提交快照 `capabilities.json` 仍停在 2026-09-24(3789 条,join 3728/16390 = 22.7%,无回写 workflow),但 **0009 起 `build-site.mjs` 已在 `/p/` 详情页渲染能力审计卡片**(同样只是静态披露,不等于安全审计)。
**2. 名单会不会烂?**
每周一个 decay 扫描给条目打 flag(消失/归档/休眠/装不上,0002 拆出"子路径目录搬走了"这一类),不确定率超过 5% 就熔断不判死,且只开 issue 提醒人、从不自动删除——**0009 落地 `#2976` 集中清理(`260a6eefb`,一次性移除 64 条失效条目、5 条改指)**,验证了人工兜底确在运转。每日线上体检(`site-health.yml` → `check-site-health.mjs`)拉取**线上站点**计页,落后 catalog 超过 300 条即红(治"仓库正常、网站静默冻结",dshmarket.com 曾冻结 18 天);**0009 计页来源从 `/sitemap.xml` 改为 `/catalog.json`**——因为本轮 SEO 门控把约 90% 长尾页标 `noindex` 移出 sitemap,而 `catalog.json` 与已渲染的 `/p/<slug>/` 页面一一对应。→ **含义**:衰老有监控、有人工兜底,线上体检也随站点架构演进同步修正口径。
**3. 它是个什么量级的工程?**
约 **8971 行** scripts(**54 个 `.mjs`**,含顶层 40 个 + `lib/` 14 个,另有 3 个非 `.mjs` 脚本/手册) + **10 条 workflow**(含把评论线程补成 widget 可读形态的 adopt-discussions) + **`site/` 11 个顶层文件 + `assets/` 12 个静态文件**,基础设施仍是纯 GitHub-Native(GitHub Actions + Pages + npm OIDC);测试共 **15 个 `*.test.mjs`**(1347 行),其中被 workflow 实际点名接入 CI 的是 **8 个唯一测试**(`pr-check.yml` 7 个 + `build-site.yml` 2 个,`targeted-probes.test.mjs` 两处重叠),另有 **7 个未接入 CI**。8 条 workflow(`pr-check` / `pr-gate` 除外)带 `repository_owner == 'awesome-dsh-plugin' || workflow_dispatch` fork 安全门,本 fork 合并后不再自动构建/部署站点;build-site 另带 90s Pages artifact 可见性等待。→ **含义**:这是 awesome-list 的工业化形态——一个人靠纯 GitHub-Native 工具就能维持的注册表;架构极保守,没有值得借鉴的黑科技。**变现与 SEO 在 0009 迎来自 0001 以来最大调整**:新增索引质量门(`stars >= 15 || downloads >= 5000` 才可索引,长尾页 `noindex, follow`,sitemap 缩减约 90%),并将 AdSense 收窄为**仅在原创编辑页(首页 / 10 篇指南 / 8 个旗舰分类)投放**,`/p/` 详情页因嵌入第三方 README 零广告。

## 六个档案各是什么(按需再翻)

| 档案 | 记了什么 | 什么场景才有必要读 |
|------|----------|--------------------|
| [`system/`](system/00-map.md) | 全局运转图:一条 PR 从提交到上站的生命线(含 0009 规模事实、双源下载与 SEO/AdSense 门控) | 想完整追一遍流程时从这进 |
| [`registry-data/`](registry-data/00-map.md) | YAML schema、5 张提交边车与 7 张 cache-only 边车拓扑、仓库散落遗留物 | ecosystem 里某个统计口径存疑,回查字段定义 |
| [`submission-gates/`](submission-gates/00-map.md) | 门禁逐行精读(3 道准入门 + 2 条保鲜线 + 1 条监督线 = 6 条门禁工作流) | **投稿者**想知道自己的 PR 为什么被拒 |
| [`readme-pipeline/`](readme-pipeline/00-map.md) · [`site-surface/`](site-surface/00-map.md) | README 与站点如何生成(双语 README 齐平 16579 行;站点指南/SEO/AdSense 门与 `/catalog.json` 体检) | 要复现构建或研究双语一致性 |
| [`probes-and-decay/`](probes-and-decay/00-map.md) | 探针家族 + 腐烂扫描 + 能力披露 + 评论线程收编(含双源下载合并与定向探针) | 追问"stars/下载/能力数字怎么来的""上游合并后哪些边车会变" |

> 数字类细节的重跑入口:ecosystem 普查用 [`census.py`](../ecosystem/census.py),实时成熟度信号走三层探针管线——Tier 1 卡片与头部实时快照 [`live_probe.py`](../ecosystem/live_probe.py)、Tier 2/3 分层星标雷达与过线补 npm [`radar_probe.py`](../ecosystem/radar_probe.py),以及历史全量自采脚本 [`fresh_probe.py`](../ecosystem/fresh_probe.py);机制行为的复核流程见 [`_change_log/`](../_change_log/00-index.md);研究工具自身的修复记录见 [`_coverage/00-index.md`](../_coverage/00-index.md) 末节。
