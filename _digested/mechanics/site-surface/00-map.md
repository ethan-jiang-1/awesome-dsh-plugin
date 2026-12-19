# site-surface · 站点

> 状态:**0009 有大规模实质 diff**(基线 `upstream@edb224dca`,merge `1afbefebd`,2026-12-19,目录 **16,390** 条)。行号 = `scripts/build-site.mjs`(**1325 → 1795 行**,+504/−34,除注明外)。本轮六条主线:① **SEO/索引准入门禁 + AdSense 严格限定原创页**——`isIndexablePlugin(e)`(`stars >= 15 || downloads >= 5000`,`:1280-1283`,显式滤除 0-star npm 镜像/扫描 bot 噪声),非 indexable 尾页与 15 个细分类页照常生成且直链/站内搜索可达,仅加 `<meta name="robots" content="noindex, follow">` 并移出 `sitemap.xml`;AdSense 仅投放在纯原创编辑面(首页 + 8 个旗舰分类页 `FLAGSHIP_CATS` + `/guides/` 聚合页 + 10 篇指南正文),**全部插件详情页**(因嵌第三方 README)、`/about/`、`/privacy/` 与 15 个细分类页均不加载 AdSense;`ItemList` JSON-LD 截顶前 50(`JSONLD_TOP = 50`,`:506`)并将 `__AD_HEAD__` 提升至 `<head>` 顶部;② **`site/` 新增 4 文件**(顶层 7→11 个;模板/正文与内容模块由 5 个 HTML 扩至 8 个 HTML + `guides-content.mjs` = 9 个,另含 `comments.mjs`/`locales.mjs` 与 `assets/` 12 个静态文件)——新增 `about.{en,zh}.html`(各 28 行)、`guide-template.html`(204 行)、`guides-content.mjs`(1,034 行,含 10 篇双语原创指南,包括 `best-dsh-plugins-2026` 与 `dsh-route-admission-and-023-migration`);新增 GEO `Dataset` / `FAQPage` JSON-LD 与 4 个构建期实时审计注入表/CTA(`buildLiveEcosystemStatsTable` / `buildLiveCategoryBenchmarkTable` / `buildLiveTopPlugins2026Table` / `buildLiveStarterStackCtas`);③ **详情页能力审计卡、可分享 `?stack=...` 装机单与 `dshmarket.com` 互链**——详情页新增 `__P_AUDIT_SECTION__` 面板(`:1426-1474`,打破 0002–0008 能力数据"纯数据无 UI"状态)与 3 条 `dshmarket.com` 指南直链(`:1343-1345`);列表页新增纯 URL-query 编码的可分享 `?stack=...` 装机单(上限 12 条,零浏览器存储);`docs/plugins.json` 增补 npm/npmmirror 分拆下载量(`downloadsNpm`/`downloadsNpmmirror`,`:1608-1613`);顺带修复 0004–0008 持续存在的分类页字面 `__INDEX_LINE__` 残留缺陷(`:985`);④ **`scripts/check-site-health.mjs`(168 → 156 行)改读 `/catalog.json`**——因 `sitemap.xml` 现仅列高信号可索引条目,健康检查改数 `/catalog.json` 中 `data.items` 去重 `slug` 数(`:52-56`,`:121`);⑤ **`.github/workflows/build-site.yml`(366 → 395 行,+29)新增专用 `screenshots-v1-` 缓存(`#22117`)**——独立 restore/save `data/screenshots-declared.json` + `data/screenshots-live.json`(`:174-180`,`:297-304`),targeted 刷新缓存未命中时自动回退跑 `probe-screenshots.mjs`(`:231-234`),闭合 0008 定向刷新丢失作者声明截图的回归;⑥ 仓库根 `design-mocks/`(`a-minimal.html` / `b-warm.html` / `c-dark.html`)为 2026-08 改版历史参考稿(线上沿用方案 B 暖纸风,`build-site.mjs` 不读取)。最近核验:`edb224dca`。
>
> 【历史 · 0008,基线 `upstream@9dd2d8e54`,merge `c8d628147`,2026-12-06】三处性质变化:① `docs/plugins.json` 的 `screenshots` 经 `lib/screenshot-bust.mjs`(96 行)按探针 ETag 派生 `?v=<12字符>`(`versionShots(shotsMap[e.url], verdicts)`);② deploy 链在 `upload-pages-artifact` 与 `deploy-pages` 之间插入「Pages artifact 可见性等待」(10s settle + 连续两次可见,90s 超时只告警不失败);③ dispatch 新增 `target_repo` 定向刷新通道(`check-probe-target.mjs` 双重校验 + 探针门三分支 + 常跑探针守卫)。`targeted-probes.test.mjs` 与 `screenshot-bust.test.mjs` 分别接进 build-site.yml 与 pr-check.yml。
>
> 【历史 · 0007,基线 `upstream@8f1a1800e`,2026-11-25】三处性质变化:① Release 历史经 `publishReleaseHistory()` 拆成每仓一片 `docs/release-history/v1/<owner>/<repo>.json`(单文件 ≤1 MB、每仓 ≤256 条、总预算 `900_000_000 − docs/ 现有字节`),`docs/updates.json` 只留 `releaseHistory: true` 指针并给纯历史仓补行;② tarball 安装命令补 `-w`(`releaseTarballCmd()`,DSH profile 是 pnpm workspace 根);③ `build-site.yml` 加 job 级 fork 门,本 fork 合并后不再自动构建/部署,只剩手动 dispatch。另有英文 `TITLE`/`DESC` 两行改词。
>
> 【历史 · 0006,基线 `29b3ed46e`,2026-11-18】三条主线:① `lib/terms.mjs` 新增 `slugHref()` 把 slug 内 `%` 二次编码为 `%25`;② `lib/market-index.mjs` 新增 npm 名占用仲裁(monorepo 同名丢重复行不拒整份索引);③ build-site 读 `data/releases.json`(cache-only)给 GitHub-only 条目做 `version` 兜底并新增 `starsCheckedAt` / `githubReleaseDownloads(CheckedAt)` / `releaseManifest` 字段。
>
> 【历史 · 0005 / 0004 / 0003】0005 无对应 diff(基线 `upstream@efe602e7b`,2026-10-31)。0003 把首页/分类页改成 24 张 SSR 回退卡 + JSON catalog 虚拟列表;0004 多出**第三个发布面**——DSH 插件市场索引(`docs/index.json`,format 1),首页搜索条下多"索引源"行;site-health 从窗口化首页改读 `sitemap.xml`;卡片安装命令补回作者声明的 tarball 一级。

## 定位

`site/` + `scripts/build-site.mjs` 是注册表的第二个发布面:从同一份名单长出约 **3.29 万个 HTML 页面**(16,390 条目 ×2 语言详情页 = 32,780,加每 locale 的首页 1 + 23 分类页 + `/privacy/` + `/about/` + `/guides/` 聚合页 + 10 篇指南正文 = 37 页 ×2 = 74,合计 **32,854 页**;条目数取自 0009 口径 `ls data/plugins/*.yml | wc -l`,23 个分类当前均有条目,按构建逻辑推算,**非构建日志读数**)+ 十余个全站数据产物,并额外为首页与各有条目的分类页生成语言/分类专属 `catalog.json`;共 **48 个 catalog 文件**(每语言 1 首页 + 23 个分类页)。静态 HTML 与 JSON 部署到 GitHub Pages(`site/assets/CNAME` = awesome-dsh-plugin.com),前端由 Cloudflare 加速。首页/分类页只 SSR 下载排名前 24 张卡;JavaScript 加载 catalog 后按视口窗口化渲染全量列表,失败则退回这 24 张,`<noscript>` 明示仅有首屏内容。catalog URL 带内容 hash query 防 CDN 旧缓存。统计(Cloudflare Web Analytics)无 cookie,但站点**有条件地**携带两个第三方:Google AdSense(构建变量 `ADSENSE_CLIENT` 设定时**仅**进入首页、8 个旗舰分类页、`/guides/` 聚合页与 10 篇原创指南正文;全部插件详情页、15 个细分类页、`/about/` 与 `/privacy/` 均不加载,变量未设时字节级无广告)与 Giscus 评论(仅在详情页、访客把评论面板滚到视口附近时加载)。仓库根 `design-mocks/`(`a-minimal.html`、`b-warm.html`、`c-dark.html`)为 2026-08 重设计历史方案稿(线上全部模板采用方案 B 暖纸卡片风,构建不读取该目录)。

**0007 起站点上多了第二类数据:每仓 Release 历史分片。** 入口仍是既有的 `data/updates.json`(cache-only)内部键 `$releaseHistoryV1`;build-site 把它拆成 `docs/release-history/v1/<owner>/<repo>.json` 树,再在 `docs/updates.json` 里用 `releaseHistory: true` 当指针,单个分片受 1 MB 与 Pages 全站 1 GB(留余后 900 MB)上限约束。探针侧机制见 [probes-and-decay/01](../probes-and-decay/01-probe-family.md)。

**0008 给 `docs/plugins.json` 的截图字段加了内容版本,站点自身仍无 UI 消费面。** 每条 screenshot URL 的 `v` 参数来自探针应答的 ETag(经 `lib/screenshot-bust.mjs` 折为 12 字符),解决门店 `images.weserv.nl`(`max-age=31536000`)换图不换路径时的缓存粘滞。完整流向:`probe-screenshots.mjs` 写 `data/screenshots-declared.json` 与 `data/screenshots-live.json`(cache-only,`.gitignore:23-24`,**0009 起拥有独立 `screenshots-v1-` workflow 缓存**)→ build-site 读 `verdicts`(`:421-422`)调用 `versionShots(shotsMap[e.url], verdicts)`(`:1637`)→ `docs/plugins.json`。首页/详情页/catalog/sitemap 全不含 screenshots(`grep -rn screenshots site/` 仅在 `about.*.html` 文本介绍里提及,无模板字段,`catalogPayload()` 无此字段)。

**第三个发布面是文档而不是页面。** `docs/index.json` 是 DSH 0.2.1 引入的 plugin market index(format 1),由 `@deepseek-ai/dsh-plugin-market-index`(host 端同一个 parser)校验,同一份字节走 Pages 根(`awesome-dsh-plugin.com/index.json`)与 npm 包 `dsh-plugin-catalog`(首页/分类页与两份 README 给的是 jsDelivr 地址,应对 host 15 s 取数预算)。**覆盖面只有 npm 条目**:需要包名、精确版本与发布时间三件套,纯 GitHub 条目在 format 1 里无表达式。

0002 新增与"发布面"并列的**监督面**:`.github/workflows/site-health.yml` + `scripts/check-site-health.mjs`(0009 为 **156 行**,0003 时 152、0004–0008 时 168)每天 07:23 核对线上站点条目数与 `data/plugins/` 文件数(容差默认 300),防 2026-09-09 → 09-25 那样 18 天静默冻结或 60 天无活动停定时任务。取数失败一律 exit 1。**取证点历经两次切换**:
- 0002:抓取首页 HTML 的 `/p/<slug>/` 链接;
- 0004:0003 首页窗口化后只剩 24 卡,导致每日误报,改抓 `/sitemap.xml` 按 slug 去重;
- **0009:改抓 `/catalog.json`**(`check-site-health.mjs:52-56`,`:121`)——因为 `sitemap.xml` 本轮改为**只收高信号可索引条目**(削减约 ~90% 尾部详情页),继续数 sitemap 会把尾页当成缺失。改数 `/catalog.json` 里 `data.items` 去重 `slug` 数后,预期值仍是本地 `--catalog-dir data/plugins`,既覆盖全量详情页又顺带校验首页 `catalog.json` 可读可解析,但仍不核验各分类 `catalog.json`、`index.json`、`release-history/` 或单个详情页 HTML 是否实际返回 200。

**0006 给详情页 URL 加了一条编码规则(`slugHref`,`lib/terms.mjs:37-39`)**:slug 里的 `%`(如 monorepo 子目录带空格 → `%20`)是数据不是转义,插进 href 前由 `slug.replaceAll('%', '%25')` 二次编码,其余字符逐字节保留。0009 后调用点行号:卡片(`:596/:600`)、catalog `href`(`:654`)、指南实时审计表(`:769/:792`)、详情页 canonical/hreflang(`:1289/:1292-1293`)、相关插件(`:1352`)、语言切换按钮(`:1503`)、registry `page`(`:1589`)、sitemap `<loc>` 与 alternates(`:1777/:1780`);market-index 的 `homepage`(`lib/market-index.mjs:133`)与 giscus term(`termOf`,`lib/terms.mjs:42-44`,调用点 `:1365`)不变。

## 0009 的改动

本轮是 0003 窗口化重构以来 `site-surface` 最大的一次变更:`scripts/build-site.mjs`(+504/−34,1325→1795 行)、`scripts/check-site-health.mjs`(+13/−25,168→156 行)、`.github/workflows/build-site.yml`(+29/−0,366→395 行)、`site/` 整目录 10 个文件发生变更(新增 4 个、改写 6 个,净增 1,648 行),另 `scripts/download-window.mjs`(+68,16→84 行)配合双源下载量汇总。

### 一、SEO 索引准入门禁、AdSense 严格限定原创页与 `ItemList` 截顶

1. **`isIndexablePlugin(e)` 索引门禁(`:1280-1283`)**:先在 `f3e312235` 试设 `stars>=3 || downloads>=50 || hasScreenshots`,随后 `f6e573f9b` 据 2026-12-11 线上目录实测(0-star npm 包受镜像与扫描 bot 影响,月下载中位数约 ~1,100、p95 ~3,248)抬升至 `(e.stars ?? 0) >= 15 || (e.downloads ?? 0) >= 5000`。注释估计保留约 ~1,500 高活跃插件进入索引(sitemap 缩减约 ~90%);其余尾部详情页照常产出静态 HTML、站内搜索与直链可达,仅在 `<head>` 输出 `<meta name="robots" content="noindex, follow">`(`:1494`)并不写入 `sitemap.xml`(`:1776`)。同样,23 个分类页中只有 **8 个旗舰分类**(`FLAGSHIP_CATS`:`ui`、`tools`、`session`、`workflow`、`dev`、`model`、`memory`、`theme`,`site/guides-content.mjs:12-21`)可索引并进 sitemap(`:1733`,`:1758`),其余 15 个细分类页标 `noindex, follow`(`:968`)。
2. **AdSense 收紧至纯原创编辑面(`2fa7741da`)**:
   - **投放 `adHead()`**:首页(`:922`)、8 个旗舰分类页(`:988`)、`/guides/` 聚合页(`:1090`)、10 篇指南正文(`:1172`)。
   - **不投放**:**全部插件详情页**(无论是否 indexable!`:1505-1508` 直接 `.replaceAll(AD_HEAD_TOKEN, () => '')`,注释明言详情页嵌入第三方 GitHub README,故意不放广告)、15 个细分类页(`:988`)、`/about/` 与 `/privacy/`(`privacy-template.html` 无 `__AD_HEAD__` token)。`site/privacy.{en,zh}.html:35` 已同步如实声明该页面范围。
3. **`ItemList` 截顶与 AdSense 前置(`35dcd711c`)**:`JSONLD_TOP = 50`(`:506`),首页(`:529`)与分类页(`:939`)的 `ItemList.itemListElement` 仅列下载排名前 50(而 `numberOfItems` 仍报真实总数 `N` / `list.length`),解决 15,000+ 条目全量内联把首页 HTML 撑过 2.1 MB、把 AdSense 脚本挤出 Google 验证扫描预算的问题;同时把 `__AD_HEAD__` 提升到 `<head>` 顶部(`<meta name="description">` 正下方:`template.html:8`、`detail-template.html:9`、`guide-template.html:9`)。

### 二、`site/` 扩张与原创指南 / GEO 体系

1. **`site/` 新增 4 个文件**:`about.en.html` / `about.zh.html`(各 28 行,复用 `privacy-template.html` 与新增的 `renderProsePage()` `:1007-1051`)、`guide-template.html`(204 行,28 个唯一 token)、`guides-content.mjs`(1,034 行)。
2. **10 篇双语原创指南与 GEO 结构化数据**:`guides-content.mjs` 导出 `FLAGSHIP_CATS`、`CAPABILITY_LABELS`(10 项能力标签)、`CATEGORY_INTROS`(8 个旗舰分类导言)、`GUIDES`(10 篇双语长文,涵盖选型、发布、安全模型、npm vs GitHub/tarball、Skill/Tool 架构、monorepo、分类图谱、新手装机单,以及 `3dcd0d393` 新增的 **`best-dsh-plugins-2026`** 与 **`dsh-route-admission-and-023-migration`**)、`GUIDE_FAQS`(全部 10 篇各 3 组双语 FAQ)。
   - **4 个构建期实时审计注入块**(`expandGuideBody()` `:829-835`):`buildLiveEcosystemStatsTable`(`:732-759`,生态分发与能力扫描统计)、`buildLiveCategoryBenchmarkTable`(`:761-780`,23 类收录/npm 占比/代表插件)、`buildLiveTopPlugins2026Table`(`:782-803`,8 旗舰类各前 3)、`buildLiveStarterStackCtas`(`:805-827`,3 套预设 `?stack=...&stackOnly=1` 装机单按钮)。
   - **GEO Schema**:`datasetJsonld()`(`:508-522`,CC0-1.0,指向 `/plugins.json`,挂载在首页 `:523-530` 与 `/guides/` 聚合页 `:1061-1075`)、每篇指南正文的 `Article` + `BreadcrumbList` + `FAQPage` 三段 JSON-LD(`:1125-1155`)及折叠 FAQ 区块(`renderFaqSection` `:837-845`)。
   - **站内导流带**:首页插入 4 篇精选指南(`FEATURED_GUIDE_SLUGS`,`:722-727`,`buildHomeEditorialBand` `:847-870`),8 旗舰分类页插入对应导言(`buildCategoryEditorialBand` `:872-882`)。

### 三、详情页能力审计卡、可分享 `?stack=...` 装机单、`dshmarket.com` 互链与旧缺陷修复

- **能力数据首次进入站内 UI**:详情页新增 `__P_AUDIT_SECTION__`(`:1426-1474`),消费 `capabilitiesMap[e.url]` 与 `CAPABILITY_LABELS`,展示分发源、能力 chips、剔除泛化组合告警 `reads credentials/secrets AND has network access` 后的 `redLines`(`:1442`)、扫描日期,以及"复制审计摘要链接"与"加入装机单"按钮。
- **可分享 `?stack=...` 装机单**:列表卡片(SSR `:603`、虚拟列表 `template.html:922-928`)新增 `+ Stack` 按钮,`template.html:392-406` 新增 `#stackBar`(最多 12 个插件 `STACK_LIMIT = 12`,一键复制 `&&` 安装命令/分享链接/分享文案,全态编码在 URL query,零 cookie/localStorage,不破坏隐私页承诺)。
- **`dshmarket.com` 指南直链**:详情页 `links`(`:1339-1346`)新增 `MARKET_ORIGIN = 'https://dshmarket.com'`(`:1279`)的三条按语言拼接直链(`${marketBase}install/`、`guides/permission-labels/`、`categories/${e.cat}/`)。
- **0004 分类页 `__INDEX_LINE__` 缺陷已修复**:`f3e312235` 在分类页替换链补上 `.replaceAll('__INDEX_LINE__', () => indexBuilt ? INDEX_LINE : '')`(`:985`),终结 0004–0008 的字面残留问题。
- **`docs/plugins.json` 双源下载量分拆字段(`413e53fda`)**:`:1608-1613` 在 `downloadsMap[e.url]` 同时含安全整数 `npm` 与 `npmmirror` 时条件输出 `downloadsNpm` 与 `downloadsNpmmirror`(`downloads` 为合并总计)。

### 四、`check-site-health.mjs` 改数 `/catalog.json` 与 `build-site.yml` 专用截图缓存

- **健康检查切源(`check-site-health.mjs:52-56`,`:121`)**:从解析 `/sitemap.xml` 切到解析 `/catalog.json` 的 `data.items` 去重 `slug` 数,适配精简后的 sitemap。
- **专用 `screenshots-v1-` 缓存(`build-site.yml:174-180`,`:231-234`,`:278-279`,`:297-304`,`#22117`)**:为 `data/screenshots-declared.json` + `data/screenshots-live.json` 建立独立 `actions/cache/restore@v4` + 条件 `actions/cache/save@v4`(`steps.build.outputs.screenshots_probed == '1'`);targeted 模式下若缓存未命中则回退执行 `probe-screenshots.mjs`,避免定向刷新向 npm 发布被清空作者声明截图的 `plugins.json`。fork 门(`build-site.yml:84`)原样保留,本 fork 合并后仍只允许手动 dispatch。

## 历史基线留档(0007 / 0008 要点)

(下述历史机制在 0009 均保持有效;行号已随 0009 整体后移,现行行号见下方速查表。)

- **0008 截图 URL 内容版本化 + Pages artifact 可见性等待 + `target_repo` 通道**:`lib/screenshot-bust.mjs`(96 行)按 `data/screenshots-live.json` 中的响应 ETag 派生 `?v=<12字符>` 注入 `docs/plugins.json`(`versionShots`,现 `:1637`);`build-site.yml` 在 `upload-pages-artifact@v3`(`:305`)与 `deploy-pages@v4`(`:335`)之间执行 10s settle + 连续两次 API 可见轮询(90s 超时只告警不失败,`:314-333`);`target_repo` 定向刷新只跑 npm+readmes(不设 `probed=1`),并由 0009 的 `screenshots-v1-` 缓存补齐了 0008 遗留的截图丢失问题。
- **0007 Release 历史分片 + tarball `-w` + fork 门**:`data/updates.json` 的 `$releaseHistoryV1` 经 `publishReleaseHistory()`(现 `:1690`,实现 `lib/release-history.mjs:111-144`)拆成 `docs/release-history/v1/<owner>/<repo>.json`(单文件 ≤1 MB、≤256 条、总预算 `900_000_000 − currentBytes`,只写不删),`docs/updates.json` 仅写 `releaseHistory: true` 指针并给纯历史仓补行(`:1698-1710`,分片树不上 npm);`releaseTarballCmd()`(现 `:454-457`)统一给 tarball 命令加 `-w`;`build-site.yml:84` 的 `if: github.repository_owner == 'awesome-dsh-plugin' || github.event_name == 'workflow_dispatch'` 令本 fork(`ethan-jiang-1`)不再自动构建部署,工作区无 `docs/`(`.gitignore:9`)且所有 cache-only 边车仅活在 CI 缓存中。

## 行号速查(0009 基线 `edb224dca`,当前 checkout)

| 位置 | 行号 |
|---|---|
| `guides-content.mjs` import / `versionShots` / `release-history` | `build-site.mjs:19` / `:24` / `:26` |
| `ADSENSE_CLIENT` / `adHead()` / `AD_HEAD_TOKEN` | `:82` / `:83-86` / `:91` |
| `parseReadme()` / `ordered` / `N` | `:110-131` / `:174` / `:175` |
| `buildMarketIndex` / `docs/index.json` 写盘 | `:191-192` / `:196` |
| `verdicts` 顶层读取 / 截图合并与死图剔除 | `:421-422` / `:423-452` |
| `releaseTarballCmd()` / `e.cmdTarball` / `e.version` / `e.slug` | `:454-457` / `:472` / `:489` / `:494` |
| `JSONLD_TOP = 50` / `datasetJsonld()` / 首页 `jsonld`(**0009 新**) | `:506` / `:508-522` / `:523-530` |
| `byDownloads` / `FALLBACK_CARDS = 24` / `cardCmd()` | `:549-554` / `:560` / `:569-571` |
| `buildRows()` / 卡片 `href` / `+ Stack` 按钮 | `:575-617` / `:596,:600` / `:603` |
| `catalogPayload()` / catalog `href` / `catalogHref()` | `:630-658` / `:654` / `:662-665` |
| `INDEX_LINE` / `FEATURED_GUIDE_SLUGS` | `:715-719` / `:722-727` |
| 4 个实时审计注入函数 + `expandGuideBody` + `renderFaqSection`(**0009 新**) | `:732-845` |
| `buildHomeEditorialBand` / `buildCategoryEditorialBand`(**0009 新**) | `:847-870` / `:872-882` |
| 首页循环(`__INDEX_LINE__` `:919` / `adHead` `:922` / `catalog.json` `:926`) | `:886-928` |
| 分类页循环(`flagship` `:947` / `noindex` `:968` / `__INDEX_LINE__` `:985` / `adHead` `:988`) | `:942-1001` |
| Prose 页 `/privacy/` & `/about/`(`renderProsePage`,无 AdSense) | `:1006-1051` |
| 原创指南 `/guides/` 聚合页 + 10 篇正文(`Article`+`FAQPage`+`adHead`,**0009 新**) | `:1054-1197` |
| `renderReadme()` | `:1213-1270` |
| `MARKET_ORIGIN` / `isIndexablePlugin(e)` / `indexableEntries`(**0009 新**) | `:1279` / `:1280-1282` / `:1283` |
| 详情页循环 / `dshmarket` 指南链 / 能力审计卡 / token 填充(`AD_HEAD` 恒空 `:1508`) | `:1285-1523` / `:1339-1346` / `:1426-1474` / `:1476-1518` |
| 孤儿详情页清理 / Atom feeds | `:1527-1545` / `:1547-1567` |
| registry 对象 / `downloadsNpm*` / `versionShots` / `plugins.json` 写盘 | `:1571-1640` / `:1608-1613` / `:1637` / `:1641` |
| `readmes.json` 块 / `updates.json` + `publishReleaseHistory` 块 | `:1652-1674` / `:1682-1713` |
| `PRIVACY/ABOUT/GUIDES_LASTMOD` / `FLAGSHIP_CAT_LIST` / `sitemap.xml` / `count.json` | `:1722-1733` / `:1738-1783` / `:1791-1793` |
| `FLAGSHIP_CATS` / `CAPABILITY_LABELS` / `CATEGORY_INTROS` / `GUIDES` / `GUIDE_FAQS` | `site/guides-content.mjs:12` / `:23` / `:66` / `:165` / `:913` |
| 健康检查 `countLivePages` / `/catalog.json` 抓取(**0009 改**) | `scripts/check-site-health.mjs:52-56` / `:121` |
| `slugOf` / `slugHref` / `termOf` | `scripts/lib/terms.mjs:22` / `:37-39` / `:42-44` |
| `HISTORY_CACHE_KEY` / `catalogRepo()` / `publishReleaseHistory()` | `scripts/lib/release-history.mjs:7` / `:14-18` / `:111-144` |
| `etagToken` / `withContentVersion` / `versionShots` | `scripts/lib/screenshot-bust.mjs:47-51` / `:68-81` / `:93-95` |
| fork 门 / env / validate / 测试步 | `.github/workflows/build-site.yml:84` / `:86-89` / `:102-103` / `:111` |
| 四层缓存(`probe-data-v2` / `downloads-v1` / `updates-v1` / `screenshots-v1` **0009 新**) | `build-site.yml:124-132` / `:155-159,:291-296` / `:164-168` / `:174-180,:297-304` |
| targeted 分支(含截图缓存未命中回退 `:231-234`) / 常跑探针守卫 | `build-site.yml:223-234` / `:267-288` |
| `upload-pages-artifact` / 可见性等待 / `deploy-pages` / 双 npm publish | `build-site.yml:305-307` / `:314-333` / `:334-353` / `:378-395` |

## 本专题最重要的一个架构事实

**build-site 的花名册来源是 README,不是 YAML;但 README 本身已降级为生成物。** 它逐行正则解析两份 README 得到条目集合(`parseReadme`,build-site.mjs:110-131);YAML 只被读来补三样东西——条目文件路径(`:51`)、门店图 `icon`(`:52-56`)、tarball 映射(`:57-67`)——再加 0004 的市场索引(`:191-192`)。0001 起投稿改为 **yml-only**(#3832/#4004):人工编辑点只有 `data/plugins/*.yml`;README 由 `sync-readme.yml` 在 merge 后由 bot 于 main 上重生成并提交(`sync-readme.yml` 的 `contents: write`——全仓库唯一向 main 写入的 workflow,0007 给它加了 fork 门,没动生成逻辑)。`pr-check` 的 `generate-readme --check` 守卫仍在但语义收窄:**只拦截"PR 自己手改 README 且与 yml 不符"**(`pr-check.yml:210`);yml-only PR(现在的常态)不经过它。完整因果链变为:

```text
data/plugins/*.yml ──(PR, yml-only)──▶ merge ──sync-readme.yml bot commit──▶ README.md/README.zh.md ──parseReadme──▶ site/docs/*
   (唯一人工编辑点)                                    (bot 生成的中间投影)                    (生成物 ×2:页面+数据)
```

0004 给这条链加了**第二条取数路径**:市场索引不经 `parseReadme`,直接 `readEntries()` 读 `data/plugins/*.yml`(`:191`)。于是索引是站上第一个"跳过 README 投影"的产物:yml-only PR 刚 merge、bot 还没再生 README 的窗口里,索引已经列出新条目,而每条记录的 `homepage` 指向 `${ORIGIN}/p/<slug>/`——那一页要等下一次构建才存在(推断,未实测;窗口通常被 `workflow_run` 触发的那次构建关掉)。0007 的 release-history 块走的是 `ordered`(README 投影),所以它**没有**跳过 README。

0002 补上这条链上刚被发现的**断点**:bot 用默认 `GITHUB_TOKEN` 提交不会触发 `push`,所以站点会永远慢一个 merge。修法是 `build-site.yml` 增加 `workflow_run` 触发(`:36-38`),同时把探针开关从"排除 push"改成**事件白名单**(`build-site.yml:213-222` 的 `case`:schedule → 全量、dispatch 看 `skip_probes`、其余置空)。**0007 的 fork 门(`build-site.yml:84`)把这条修复在 fork 上一并废掉**:`workflow_run` 在本 fork 上连 job 都进不去。

一份数据、多次投影仍在(页面 / catalog / 市场索引 / Release 分片),其中索引不经过 README,也就不受 sync-readme 那次 bot 提交的时延约束。

## 正文

- [01 · build-site 主干与部署链](./01-build-site.md)
- [02 · 模板契约与 locales 体系](./02-templates-locales.md)

## 待回答的问题

- [x] 详情页一插件一 HTML 还是 SPA → 每插件每语言一个静态 index.html(`docs/p/{slug}/`、`docs/zh/p/{slug}/`),模板见 [02](./02-templates-locales.md)
- [x] locales 支持几种语言 → 仅 en/zh;首元素为 default(`x-default`,serve at `/`)
- [x] build-site 在 CI 哪一步、产物推到哪 → 见 [01](./01-build-site.md) §部署链
- [ ] 第三种语言的最小接入成本(**0009 后增至至少七处**:`locales.mjs` 含 `giscusLang`、`scripts/lib/entries.mjs:20` 的 `LOCALE_CODES`、`generate-readme.mjs` 的 `TOC_SHELL`、`site/privacy.<code>.html`、`site/about.<code>.html`、`site/guides-content.mjs` 中全部 10 篇指南/30 组 FAQ/8 旗舰分类导言/10 能力标签、`assets/` 中 banner/og 两图,评估待做)
- [ ] **0002 / 0009**:`tolerance=300` 是否仍够兜住目录日增,以及 `check-site-health.mjs` 改读 `/catalog.json` 后仍只验证条目总数与首页 catalog 可解析——不能识出"页面内容冻结"、分类 `catalog.json` 缺失、`index.json` 缺失或单个 `/p/<slug>/` HTML 404
- [ ] **0004**:索引的覆盖面天然只有 npm 那一半;剩下的一半要等 format 1 支持 Git 版本的 commit SHA(本仓库目前不记录),评估时不要把它当成"索引落后"
- [ ] **0004**:`docs/index.json` 仍搭 `dsh-plugin-catalog` 的车(自立包需先在 npmjs 人工建包),代价是每次 catalog 下载多 +684 KB gzip("拆出去才是终态");拆出去的收益/成本未评估
- [x] **0004 线上已确认 → 0009 已修复**:分类页曾原样输出字面 `__INDEX_LINE__`;commit `f3e312235` 已在分类页替换链补上 `.replaceAll('__INDEX_LINE__', ...)`(`build-site.mjs:985`),缺陷闭合
- [ ] **0007**:`docs/release-history/` 树没有清理路径(`publishReleaseHistory` 只写不删);CI 干净 checkout 下无害,但本地增量构建会留下已下架仓的分片并被 `currentBytes` 重复计入(未实测)
- [ ] **0007**:预算 `900_000_000 − currentBytes` 在站点总字节超 900 MB 时会变负数、所有分片被 `skipped`;当前 `docs/` 实际体积无法本地测量(工作区无 `docs/`,gitignored),余量未知
- [ ] **0007**:分片文件只有 `{repo, complete, releases}` 三字段,消费方需靠 `docs/updates.json` 的 `releaseHistory: true` 推路径;是否已被 dsh-market 采用待验证
- [ ] **0007 / 0009**:`scripts/` 15 个测试文件中仍有 **7 个未接入任何 CI workflow**(见 [01](./01-build-site.md) §测试接线与未接线名单),含 `release-history.test.mjs`、`card-install-command.test.mjs`、`market-index-collisions.test.mjs` 等
- [x] **0008 → 0009 已修复**:targeted dispatch 轮曾因跳过 `probe-screenshots.mjs` 且无截图缓存导致丢作者声明截图与 `v` 参数;0009 commit `15f3b555d`(`#22117`)新增 `screenshots-v1-` 缓存与未命中回退探针(`build-site.yml:174-180`,`:231-234`,`:297-304`),缺陷闭合
- [ ] **0008**:`v` 参数的实际覆盖率与 ETag 跨 host 稳定性无本地证据(screenshots-live.json 仅活在 CI 缓存中,UNVERIFIED)
- [ ] **0008**:可见性等待是 best-effort(90s 超时照常 deploy),"Found 0 artifact(s)" 只是概率被压低、未消除
- [ ] **0009 新增**:`isIndexablePlugin(e)`(`stars >= 15 || downloads >= 5000`)在真实 CI 缓存上的实际放行数(注释估 ~1,500)无法从提交版旧快照(`data/stars.json` 1,440 条 + `data/downloads.json` 624 条,仅命中 161 条)本地复算,需查线上 `sitemap.xml` 或构建日志(UNVERIFIED)
- [ ] **0009 新增**:详情页审计卡(`:1442`)主动滤掉了 `reads credentials/secrets AND has network access` 这条 redLine 文本,而 `docs/plugins.json` 的 `capabilityRedLines` 原样保留——双面口径有意分化(防常规联网+API Key 工具满屏红警)还是临时补丁,待与 dsh-market 端核对
