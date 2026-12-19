# 02 · 模板契约与 locales 体系

> 基线:`upstream@edb224dca`(2026-12-19,0009 核验)。**0009 是 `site/` 自建站以来最大的一次扩张**:顶层文件从 7 个增至 **11 个**(模板/正文与内容模块从 5 个 HTML 增至 8 个 HTML + `guides-content.mjs` = 9 个,另含 `comments.mjs` 19 行、`locales.mjs` 375 行与 `site/assets/` 12 个静态文件)。新增 4 文件:`about.en.html`(28 行)、`about.zh.html`(28 行)、`guide-template.html`(204 行,**28 个唯一 token**)、`guides-content.mjs`(1,034 行,10 篇双语原创指南 + 30 组双语 FAQ + 8 个旗舰分类导言 + 10 项能力标签)。既有文件同步演进:`template.html`(879 → **1,077 行**,47 → **65 token**)、`detail-template.html`(334 → **353 行**,32 → **39 token**)、`privacy-template.html`(127 → **129 行**,11 → **17 token**)、`privacy.{en,zh}.html`(各 38 行,更新至 2026-12-13 并写明 AdSense 精确投放范围与直联邮箱)、`locales.mjs`(281 → **375 行**,`strings` 由 64 → **101 条**)。`comments.mjs` 与 `site/assets/` 零 diff。另注:仓库根 `design-mocks/`(`a-minimal.html` / `b-warm.html` / `c-dark.html`)为 2026-08 站点视觉改版历史参考稿(线上四模板统一采用方案 B 暖纸朱砂风,构建脚本不读取)。最近核验:`edb224dca`。

## locales.mjs:唯二语言的注册表

- 结构三层:顶层标量(URL 路径、文件指针、SEO 标题模板 `{N}{CAT}{TOP}{NAME}` 占位、`giscusLang`)、`categories`(仍 23 个 id→译名,含 `wsl`:'WSL & Windows Interop'/'WSL 与 Windows 互操作',`:83/:255`)+ `strings`(**101** 个 UI 短语,双语键完全对齐;英文 `:98-203`、中文 `:270-372`,`NOJS` 分别在 `:106/:278`,`INDEX_LEAD`/`INDEX_COPY` 在 `:120-121` 与 `:292-293`)。
- **0009 增补的键**:
  - 顶层标量新增 `/about/` 四键(`aboutPath` / `aboutBody` / `ABOUT_TITLE` / `ABOUT_DESC`,`:33-36` / `:223-226`)与 `/guides/` 六键(`guidesPath` / `GUIDES_TITLE` / `GUIDES_DESC` / `GUIDES_KICKER` / `GUIDES_H1` / `GUIDES_LEAD`,`:37-42` / `:227-232`)。
  - `strings` 从 64 → **101 条(+37)**,按用途分六组:导航(`NAV_DIR` / `NAV_GUIDES` / `NAV_SUBMIT` / `ABOUT`)、首页指南带(`HOME_GUIDES_*`)、指南页(`GUIDE_RELATED` / `GUIDE_FAQ_TITLE` / `GUIDE_DATA_NOTE`)、筛选与装机单(`SHARE_VIEW` + 11 条 `STACK_*`)、详情页能力审计卡(13 条 `P_AUDIT*`)、`dshmarket.com` 指南直链(`P_INSTALL_GUIDE` / `P_PERM_GUIDE` / `P_CAT_STATS`)。
- **0007 英文 SEO 改词延续至今**:英文 `TITLE`(`:43`)与 `DESC`(`:44`)把 "DSH Plugins" 前置,中文 `TITLE`(`:233`)/`DESC`(`:234`)保持原样,两语言首页 `<title>` 与 meta description 不对称。
- **不是与 README 无关的第二体系**:`locales.mjs` 同时是 `generate-readme.mjs` 与 `build-site.mjs` 的输入(共享 `loc.readme / categories / sep`),而翻译版标题的 emoji 前缀(`CAT_EMOJI`)在 `scripts/lib/entries.mjs`,TOC 外壳(`TOC_SHELL`)在 `scripts/generate-readme.mjs`。**0009 后接入第三种语言的最小成本增至至少七处**:`site/locales.mjs`(含 `giscusLang`)、`scripts/lib/entries.mjs:20` 的 `LOCALE_CODES`、`scripts/generate-readme.mjs` 的 `TOC_SHELL`、`site/privacy.<code>.html`、`site/about.<code>.html`、`site/guides-content.mjs`(10 篇指南 + 30 组 FAQ + 8 旗舰分类导言 + 10 项能力标签)、`site/assets/` 中 `banner`/`og` 两图。
- 与其手工同步的副本:`scripts/lib/entries.mjs` 的 `LOCALE_CODES`(`:20`)/`BASE_LOCALE`(`:21`)(注释自认 "in sync with site/locales.mjs",无代码强制)。
- **六处 `__T_*__` 替换循环当前行号**:首页 `:923`、分类页 `:989`、关于/隐私页 `:1031`、指南聚合页 `:1110`、指南正文 `:1192`、详情页 `:1518`,形态均为 `for (const [k, v] of Object.entries(loc.strings)) page = page.replaceAll('__T_' + k + '__', () => v)`。`INDEX_LEAD`/`INDEX_COPY` 只经服务端渲染替换,不进 catalog JSON。
- **dead strings(0009 复核仍为 3 条)**:`FULLLIST`(`:103/:275`)、`MARKET_LINK`(`:129/:301`)、`MENU_CLI_HINT`(`:169/:341`)在 `site/` 与 `scripts/` 中除自身 en/zh 定义外无任何消费者。

## 四模板对比(0009 现行形态)

| 维度 | `template.html`(1,077 行 / 65 token) | `detail-template.html`(353 行 / 39 token) | `guide-template.html`(204 行 / 28 token,**0009 新**) | `privacy-template.html`(129 行 / 17 token) |
|---|---|---|---|---|
| 承载页面 | 首页 + 23 分类页 | 全部 16,390×2 插件详情页 | `/guides/` 聚合页 + 10 篇双语指南正文 | `/privacy/` + `/about/`(复用同一壳) |
| 交互脚本 | ~633 行(`:441-1074`):搜索(180ms 防抖)/筛选/排序/URL 状态同步、`?stack=` 装机单(上限 12)、catalog 拉取与虚拟窗口(+3 行 overscan)+ `.legacy` 回退 | ~77 行(`:273-350`):安装命令与审计摘要复制反馈 + **Giscus 懒加载器**(`:290-349`,IO 400px,不滚动不联系第三方) | 零自定义 JS(纯静态 prose + 原生 `<details>` FAQ 折叠) | 零自定义 JS(纯静态 prose) |
| SEO / JSON-LD | `ItemList` 截顶前 50(`JSONLD_TOP=50`);首页再并入 `Dataset`;15 细分类页标 `noindex, follow` | `SoftwareApplication` + `BreadcrumbList`;非 `isIndexablePlugin` 标 `noindex, follow` | 聚合页 `CollectionPage`+`Dataset`+`BreadcrumbList`;正文 `Article`+`BreadcrumbList`+`FAQPage` | canonical + hreflang + OG,无 JSON-LD |
| AdSense 策略 | `__ROBOTS____AD_HEAD__` 前置(`:8`);**仅首页与 8 旗舰分类页输出** | `__ROBOTS____AD_HEAD__` 前置(`:9`);**构建期恒清空(零广告)** | `__AD_HEAD__` 前置(`:9`);**聚合页与 10 篇正文均输出** | 无 `__AD_HEAD__` token(**零广告**) |
| 特有 UI | hero 动效、搜索栏、market CTA、索引源行(首页+分类页现均渲染)、`__EDITORIAL_BAND__`、chips/filters、**`#stackBar` 可分享装机单**、install 下拉、back-to-top | breadcrumbs、specs 五段、**能力审计卡(`__P_AUDIT_SECTION__`)**、README panel、`dshmarket.com` 指南链、相关插件(同分类 stars 前 6)、Giscus 评论 | breadcrumbs、指南卡片网格 / 长文 prose + 实时审计数据表 + 装机单 CTA + 折叠 FAQ + 延伸阅读(3 篇) | 极简页眉 + 静态 prose 正文 |

- **排序比较器双份互锁**:服务端 `byDownloads`(`build-site.mjs:549-554`)与客户端 `SORTS.dl`(`site/template.html:541-547`)必须等价否则首屏顺序重排。首屏 SSR 仅按下载排序取前 24 项(`FALLBACK_CARDS = 24`,`build-site.mjs:560`);完整排序在客户端 catalog 上执行。
- **可分享 `?stack=...` 装机单与筛选链接(`template.html:386`,`:392-406`,`:513-671`)**:卡片(SSR `build-site.mjs:603` 与虚拟列表 `template.html:922-928`)均带 `.stack-btn`。最多选 `STACK_LIMIT = 12` 个插件(`:513`),`syncUrl()`(`:553-563`)把 `cat`/`q`/`sort`/`npm`/`new`/`stack`/`stackOnly` 全部写进 URL query,不碰 cookie 与 `localStorage`;`stackInstallLine()`(`:584-590`)用 `&&` 拼出单行安装命令,并支持复制纯链接或带引导文案的分享片段。
- **卡片只显示一条安装命令,详情页列三条**:`cardCmd()`(`build-site.mjs:569-571`)按 `npm > cmdTarball(-w) > cmdGit` 取值,与详情页 `cmds`(`:1332-1335`)顺序及 `plugins.json.install`(`:1625`)同源;`releaseTarballCmd()`(`:454-457`)统一带 `-w`。SSR 卡与 catalog 共用 `cardCmd()`,首屏与虚拟列表不分叉。
- **复制按钮反馈超时**:`template.html` 里 `#live` 播报 1500ms(`:647`,`:718`),超 12 插件 `STACK_MAX` 播报 1800ms(`:635`),`.inst .menu > button` 900ms(`:732`),`.cli .copy`/`.market .go`/`.indexline .copy`/`flashCopy` 1200ms(`:651`,`:741`);`detail-template.html` 里 `.cmd button` 与新增 `[data-copy-text]`(审计摘要复制)统一 1200ms(`:274-283`,前者反馈裸 `'✓'`,后者反馈 `'✓ __T_COPIED__'`,`:281`),Giscus 状态 2500ms 自清(`:326`)。
- **CSS `:root` 变量块与字体声明现完整复制在 4 个模板中**:`template.html:34-88`、`detail-template.html:26-79`、`privacy-template.html:26-79`、`guide-template.html:25-65`(均含自托管 `Archivo` woff2 + `Archivo Fallback` `size-adjust: 111.1%` 修 Windows CLS)。改主题色或字体需同步四处;注意 `privacy-template.html:3` 的注释仍写 "keep all three files in sync"(新增 `guide-template.html` 后未更新)。
- **AdSense 标签前置与同行紧凑拼接**:`template.html:8` 与 `detail-template.html:9` 均写 `__ROBOTS____AD_HEAD__`(不插中间空行,因为 `__ROBOTS__` 要么输出 `''` 要么输出带 `\n` 的 `<meta name="robots">`,而 `AD_HEAD_TOKEN = '__AD_HEAD__\n'` 连行尾换行一并吞掉,保证不投放时零多余空行)。
- 四个模板尾部均直连 Cloudflare Web Analytics beacon(token 明文硬编码),与隐私页 Analytics 一节的 cookie-less 表述一致。

## detail-template.html 占位符契约(39 token)

0009 由 32 扩至 **39 个唯一 token**(27 具名 + 12 `__T_*__`,新增 7 个:`__ABOUT__`、`__GUIDES__`、`__P_AUDIT_SECTION__`、`__ROBOTS__`、`__T_ABOUT__`、`__T_COPIED__`、`__T_NAV_GUIDES__`),模板文件 353 行,填充链 `build-site.mjs:1476-1518`(`__P_AUDIT_SECTION__` `:1478`、`__P_README_SECTION__` `:1479`、`__P_COMMENTS_SECTION__` `:1480`、`__ROBOTS__` `:1494`、`AD_HEAD_TOKEN` 恒置空 `:1508`、`__P_INSTALL__` `:1514`),要点:

- **`__P_AUDIT_SECTION__`(0009 新,组装 `:1426-1474`)**:详情页新增「目录核验与能力概览」面板,首次在站内 UI 消费 `capabilitiesMap[e.url]` 与 `CAPABILITY_LABELS`。内容包括分发源(npm verified 含版本 / Release tarball / GitHub 源码)、静态能力 chips(未扫描显示 `P_AUDIT_CAPS_UNSCANNED`,空数组显示 `P_AUDIT_CAPS_NONE`)、剔除泛化组合提示 `reads credentials/secrets AND has network access` 后的 `redLines`(`:1442`)、扫描日期,以及"复制审计摘要链接"(`data-copy-text`)与"加入 DSH 装机单"(`?stack=<slug>&stackOnly=1`)按钮。
- **`__ROBOTS__` 与 `AD_HEAD_TOKEN`**:非 `isIndexablePlugin(e)` 输出 `<meta name="robots" content="noindex, follow">\n`(`:1494`);`AD_HEAD_TOKEN` 对**全部详情页一律替换为空串**(`:1505-1508`),哪怕是高星可索引插件也不加载 AdSense。
- **`__P_README_SECTION__`**:整段 section 或空串,由 `renderReadme`(`:1213-1270`)组装。
- **`__TITLE__`/`__DESC__`/`__URL__`/`__HREFLANGS__`/`__OG_IMAGE__`**:`__TITLE__` 按 `e.name` → `short` → `'#'` 后裸包名逐级回退取 ≤65 字符(`:1488-1492`);`__DESC__` 对 `<60` 字符的短描述用 `P_META_SHORT` 包裹后再经 `clampMeta` 155 截断(`:1300-1316`)。
- **`__P_INSTALL__` 与 `__P_LINKS__`**:安装命令三条全列(npm / 带 `-w` 的 tarball / git,`:1332-1335`);`__P_LINKS__`(`:1339-1346`)除 GitHub/npm/dsh-market 外,0009 新增 3 条 `dshmarket.com` 对应语言的指南与分类实测链接(`install/`、`guides/permission-labels/`、`categories/${e.cat}/`)。
- **`__JSONLD__`**:`SoftwareApplication` + `BreadcrumbList`(`:1376-1393`);所有机器标识标 `translate="no"`。

**站内 UI 覆盖面更新(0009 分界)**:0002–0008 期间"纯数据面、无 UI 面"的条目中,**`capabilities` 能力披露已移出该清单**(现由详情页 `__P_AUDIT_SECTION__` 与指南实时统计表消费)。目前仍保持纯数据面、在 `site/` 模板中零 UI 渲染的产物有四类:`icon`(`build-site.mjs:1629`,站点固定用 `logo.svg`)、`screenshots` 及其 `?v=` ETag 版本(`:1637`,仅供 dsh-market)、`docs/release-history/v1/` 分片树(`:1690`),以及 `downloadsNpm`/`downloadsNpmmirror` 分拆计数(`:1608-1613`,站内卡片与详情页仅显示合并总下载 `downloads`)。

## 原创指南体系(guide-template.html + guides-content.mjs)

0009 新增独立编辑内容层,路由为 `/guides/`(聚合页)与 `/guides/<slug>/`(中文在 `/zh/guides/` 下),由 `build-site.mjs:1054-1197` 渲染:

- **`site/guide-template.html`(204 行,28 个唯一 token)**:22 个具名 token(`__ABOUT__`、`__AD_HEAD__`、`__BODY__`、`__CRUMBS__`、`__DESC__`、`__FAQ__`、`__GUIDES__`、`__H1__`、`__HOME__`、`__HREFLANGS__`、`__JSONLD__`、`__KICKER__`、`__LANG__`、`__LEAD__`、`__LOCALE_LINKS__`、`__META_ROW__`、`__OG_IMAGE__`、`__OG_TYPE__`、`__PRIVACY__`、`__RELATED__`、`__TITLE__`、`__URL__`) + 6 个 `__T_*__` token。聚合页与正文共用同一模板,聚合页将 `__OG_TYPE__` 置为 `website`、`__META_ROW__`/`__FAQ__`/`__RELATED__` 置空、`__BODY__` 填指南卡片网格;正文页将 `__OG_TYPE__` 置为 `article` 并填充全部区块。
- **`site/guides-content.mjs`(1,034 行)的 5 项导出**:
  1. `FLAGSHIP_CATS`(`:12-21`):8 个旗舰分类 ID(`ui`、`tools`、`session`、`workflow`、`dev`、`model`、`memory`、`theme`),同时控制分类页是否可索引、是否进 sitemap、是否注入导言带与是否允许投放 AdSense。
  2. `CAPABILITY_LABELS`(`:23-64`):10 类静态能力的中英短名与悬浮 tooltip(`shell`、`fs-write`、`fs-read`、`network`、`credentials`、`env`、`dynamic-code`、`llm`、`host-runtime`、`install-scripts`),供详情页审计卡消费。
  3. `CATEGORY_INTROS`(`:66-163`):8 个旗舰分类的双语选型导言,供 `buildCategoryEditorialBand`(`:872-882`)渲染。
  4. `GUIDES`(`:165-911`):共 **10 篇双语原创指南**(全部 `updated: 2026-12-13`):`how-to-choose-dsh-plugins`、`how-to-publish-dsh-plugin`、`dsh-plugin-security-model`、`npm-vs-github-tarball-plugins`、`building-dsh-skills-and-tools`、`dsh-plugin-monorepo-and-subpaths`、`dsh-ecosystem-categories-explained`、`curated-starter-stacks`、`best-dsh-plugins-2026`、`dsh-route-admission-and-023-migration`。(其中 `FEATURED_GUIDE_SLUGS` `:722-727` 精选 4 篇登上首页编辑带。)
  5. `GUIDE_FAQS`(`:913-1034`):全部 10 篇每篇 3 组中英 FAQ,同步生成页面折叠区(`renderFaqSection` `:837-845`)与 `FAQPage` JSON-LD(`:1145-1155`)。
- **构建期实时数据注入(`expandGuideBody` `:829-835`)**:正文 HTML 中使用四个 `{{LIVE_*}}` 宏(`{{LIVE_ECOSYSTEM_STATS_TABLE}}`、`{{LIVE_CATEGORY_BENCHMARK_TABLE}}`、`{{LIVE_TOP_PLUGINS_2026_TABLE}}`、`{{LIVE_STARTER_STACK_CTAS}}`),由构建脚本基于当次目录与能力扫描实况生成表格/CTA 并附 `GUIDE_DATA_NOTE` 快照日期。

## Prose 页复用:隐私页与关于页(privacy-template.html)

0009 将原"隐私页三文件法"泛化为 `renderProsePage()`(`build-site.mjs:1006-1051`),同一壳 `privacy-template.html`(129 行,17 个唯一 token,无 `__AD_HEAD__`)同时承载 `/privacy/`(`privacy.{en,zh}.html`,各 38 行)与新增的 `/about/`(`about.{en,zh}.html`,各 28 行)。两类正文均声明于 `locales.mjs` 的 `privacyBody`/`aboutBody`,新增语言漏写任一正文都会 `exit(1)`(`:1008-1011`),且 sitemap 对两者分别取对应源文件最后一次 git commit 日期作 `lastmod`(`PRIVACY_LASTMOD` `:1722-1726`、`ABOUT_LASTMOD` `:1727-1731`)。

**隐私页 2026-12-13 更新**:`privacy.{en,zh}.html` 将原"本站有 Google 广告"进一步写细为**仅在首页、原创指南页与核心分类页加载 Google AdSense,插件详情页、关于页、隐私页与细分类页不加载广告脚本**,与 `build-site.mjs` 代码严格逐项一致;Contact 节增补直联邮箱 `fkysly@gmail.com`。(旧笔记里"本站不设任何 cookie / 没有广告网络"的表述自 0001 起已作废。)

## 列表 catalog 机制与历史设计稿

- 构建在首页旁输出 `catalog.json`(全 locale 条目,`:926`),在每个非空分类页旁输出仅该类的 `catalog.json`(`:993`);`catalogPayload()`(`:630-658`)下发卡片元数据、文案、`cmd`(`cardCmd()`)与 `href`(`slugHref`),HTML 的 `data-catalog` 与 `<link rel="preload">` 带 `?v=<SHA-256前8位>`(`catalogHref` `:662-665`)。
- HTML 默认仅 SSR 前 24 卡,`<noscript>` 明示只显示首屏;catalog 加载成功则按视口窗口化渲染全量列表并建立 `catalogBySlug` Map 供 `#stackBar` 使用(`template.html:812`),失败则 `.legacy` 回退到 24 卡本地筛排(同样支持 `onlyStack` 过滤,`:799`)。卡片上新增的 `+ Stack` 按钮文案直接经模板 `__T_STACK_ADD__`/`__T_STACK_ADDED__` 插值(`template.html:928`),未放进 `catalogPayload()`。
- **0009 新角色**:根 `/catalog.json` 现为 `scripts/check-site-health.mjs:121` 的线上取证点(替代已精简为高信号子集的 `sitemap.xml`)。
- **仓库根 `design-mocks/` 历史参考稿**:包含 `a-minimal.html`(方案 A 极简白底)、`b-warm.html`(方案 B 暖纸材质 + 朱砂现代卡片)、`c-dark.html`(方案 C 深色开发者风),源自 2026-08 重设计提交 `297bb585b`("Site redesign: warm-paper card grid (design B)")。正式上线的四个 HTML 模板均沿用方案 B 视觉体系,`design-mocks/` 仅作历史档案留存,`build-site.mjs` 不读取。

## 待复核

- [ ] `site/assets/404.html` 是独立静态页(中英返回链接),与「无 JS 回退」策略的关系待读
- [ ] `site/assets/` 中 `banner`/`og` 图的生成方式(是否有脚本或纯人工导出)
- [x] ~~0004:分类页字面 `__INDEX_LINE__`~~ → **0009 已修复**(`f3e312235`,`build-site.mjs:985` 已补上分类页替换)
- [ ] 0004:`INDEX_*` 两句文案只给 jsDelivr 一个地址;README 开场块同时注明 Pages 版是 canonical mirror——站点要不要补 Pages 镜像说明,未定
- [ ] 0007:英文 `TITLE`/`DESC` 换词对 SERP 的实际影响无法本地评估;中文两行未跟随,是否统一措辞属产品决定
- [ ] 0007:release 历史只有数据面、没有站内 UI;若将来在详情页加"更新历史"面板,需新 token + 客户端 fetch + `complete` 续拉逻辑
- [ ] 0007 / 0009:四模板全部 149 处唯一 token(65 + 39 + 17 + 28)已静态核对无遗漏替换,但仓库仍**没有任何自动化测试或 `--check`** 校验"模板 token 集合 ⊆ build-site replaceAll 集合"——未来加新 token 漏替换仍只能靠人工发现
- [ ] 0008:`screenshots` 的 `?v=` 版本参数无站内 UI 面(仅进 `plugins.json`),若未来详情页渲染截图需同步接入 `v` 语义与死图剔除
- [ ] 0009 新增:`site/template.html:606` 在 `catalog.json` 尚未加载完成时为 `?stack=` 芯片构造的回退链接是 `__HOME__p/${slug}/`,未做 `%` → `%25` 的 `slugHref` 二次编码(待 catalog 加载后 `renderStackBar()` 重绘即改用带 `slugHref` 的 `it.href`,仅首屏极短窗口或 catalog 加载失败时影响含 `%` 的 slug)
- [ ] 0009 新增:`site/guides-content.mjs:4` 仍写 "8 original long-form bilingual guides"、`site/privacy-template.html:3` 仍写 "keep all three files in sync",两处注释轻微滞后于当前 10 篇指南 / 4 个模板的事实
