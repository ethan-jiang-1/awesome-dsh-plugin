# 01 · build-site 主干与部署链

`0005 零 diff;0006 有实质改动;0007 有实质改动;0008 有实质改动;0009 有大规模实质改动`;基线:`upstream@edb224dca`(merge `1afbefebd`,2026-12-19,目录 **16,390** 条)。行号 = `scripts/build-site.mjs`(**1795 行**,1174→1256→1291→1296→1317→1325→1795)除注明外。0009 相对 0008 为 **+504/−34(净 +470 行)**,`.github/workflows/build-site.yml` 为 **366→395 行(+29)**,`scripts/check-site-health.mjs` 为 **168→156 行(+13/−25)**,`scripts/download-window.mjs` 为 **16→84 行(+68)**,`site/` 顶层 7→11 文件(新增 `about.{en,zh}.html`、`guide-template.html`、`guides-content.mjs`,并改写其余 6 个模板/文案文件)。下文标出的都是本轮在 checkout 上核过的当前行号。最近核验:`edb224dca`。

0001 核心变更:README 生成归属重构(sync-readme.yml)、AdSense/Giscus 注入、并发组拆分、added-date 双账本、plugins.json 新增 version。0002 核心变更:能力披露三字段进 plugins.json、下载窗口显式化、added-date 加"改写不算新增"守卫、slug/giscus term 大小写修复、site-health、`workflow_run` + 探针白名单。0003(#6105):首页/分类页改为首 24 卡片 SSR,其余从带 hash URL 的 JSON catalog 虚拟窗口化加载,同时提供 no-JS 与 fetch-failure 回退。0004:新增市场索引产物(`docs/index.json`,用 host 端同一个 parser 校验)、卡片安装命令补上 tarball 一级(#7752)、`skip_probes` 手动部署路径、CI 用 npmjs 覆盖 lockfile 里的 npmmirror 源。0006(+31/−9):全站 href 改走 `slugOf` 之后的 `slugHref()`;读 cache-only 边车 `data/releases.json`,GitHub-only 条目的 `version` 用 release-manifest 兜底;registry 新增 `starsCheckedAt` 与 release 元数据四字段;`lib/market-index.mjs` 新增 npm 名占用仲裁。0007(+24/−3):Release 历史拆为每仓静态分片(`docs/release-history/v1/<owner>/<repo>.json`),`docs/updates.json` 只留 `releaseHistory: true` 指针;tarball 安装命令补 `-w`(`releaseTarballCmd()`);`build-site.yml` 加 job 级 fork 门。0008(mjs +12/−4;yml +69/−21):`docs/plugins.json` 的 `screenshots` 按探针 ETag 打 `?v=<12字符>`(`lib/screenshot-bust.mjs`);`upload-pages-artifact` 与 `deploy-pages` 之间插入 Pages artifact 可见性等待;dispatch 新增 `target_repo` 定向刷新通道。**0009(mjs +504/−34;yml +29;health +13/−25;site/ 新增 4 文件):① SEO 准入门禁 `isIndexablePlugin(e)`(`stars >= 15 || downloads >= 5000`,过滤 npm 镜像 bot 噪声),非 indexable 尾页与 15 个细分类页标 `noindex, follow` 并移出 sitemap;AdSense 收紧至纯原创页(首页 + 8 旗舰分类 + 指南聚合 + 10 篇指南,全部详情页与 about/privacy 不投放);`ItemList` JSON-LD 截顶前 50 + AdSense 标签提升到 `<head>` 顶部;② 新增 `/about/`、`/guides/` 与 10 篇双语原创指南(含 `best-dsh-plugins-2026` 与 `dsh-route-admission-and-023-migration`),注入 GEO `Dataset`/`FAQPage` JSON-LD 与 4 个构建期实时审计表/CTA;③ 详情页新增能力审计卡(`__P_AUDIT_SECTION__`)与 `dshmarket.com` 指南直链,列表页新增纯 URL-query 可分享 `?stack=...` 装机单,修复 0004 分类页字面 `__INDEX_LINE__` bug,`plugins.json` 增补 `downloadsNpm`/`downloadsNpmmirror`;④ `check-site-health.mjs` 改读 `/catalog.json`;⑤ `build-site.yml` 新增独立 `screenshots-v1-` 缓存(`#22117`)防止 targeted 刷新丢失作者声明截图。**

## 阶段流水

1. **常量与资产**(`:28-91`):`ORIGIN='https://awesome-dsh-plugin.com'` 硬编码(`:28`);`site/assets/*` 平铺拷进 `docs/` 根(`:34-35`;CNAME、robots.txt、badge.svg、logo.svg、双语 banner/og PNG、两个 woff2 字体子集、404.html、ads.txt);字体自托管的理由写在 `template.html:29-33`("a webfont request hands the visitor's IP to a third party on every page view")。YAML 读取补三项:`entryFiles`(`:51`)、`iconMap`(`:52-56`)、`tarballMap`(`:57-67`,剔除 `probe-tarballs.mjs` 确认 404 的死链)。广告块 `:82-91`:`ADSENSE_CLIENT` 取 `process.env`、`adHead()` 返回空串或一段 head 标签、`AD_HEAD_TOKEN = '__AD_HEAD__\n'`(`:91`,连换行一起替换,未设变量时与无广告构建逐字节相同)。顶层导入含 `guides-content.mjs`(`:19`)、`versionShots`(`:24`)、`release-history`(`:26`)。
2. **解析 README 花名册**(`:110-175`):`parseReadme`(`:110-131`)要求 en 分隔符 `-`、zh 分隔符 `—`(取自 `loc.sep`);五类 parity 失败全部置 `parityBroken` → `exit 1`(`:137-171`),"refusing to build (a silent drop would delist and delete pages)":同 locale 内 URL 重复 / 分隔符不符 / 某语言缺 URL / 同 URL 两语言分类不同(#343) / 只存在于另一语言。分类归属是**标题子串匹配**(`h[1].includes(loc.categories[id])`)。`ordered` 在 `:174` 按 `CAT_IDS`(23 类)重排,`N = ordered.length`(`:175`)。
3. **数据加载与派生**(`:183-495`):
   - `added-dates.json` 是人工拥有的**冻结基线**(2026-08-15 前固定),读入在 `:183`;缺失日期走**两本账 + 一条兜底**(README 账本 `:245-296` → 整仓 yml 账本 `:299-319` → 逐条 `firstAddedDate` `:331-360`;`scripts/lib/added-dates.mjs:15` 走 `git log --diff-merges=first-parent --no-patch --diff-filter=A`,取最旧)。三者都拿不到就 `exit 1`,拒绝盖章"今天"(`:361-367`)。
     - **0002 改写守卫**:同一 commit 同时 `-` 掉并 `+` 上同一 URL 视为**改写**,不再认领当天日期(`addedHere`/`removedHere` + `flush()`,`:270-284`);仅对被改写 URL 查整仓 `--name-only` yml 账本(`:299-319`,约 1.4s,不回填旧历史)。
     - 抽出 `lib/added-dates.mjs` 源于 #4756 线上事故(配 `scripts/added-dates.test.mjs`)。
   - **星数覆盖率地板** `STARS_MIN_COVERAGE = 0.66`(`:234-244`,`starsMap` 读入在 `:202`):未设 `SKIP_PUBLISH_CHECKS=1` 且覆盖率不足直接 throw(#1673 教训)。
   - **Release 元数据边车**(`:203`):`releasesMap` 读 `data/releases.json`(cache-only,`.gitignore:17`,无发布地板),每条目 `e.releaseMetadata = releaseMetadataFor(e, releasesMap[e.url])`(`:474`),registry 发射时 `...e.releaseMetadata` 条件展开(`:1606`)。
   - **下载窗口显式化与双源汇总**(`scripts/download-window.mjs`,0002 时 16 行 → **0009 扩至 84 行**):月下载使用显式 UTC 30 天窗口(昨日起回溯 29 天)并拒收失配或非法响应(#5309);0009 commit `413e53fda` 扩展为同时拉取 `npmjs.org` 与 `npmmirror` 30 天下载量并合并总计,写入 `data/downloads.json` 的 `downloads`/`npm`/`npmmirror`。配套 `scripts/download-window.test.mjs` 挂在 `build-site.yml:111`。
   - **截图校验与版本化**(`:379-452`):`SCREENSHOT_HOSTS` 白名单 4 个 GitHub 域(`:379-384`),key 必须精确匹配已列条目、1–8 张、超限 `exit 1`。三方合并:`data/screenshots-declared.json`(作者仓声明,`:431-441`) > legacy `data/screenshots.json`;live verdict 仅剔除 `ok: false`(404/410,`:443-451`),全死删整个字段。0008 起 `verdicts`(`data/screenshots-live.json`)提到模块顶层读取(`:421-422`),供发布步 `versionShots()`(`:1637`)给 URL 附 `?v=<12字符 ETag>`。
   - **slug 规则**(`:494`):`slugOf()` 在 `scripts/lib/terms.mjs:22`;0006 新增 `slugHref()`(`terms.mjs:37-39`)把 `%` 二次编码为 `%25`。0009 当前调用点:卡片(`:596/:600`)、catalog `href`(`:654`)、指南实时表(`:769/:792`)、详情页 canonical/hreflang(`:1289/:1292-1293`)、相关插件(`:1352`)、语言切换(`:1503`)、registry `page`(`:1589`)、sitemap `<loc>` 与 alternates(`:1777/:1780`)。discussion term 走的 `termOf`(`terms.mjs:42-44`,调用点 `:1365`)不变。
   - **市场索引**(`scripts/lib/market-index.mjs` 171 行 + `scripts/build-index.mjs` 55 行):`buildMarketIndex()` 直接 `readEntries()`(yml,**不走 README**)、`data/npm-map.json` 与 `site/locales.mjs` 生成 format 1 文档,经 host 同款 `parseMarketIndex` 校验,`:191-196` 写入 `docs/index.json`(压缩输出以适配 host 15 s 预算)。收录条件:npm 包名 + 精确版本 + 整数 `publishedAt`;0006 新增 `claimed` Map npm 名占用仲裁(`lib/market-index.mjs:147-155`,先到先得,丢行不丢索引)。`homepage` 用 `slugHref`(`lib/market-index.mjs:133`)。0007/0008/0009 均零 diff。
   - **Release 历史缓存**(`:1684`):`const history = updates[HISTORY_CACHE_KEY] ?? {}`——寄生于 `data/updates.json`(`:1209` 读入)的内部键 `$releaseHistoryV1`。
4. **结构化数据、列表页、关于/隐私页、原创指南与详情页生成**:
   - **JSON-LD 截顶与 Dataset Schema**(`:506-530`):`JSONLD_TOP = 50`(`:506`),`snapshotDate` 取最新 `added`(`:507`),`datasetJsonld(url)`(`:508-522`)声明 CC0-1.0 与 `/plugins.json` 分发地址;首页 `jsonld` 输出 `[ItemList(top 50, numberOfItems: N), Dataset]`(`:523-530`),分类页 `catJsonld` 输出 `ItemList(top 50, numberOfItems: list.length)`(`:931-941`)。
   - **排序、回退卡与 catalog**(`:549-665`):`byDownloads`(`:549-554`)与 `template.html:541-547` 互锁;`FALLBACK_CARDS = 24`(`:560`);`cardCmd()`(`:569-571`)按 `npm > cmdTarball(-w) > cmdGit` 取值,SSR 卡(`:579`)、catalog(`:653`)、`plugins.json.install`(`:1625`)三处同源;`buildRows()`(`:575-617`)本轮为每张卡增加 `.stack-btn`(`:603`);`catalogPayload()`(`:630-658`)与 `catalogHref()`(`:662-665`,SHA-256 前 8 位 `?v=`)输出首页全量与各非空分类专属 `catalog.json`。
   - **实时审计表与编辑带**(`:722-882`):`FEATURED_GUIDE_SLUGS`(`:722-727`)选 4 篇放首页;4 个 `buildLive*` 函数(`:732-827`)在构建期把真实目录统计、23 类基准、8 旗舰类前 3 与 3 套预设 `?stack=...&stackOnly=1` 装机单 CTA 展开进指南正文(`expandGuideBody` `:829-835`);`renderFaqSection`(`:837-845`)渲染折叠 FAQ;`buildHomeEditorialBand`(`:847-870`)与 `buildCategoryEditorialBand`(`:872-882`)填充 `__EDITORIAL_BAND__`。
   - **首页循环**(`:886-928`)与**分类页循环**(`:942-1001`,空分类跳过):首页注入 `__EDITORIAL_BAND__`(`:908`)、`__INDEX_LINE__`(`:919`)、`adHead()`(`:922`),`__ROBOTS__` 置空(`:898`)。分类页按 `flagship = FLAGSHIP_CATS.has(id)`(`:947`)分流:8 个旗舰分类页不设 `noindex`、注入对应导言(`:978`)并允许 `adHead()`(`:988`),其余 15 个细分类页输出 `<meta name="robots" content="noindex, follow">`（`:968`）且不放导言与 AdSense。**0009 顺带在 `:985` 补上 `.replaceAll('__INDEX_LINE__', () => indexBuilt ? INDEX_LINE : '')`,彻底修复 0004–0008 分类页字面残留 `__INDEX_LINE__` 的线上缺陷。**
   - **Prose 页(`/privacy/` 与 `/about/`,`:1006-1051`)**:统一经 `renderProsePage()` 复用 `site/privacy-template.html`,缺正文文件直接 `exit(1)`(`:1008-1011`),**不加载 AdSense**。
   - **原创指南(`/guides/` 聚合页 + 10 篇正文,`:1054-1197`)**:复用 `site/guide-template.html`,均投放 `adHead()`(`:1090`,`:1172`);聚合页输出 `CollectionPage` + `Dataset` + `BreadcrumbList`(`:1061-1075`),单篇输出 `Article` + `BreadcrumbList` + `FAQPage`(`:1125-1155`),正文经 `expandGuideBody` 注入实时数据(`:1189`),尾部按环形索引附后 3 篇作延伸阅读(`:1157-1161`)。
   - **详情页循环(`:1285-1523`)与孤儿清理(`:1527-1545`)**:每插件每语言一页。`isIndexablePlugin(e)`(`:1280-1282`)按 `(e.stars ?? 0) >= 15 || (e.downloads ?? 0) >= 5000` 判定,非 indexable 写入 `noindex, follow`(`:1494`);**全部详情页清空 `AD_HEAD_TOKEN`**(`:1505-1508`)。新增能力审计卡 `auditSection`(`:1426-1474`)与 `dshmarket.com` 三条指南链(`:1343-1345`)。孤儿目录清理(`:1527-1545`)按小写 `liveSlugs` 移除已下架详情页。
5. **README 渲染**(`renderReadme` `:1213-1270`):Marked + heading depth+1(cap 6)、相对链接基于 raw base 解析;`renderer.html` 返回空串——**详情页正文里裸 HTML 全部丢弃**;图片必须过 `SCREENSHOT_HOSTS`(允许 `data:`),丢图后循环清理空 `<a>`/`<p>`(`:1260-1265`)。多语言选择按 `LOCALES` 顺序回退(`:1405-1411`),兼容旧无 key 结构,语言不匹配时提示 `P_README_ONLY` 并在包裹 div 标真实 `lang`(`:1415-1420`)。
6. **数据产物**:

| 产物 | 内容 | 关键点 |
|------|------|--------|
| `docs/plugins.json` | 完整注册表(name/owner/url/page/category/desc/npm/version/tarball/stars/starsCheckedAt/releaseMetadata/downloads + downloadsNpm/downloadsNpmmirror + downloadsStart/downloadsEnd/downloadsCheckedAt + capabilities/capabilityRedLines/capabilityCheckedAt + install/added/icon/screenshots) | registry 对象 `:1571-1640`,写盘 `:1641`;`page` `:1589`、`tarball` absent 省略(`:1600`)、`version` `:489`/`:1603`、`starsCheckedAt` `:1605`、`...e.releaseMetadata` `:1606`、**0009 新增条件展开 `downloadsNpm`/`downloadsNpmmirror`(`:1608-1613`)**、能力三字段未扫描时整键省略(`:1620-1624`)、`install: cardCmd(e)` `:1625`、`icon` 缺省省略(`:1629`)、`screenshots: versionShots(shotsMap[e.url], verdicts)` `:1637`(含 `?v=<12字符 ETag>`)。updates 故意不并入。 |
| `docs/index.json` | 名单作为 DSH 插件市场索引(format 1):`format/title/description/metadata.categories/plugins[]` | 只收 npm 且该版本有整数 `publishedAt` 的条目;压缩输出(host 15 s 预算);写盘 `:196`,并随 `dsh-plugin-catalog` 发布到 npm/jsDelivr |
| `docs/count.json` | shields endpoint schema `{schemaVersion,label,message:N,color,cacheSeconds:300}` | README 徽章消费端;300 为 shields 下限(`:1791-1793`) |
| `docs/readmes.json` | 详情页正文源(locale→{md,base,blobBase}) | MB 级,仅 listed(`:1652-1674`) |
| `docs/updates.json` | 来自 `data/updates.json`(cache-only),仅 listed;0007 起只带 `releaseHistory: true` 指针,纯历史仓补 `{releaseHistory: true}`;`$releaseHistoryV1` 键永不泄漏 | KB 级压缩 JSON(`:1682-1713`,写盘 `:1710`);条目集合 = 有 update 行的仓 ∪ 有分片的仓 |
| `docs/release-history/v1/<owner>/<repo>.json` | 0007 新增:每仓 Release 历史分片 `{repo, complete, releases[]}` | 单文件 ≤1 MB、≤256 条、总预算 `900 MB − docs 现有字节`;只对 `catalogRepo()` 合法 github.com URL 发布;只写不删(`:1690`,实现 `lib/release-history.mjs:111-144`);**不上 npm** |
| `docs/feed.xml` ×2 | 按 `addedAt` 倒序 newest 30 条 | `:1547-1567` |
| `docs/catalog.json` ×2 | 首页全量卡片 catalog(en/zh 各一份) | `?v=<sha256前8位>` 固定 CDN 版本(`:926`);**0009 起根 `/catalog.json` 同时是 `check-site-health.mjs` 的取证源** |
| `docs/<locale>/<category>/catalog.json` | 每个有条目的分类页一份分类专属 catalog(23×2=46) | `:993`;缺失时交互退回首屏 24 张 SSR 卡 |
| `docs/sitemap.xml` | **0009 扩为 6 类 URL** + 全套 hreflang alternates | 首页(daily)、`/guides/`(weekly,`GUIDES_LASTMOD` `:1732`)、10 篇指南(monthly,`g.updated`)、**仅 8 个旗舰分类页**(daily,`FLAGSHIP_CAT_LIST` `:1733`)、`/about/`(yearly,`ABOUT_LASTMOD` `:1727`)、`/privacy/`(yearly,`PRIVACY_LASTMOD` `:1722`)、**仅 `indexableEntries` 详情页**(weekly,`e.added`);写盘 `:1738-1783` |

## 0009:索引准入门禁、原创指南体系、能力审计卡、截图缓存与健康检查切源

### 一、索引准入门禁(`isIndexablePlugin`)与 AdSense 原创面收紧

- **门禁公式**(`:1280-1283`):`(e.stars ?? 0) >= 15 || (e.downloads ?? 0) >= 5000`。动机写在 `:1271-1278`:2026-12-11 对线上目录的实测表明,即便 0-star npm 包也会因镜像与扫描 bot 拿到中位数 ~1,100(p95 ~3,248)的 30 天下载量,因此前一个提交(`f3e312235`)设的 `stars >= 3 || downloads >= 50 || hasScreenshots` 仍会放进数千低信号薄页。提高阈值后约 ~1,500 高活跃插件保留在 `sitemap.xml` 中(瘦身约 ~90%),其余尾页仍生成完整静态 HTML 且站内搜索与直链可达,仅在 `<head>` 放 `<meta name="robots" content="noindex, follow">`（`:1494`）。
- **AdSense 投放矩阵(最终口径,commit `2fa7741da`)**:
  - **允许投放**:首页(`:922`)、8 个旗舰分类页 `FLAGSHIP_CATS`(`:988`)、`/guides/` 聚合页(`:1090`)、10 篇原创指南正文(`:1172`)。
  - **禁止投放**:**全部插件详情页**(无论是否 indexable,`:1505-1508` 强制替换为空串,理由:嵌入第三方 GitHub README)、15 个非旗舰细分类页(`:988`)、`/about/` 与 `/privacy/`(`privacy-template.html` 无 `__AD_HEAD__` 占位符)。
- **`ItemList` 截顶与 AdSense 前置(`35dcd711c`)**:`JSONLD_TOP = 50`(`:506`)把首页/分类页 `ItemList.itemListElement` 截在前 50 名(保留 `numberOfItems` 真实总数),解决首页 HTML 超 2.1 MB 拖垮 Google 验证扫描预算的问题;所有含广告位模板将 `__AD_HEAD__` 移到 `<meta name="description">` 正下方(`template.html:8`、`detail-template.html:9`、`guide-template.html:9`)。

### 二、原创指南体系、GEO Schema 与 4 个实时审计表

- `site/guides-content.mjs`(1,034 行)提供 5 项导出:`FLAGSHIP_CATS` 8 类(`:12-21`)、`CAPABILITY_LABELS` 10 项(`:23-64`)、`CATEGORY_INTROS` 8 旗舰导言(`:66-163`)、`GUIDES` 10 篇双语长文(`:165-911`,含 `best-dsh-plugins-2026` 与 `dsh-route-admission-and-023-migration`)、`GUIDE_FAQS` 10×3×2 组双语 FAQ(`:913-1034`)。
- `expandGuideBody(body, loc)`(`:829-835`)在构建期替换四个模板占位符:`{{LIVE_ECOSYSTEM_STATS_TABLE}}`(`:732-759`)、`{{LIVE_CATEGORY_BENCHMARK_TABLE}}`(`:761-780`)、`{{LIVE_TOP_PLUGINS_2026_TABLE}}`(`:782-803`)、`{{LIVE_STARTER_STACK_CTAS}}`(`:805-827`),确保指南里的生态数字、分类基准与推荐装机单每次构建自动同步并带快照时间戳(`snapshotDate`)。
- GEO 结构化数据:`datasetJsonld()`(`:508-522`,CC0-1.0,绑定 `${ORIGIN}/plugins.json`)进入首页(`:523-530`)与 `/guides/`(`:1061-1075`);每篇指南正文携带 `Article` + `BreadcrumbList` + `FAQPage` 三段 JSON-LD(`:1125-1155`)。

### 三、详情页能力审计卡、可分享 `?stack=...` 与 `dshmarket.com` 互链

- **详情页审计卡(`:1426-1474`)**:消费 `capabilitiesMap[e.url]` 与 `CAPABILITY_LABELS`,展示分发方式、静态能力 chips、过滤 `reads credentials/secrets AND has network access` 后的 `redLines`(`:1442`)、扫描日期,以及"复制审计摘要链接"(`data-copy-text`)与"加入 DSH 装机单"(`?stack=<slug>&stackOnly=1`)按钮。
- **`dshmarket.com` 互链(`:1279`,`:1339-1346`)**:详情页 `links` 新增 3 条指向 `dshmarket.com` 对应语言路径的指南与分类实测链接(`install/`、`guides/permission-labels/`、`categories/${e.cat}/`)。
- **`?stack=...` 可分享装机单**:卡片新增 `.stack-btn`(`:603`),`template.html:392-406` 新增 `#stackBar`,上限 12 插件(`STACK_LIMIT = 12`),全部状态通过 URL query 传递,不写 cookie 或浏览器存储。

### 四、`check-site-health.mjs` 切读 `/catalog.json` 与 `#22117` 截图专用缓存

- **`scripts/check-site-health.mjs`(156 行)**:`:52-56` 的 `countLivePages(jsonText)` 解析 `/catalog.json`(`:121`)并统计 `data.items` 去重 `slug` 数量,取代 0004–0008 解析 `/sitemap.xml` 的逻辑(因为 `sitemap.xml` 现刻意仅保留可索引高信号子集)。
- **`.github/workflows/build-site.yml` 专用 `screenshots-v1-` 缓存(`#22117`,commit `15f3b555d`)**:
  - 原因:0008 的 `PROBE_TARGET_REPO` 定向刷新跳过 `probe-screenshots.mjs`,而 `data/screenshots-declared.json` 与 `data/screenshots-live.json` 是 cache-only 且不在 `probe-data-v2-` 里,导致定向刷新生成的 `docs/plugins.json` 丢掉全部作者声明截图并被推送到 npm。
  - 修法:增加独立 restore 步(`:174-180`,`actions/cache/restore@v4`,key `screenshots-v1-${{ github.run_id }}` / restore-keys `screenshots-v1-`,独立于 `probe-data-v2-` 防 `#1673` 连锁冷启动);targeted 分支在任一截图缓存文件缺失/为空时自动回退执行 `probe-screenshots.mjs` 并写 `screenshots_probed=1`(`:231-234`);常规分支跑完 `probe-screenshots.mjs` 同样写 `screenshots_probed=1`(`:278-279`);末尾条件保存 `Save screenshots cache`(`:297-304`,`if: steps.build.outputs.screenshots_probed == '1'`)。

## 历史机制速记(0007 / 0008 仍在运行的部分)

- **Release 历史分片(`:1682-1713` + `lib/release-history.mjs:111-144`)**:从 `data/updates.json` 读取 `$releaseHistoryV1`(`:1684`),仅在 history 非空时递归统计 `docs/` 现存字节(`:1687-1689`,此时不含后写的 updates/sitemap/count),以 `900_000_000 - currentBytes` 为总预算调用 `publishReleaseHistory()`(`:1690`),逐仓写 `docs/release-history/v1/<owner>/<name>.json`(单文件 ≤1 MB、≤256 条、`fallback ?? releases` 优先防扫描中途掏空、三条件判定 `complete`,只写不删)。随后两轮组装 `docs/updates.json`(`:1698-1710`,压缩输出):保留 listed 条目、有分片打 `releaseHistory: true`、纯历史仓补 `{ releaseHistory: true }`。`publish-updates.mjs:108` 只打包 `docs/updates.json`,**分片树不上 npm**。
- **tarball `-w` 命令(`:454-457`)**:`releaseTarballCmd(tarball)` 返回 `dsh plugin --profile web add -w "${tarball}"`,由 `e.cmdTarball`(`:472`)、`cardCmd()`(`:570`)、详情页 `cmds`(`:1334`)、`plugins.json.install`(`:1625`)四处共享。
- **截图 ETag 内容版本(`lib/screenshot-bust.mjs`,96 行)**:`etagToken()`(`:47-51`)去弱前缀/引号/非字母数字并截 12 字符(<8 弃用),`withContentVersion()`(`:68-81`)用 `searchParams.set('v', token)` 保留原 query,`versionShots()`(`:93-95`)在 `:1637` 唯一消费;无 ETag 或解析失败按原 URL 退化发布。
- **fork 门(`build-site.yml:84`)**:`if: github.repository_owner == 'awesome-dsh-plugin' || github.event_name == 'workflow_dispatch'`。本文件只有一个 job(`build`),因此本 fork(`ethan-jiang-1`)上 push、nightly cron、`workflow_run` 三条自动路径全跳过,仅手动 `workflow_dispatch` 可穿透。
- **Pages artifact 可见性等待(`build-site.yml:314-333`)**:位于 **`upload-pages-artifact@v3`(`:305-307`)之后、`deploy-pages@v4`(`:334-353`)之前**,10s 固定 settle 后最多 16 次每 5s 查 `gh api .../artifacts?name=github-pages --jq '.total_count'`,要求**连续两次 ≥1** 才放行;90s 超时只告警仍 `exit 0` 照常 deploy(best-effort 硬化,应对 455 MB artifact 读副本复制延迟引发的 "Found 0 artifact(s)")。

## 测试接线与未接线名单(0009 核验,共 15 个 `scripts/*.test.mjs`)

- **已接线(8 个独立测试文件)**:
  - `pr-check.yml`（`:216-242`）跑 **7 个**点名测试:`added-dates.test.mjs`、`capabilities.test.mjs`、`adopt-discussions.test.mjs`、`entries-path.test.mjs`、`npm-name.test.mjs`、`targeted-probes.test.mjs`、`screenshot-bust.test.mjs`。
  - `build-site.yml`（`:111`）跑 **2 个**测试:`download-window.test.mjs`、`targeted-probes.test.mjs`（与 `pr-check.yml` 共享 `targeted-probes.test.mjs`,故去重合计 8 个）。
- **未接线(7 个测试文件 + 1 个 CLI 门禁)**:
  1. `scripts/card-install-command.test.mjs`
  2. `scripts/github-statistics.test.mjs`
  3. `scripts/market-index-collisions.test.mjs`
  4. `scripts/probe-order.test.mjs`
  5. `scripts/probe-updates-graphql.test.mjs`
  6. `scripts/release-history.test.mjs`
  7. `scripts/release-manifest.test.mjs`
  - 另加无 workflow 调用的 CLI 门禁 `scripts/build-index.mjs --check`(注释自称 "CI gate")。两处 workflow 均未采用 `node --test` 通配。

## 部署链(build-site.yml,0009 起 395 行)

- **触发**:nightly cron `23 2 * * *`(`:5`) + `workflow_dispatch`(3 个输入:`probe_all`、`skip_probes` 布尔 + `target_repo` 字符串,`:6-21`) + `workflow_run` on "Sync READMEs from data/plugins" completed(`:36-38`,补 bot `GITHUB_TOKEN` 推送不触发 `push` 的断点) + `push` 到 `main`(`:39-40`,刻意不设 paths 过滤)。fork 门(`:84`)把四条触发在 fork 上统一挡掉,仅 `workflow_dispatch` 例外。双并发组(`:75-77`):`build-site-push` / `build-site-probe`——push(含 `workflow_run`)只取代 push 构建,**永不取消 nightly**。
- **不变量**:`permissions: contents: read`、`pages: write`、`id-token: write`(`:54-57`);"The build never writes to the repository" 对本链成立(全仓唯一写 main 的是 `sync-readme.yml`,0007 同加 fork 门)。
- **预处理、依赖安装与测试**:`checkout(fetch-depth: 0)`(`:94-96`) → `setup-node@v4`(Node 22 + npmjs registry,`:97-101`) → `check-probe-target.mjs` 预校验(`:102-103`,校验 `target_repo` 与两布尔互斥) → `npm ci`(`:104-110`,强制 `npm_config_registry=https://registry.npmjs.org/` + `npm_config_replace_registry_host=always` 绕过 lockfile 中的 npmmirror 503/504) → `node --test scripts/download-window.test.mjs scripts/targeted-probes.test.mjs`(`:111`)。
- **四层独立缓存(刻意拆分防 `#1673` `path` 列表变更触发全量冷启动)**:
  1. `probe-data-v2`（`:124-132`,`actions/cache@v4`）:共享缓存 `data/npm-map.json`、`data/stars.json`、`data/readmes.json`、`data/tarballs.json`。
  2. `downloads-v1`（restore `:155-159` `actions/cache/restore@v4` + 条件 save `:291-296` `actions/cache/save@v4`,条件 `steps.build.outputs.probed == '1'`）:防 push/targeted 构建把旧 `downloads.json` 以新 key 覆盖 nightly 数据(`#14322`)及回退到提交快照(`#2797`)。
  3. `updates-v1`（`:164-168`,`actions/cache@v4`）:缓存 cache-only 的 `data/updates.json`(含 `$releaseHistoryV1` 树)。
  4. **`screenshots-v1`（0009 新增 `#22117`）**:restore `:174-180`(`actions/cache/restore@v4`) + 条件 save `:297-304`(`actions/cache/save@v4`,条件 `steps.build.outputs.screenshots_probed == '1'`),缓存 `data/screenshots-declared.json` 与 `data/screenshots-live.json`。
  - 另:`data/releases.json`(`.gitignore:17`)仍无 workflow 缓存条目与调用方,仅活在维护者本机。
- **探针门三分支(`id: build`,`:181-289`)**:事件白名单 `case`(`:213-222`:`schedule` → `full_probe=1`,`workflow_dispatch` 按 `skip_probes` 决定,其余置空):
  1. `if [ -n "$PROBE_TARGET_REPO" ]`(`:223-234`):先跑 `check-probe-target.mjs --require-cache`(`:224`),再只跑 `probe-npm.mjs` + `probe-readmes.mjs`,**不设 `probed=1`**;若 `screenshots-declared.json` 或 `screenshots-live.json` 缺失/为空,则回退跑 `probe-screenshots.mjs` 并设 `screenshots_probed=1`(`:231-234`)。
  2. `elif [ -n "$full_probe" ] || [ ! -s data/npm-map.json ]`(`:235-259`):冷缓存或全量轮依次跑 `probe-npm` → `probe-downloads` → `probe-stars` → `probe-readmes` → `probe-updates`(尾调 `probe-release-history`),并写 `probed=1`(`:259`)。
  3. `else`(`:260-262`):push/workflow_run 命中缓存,跳过五探针。
  - **常跑探针守卫(`:267-288`)**:非 targeted 轮(`if [ -z "$PROBE_TARGET_REPO" ]`)始终跑 `probe-tarballs` + `probe-screenshots`(写 `screenshots_probed=1`) + `probe-capabilities`,随后执行 `node scripts/build-site.mjs`(`:289`)。
- **打包、等待、部署与双 npm 发布(严格步骤顺序)**:
  1. 条件保存 `downloads-v1`(`:291-296`)与 `screenshots-v1`(`:297-304`)缓存。
  2. `actions/upload-pages-artifact@v3` 上传 `docs/`(`:305-307`)。
  3. **`Wait for github-pages artifact visibility`(`:314-333`)**:紧接在 **`upload-pages-artifact` 之后、`deploy-pages` 之前**执行,等待 ~455 MB artifact 在读副本间稳定可见(10s settle + 连续两次 API ≥1,90s 超时照常放行)。
  4. `actions/deploy-pages@v4`(`:334-353`):对 `schedule` / `workflow_dispatch` 设 `continue-on-error: true`(`:353`),防止 Pages 并发/403 失败拖垮后面的 npm publish 与 cache-save。
  5. 双 npm publish(仅 `schedule` / `workflow_dispatch`,OIDC `id-token: write`,npm ≥11.5):先 `publish-catalog.mjs`(`:378-384`,含 `plugins.json` + `index.json`),后 `publish-updates.mjs`(`:391-395`,仅 `updates.json`,不含 `release-history/`)。
- **`build-index.mjs` 是第二个入口**:用法注释自称 `--check` 是 "CI gate",但仓库里没有任何 workflow 调它;实际写索引的是 `build-site.mjs:196`。

## 已知文档漂移

- 详情页量随当前名单更新:0003 基线 4,489 条目、0004 基线 6,704、0005 基线 7,924、0006 基线 11,744、0007 基线 13,136、0008 基线 14,730、**0009 基线 16,390**(`ls data/plugins/*.yml | wc -l`,净增 +1,660),按 ×2 推算约 **3.28 万个**详情页(加首页/分类/关于/隐私/指南合计 **32,854 页**);精确构建输出总数仍无 CI build log 留档。
- `build-site.mjs` 头部注释(`:3/:9`)仍声称读 README 为 "the source of truth" 且 "re-syncs the plugin-count figure inside every README"——build 全文无一触及 README,写 README 的是 `sync-readme.yml`。
- `site/guides-content.mjs:4` 顶注释仍写 "8 original long-form bilingual guides",而 `3dcd0d393` 已扩至 **10 篇**;`site/privacy-template.html:3` 仍写 "keep all three files in sync",实际已有 **4 个** HTML 模板(新增 `guide-template.html`);`.gitignore:19-22` 仍写 screenshots 不在 `build-site.yml` 缓存路径里(实际仅未进 `probe-data-v2-`,0009 已单设 `screenshots-v1-`)。
- AdSense 投放口径(0009 收紧):`adHead()`(`:83-86`,token `:91`,未设变量时逐字节同无广告构建)现仅在首页(`:922`)、8 个旗舰分类页(`:988`)、`/guides/`(`:1090`)与 10 篇指南(`:1172`)可能输出;**全部插件详情页**(`:1508` 强制置空)、15 个细分类页、`/about/` 与 `/privacy/` 均不输出。Giscus 评论仍仅在详情页懒加载(`detail-template.html:290-349`,IntersectionObserver 400px,`termOf(e.slug)` `:1365`)。
- 未接线测试/门禁清单(0009 核对全量 15 个测试文件):8 个已接线(`pr-check.yml` 7 个 + `build-site.yml` 2 个,共用 `targeted-probes.test.mjs`),**7 个未接线**(`card-install-command`、`github-statistics`、`market-index-collisions`、`probe-order`、`probe-updates-graphql`、`release-history`、`release-manifest`)外加 `build-index.mjs --check`。
- 仓库根 `design-mocks/`(`a-minimal.html` / `b-warm.html` / `c-dark.html`)是 2026-08 站点重设计期的三套视觉方案稿(commit `297bb585b`),线上模板采用方案 B(暖纸朱砂),该目录不参与构建。
- `docs/updates.json` 的 `count` 数的是"有 update 行 ∪ 有分片"的仓数,历史分片本身仍无发布侧校验,`publishReleaseHistory` 失败/越预算只记日志不 exit。

## 待复核

- [ ] checkout + Pages 上传的实际耗时分布(workflow 无计时输出;UNVERIFIED)
- [x] ~~会不会自动提交 README~~ → build-site 链不会;0001 起 `sync-readme.yml` 会(全仓唯一写 main),0007 起在 fork 上同样被 `repository_owner` 门挡住
- [x] ~~0002:capabilities 三字段写进了 plugins.json 但站内页面不渲染~~ → **0009 已变**:详情页现通过 `__P_AUDIT_SECTION__`(`:1426-1474`)渲染能力标签、筛选后 redLines 与扫描时间,指南也经 `buildLiveEcosystemStatsTable` 展示全站能力占比;目前仅 `icon`、`screenshots`、`release-history/`、`downloadsNpm*` 仍无站内 UI 消费
- [ ] 0003 / 0009:`check-site-health.mjs` 改读根 `/catalog.json` 后已顺带校验首页 catalog 可读可解析,但仍未覆盖 46 个分类 `catalog.json`、`index.json` 或单页 HTML 200 状态
- [ ] catalog JSON 的总输出字节及 Pages 实际部署/边缘缓存命中情况(未从 production 下载测量)
- [ ] 0002 / 0009:当前约 **3.29 万页**(16,390×2 详情页 + 74 聚合/内容页)为推算值,无 CI 构建日志佐证(UNVERIFIED)
- [ ] 0004:`docs/index.json` 的实际条目数与字节数无法本地复算(`docs/` 与 `data/npm-map.json` 均 gitignored;UNVERIFIED)
- [ ] 0004:`skip_probes` 碰到"有 npm/version 但无 `publishedAt`"的旧缓存会让 `indexBuilt=false`、不写 `docs/index.json`,而发布步骤无条件读它(`publish-catalog.mjs:130`)——推断,未实测
- [x] ~~0004:分类页字面 `__INDEX_LINE__`~~ → **0009 已修**(`f3e312235`,`:985`);索引 `homepage` 遇 README 投影滞后窗口是否短暂 404 仍待实测
- [ ] 0006:含 `%` 的 slug 以 `%25` 发布;端到端 200 链路未实测(UNVERIFIED)
- [ ] 0006:`probe-releases` 仍无任何 workflow 调用方,`data/releases.json` 不提交也不进 cache,GitHub-only 条目的 version 兜底在 CI 构建里恒缺席
- [ ] 0007:`docs/release-history/` 无 prune 路径、预算扣成负数后全 `skipped`,以及 `docs/updates.json` 指针契约是否被 dsh-market 采纳,待实测与核对
- [ ] 0007:本 fork 上手动 `workflow_dispatch` 能否通过 `environment: github-pages` 跑到 deploy 未实测
- [ ] 0007 / 0009:7 个未接线测试文件(`card-install-command`、`github-statistics`、`market-index-collisions`、`probe-order`、`probe-updates-graphql`、`release-history`、`release-manifest`)与 `build-index.mjs --check` 仅靠本机手动执行
- [x] ~~0008:targeted 刷新丢失作者声明截图与 `v` 参数~~ → **0009 已修**(`#22117`,专用 `screenshots-v1-` 缓存 + 缺失回退探针)
- [ ] 0009 新增:`isIndexablePlugin(e)`(`stars >= 15 || downloads >= 5000`)在 CI 实时缓存下实际进入 `sitemap.xml` 的条目数与 AdSense 审核/线上投放状态无法本地核实(UNVERIFIED)
