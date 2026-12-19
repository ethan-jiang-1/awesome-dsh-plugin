# registry-data · 数据模型

> 状态:**0009 已核验**(基线 `upstream/main@edb224dca`,2026-12-19)。`lib/entries.mjs`(281 行)、schema 白名单、`ENTRY_KEYS`、`CAT_IDS` **连续四轮零 diff**。规模换到 0009 census(**16390 条 / 15788 唯一仓库 / 10414 独立 owners**)。五张提交边车:`stars.json` 1444→**1440**(−4,join 1403 / 8.6%)、`downloads.json` **624 不变**(0005 起连续五轮,join 594 / 3.6%)、`added-dates.json` 687→**759**(+72/−0,join 739 / 4.5%)、`screenshots.json` **290 净不变**(join 290 / 1.8%,本轮两笔社区新增被维护者回退)、`capabilities.json` 3802→**3789**(−13,join 3728 / 22.7%,仍停 2026-09-24 扫描,但 **0009 起已在站点 `/p/` 详情页渲染**)。本轮顺手查清并更正两笔历史误报:**中文描述实际 100.0%(16390/16390)**(0006–0008 的 95% 源于 `census.py` 英文撇号解析 bug,已修)、**`icon:` 实测 3500 条(21.4%)**(非旧段残留的 13 条),以及 0008 `stars.json` 11556 行 diff 与 `screenshots.json` +1 的提交根因。最近核验:`edb224dca`,2026-12-19;0008/0007/0006/0005 层级的结论保留在各节。

## 0009 变更

1. **schema 连续第四轮零变化。** `scripts/lib/entries.mjs`(281 行)与六键白名单、`CAT_IDS`(23 类)、icon/tarball 形状规则零 diff;新增 1789 条全落既有字段集。`260a6eefb` 执行 `#2976` decay 清理(一次性移除 64 条失效条目、5 条改指),成为本轮 `data/plugins/` 删除(129 条)与边车缩减的主要来源。
2. **五张提交边车全量核对 + 0008 两个悬案结案**:
   - **`stars.json` 1444→1440(+0/−4,值零改动)**:join **1403/16390(8.6%)**,孤儿 **37**;`checkedAt` 分布精确为 **`2026-08-19`: 1438、`2026-09-04`: 1、`2026-11-02`: 1**。同时查清 0008 11,556 行 diff 根因:系维护者提交 `260ad6cda` 把整文件 JSON 缩进由 1 空格重排为 2 空格(0008 时 1444 键 `checkedAt` 为 `2026-08-19`: 1442 + `09-04`: 1 + `11-02`: 1),并非重采样。
   - **`downloads.json` 624 不变(0005 起连续五轮)**:join **594/16390(3.6%)**,孤儿 **30**;`checkedAt` 分布 `2026-08-19`: 623、`2026-08-25`: 1。但运行态 `probe-downloads.mjs` 0009 起合并 `npmjs.org` + `npmmirror` 同窗口 30 天下载量(仅活在 Actions cache `downloads-v1-` 与 `docs/plugins.json` 的 `downloads` / `downloadsNpm` / `downloadsNpmmirror`,提交版仍冻结)。
   - **`added-dates.json` 687→759(+72/−0,值零改动)**:join **739/16390(4.5%)**,死键稳定在 **20**,其余 **15651** 条由 `build-site.mjs` 三路推导;新增 72 键全部是改名/子路径迁移钉原日期(0009 git 检测改名对 **10** 对;同时勘误 0008 笔记误记的"12 对"为实测 **10** 对)。
   - **`screenshots.json`(legacy)290 净不变**:join **290/16390(1.8%)**,孤儿 **0**。查清 0008 的 +1 系社区 PR **`#18969`**(`8e6991bae`)顺手向共享文件加键;0009 期间又有两笔社区 PR(`#22065`、`#24341`)往里加键,均被维护者在 `7b44b90bd` 与 `edb224dca` 显式回退(`revert central/shared screenshots.json edit`),印证了该文件"只减不增、增键属社区 PR 误触"的纪律。
   - **`capabilities.json` 3802→3789(+0/−13,值零改动)**:全部仍为 `dsh-trust-check@0.1.13` / `scannedAt` `2026-09-24T17:02:46–17:41:52Z`,`previous` 为 **0**;join **3728/16390(22.7%)**,孤儿 **61**。消费端发生实质变化:**0009 起 `build-site.mjs:1426-1478` 已在 `/p/` 详情页渲染能力审计卡片**(配合 `site/guides-content.mjs` 的 `CAPABILITY_LABELS`)并在指南里注入实时扫描统计表,不再只是"透传不渲染"。
3. **cache-only 边车补独立截图缓存。** `screenshots-declared.json` / `screenshots-live.json` 仍不入 git(`.gitignore:23-24`),但 0009(`15f3b555d`, `#22117`)在 `build-site.yml:169-180, :297-304` 为它们新增独立 `screenshots-v1-` 缓存,防 targeted refresh 跳过截图探针时发空声明截图。`updates.json` 仍既不在 `.gitignore` 也不在 git。
4. **中文描述 100.0% 勘误 + `icon:` 3500 条勘误 + CRLF 涨至 98。**
   - 0006–0008 报告的"中文描述齐备 95%"实为 `_digested/ecosystem/census.py` 手写 YAML 解析器的**英文撇号 bug**:普通未加引号的 `description.en` 中若含奇数个撇号(如 `user's` / `don't`),旧解析器误将其当成未闭合单引号多行标量,静默吞掉下一行 `zh:`(乃至紧随其后的 `icon:`)。修复 `_quoted_closed()` / `strip_comment()` 并补 `_digested/ecosystem/test_census.py` 回归测试后,0009 实测 `description.en` **16390/16390(100.0%)**、`description.zh` **16390/16390(100.0%)**;
   - `icon:` 实测 **3500 条(21.4%)**(**`raw.githubusercontent.com`: 3494、`github.com`: 6**),非旧段残留的 0004 快照"13 条";`tarball:` **2840 条(17.3%)**,HTTP 无鉴权披露 **1030 条(6.28%)**;
   - CRLF 涨至 **98 个**(5→11→15→28→69→83→**98**,继续单调增长、无人拦)。

## 0008 变更(历史,基线 `9dd2d8e54`)

1. **schema 零变化(连续第三轮)。** `scripts/lib/entries.mjs` 与六键白名单、`CAT_IDS`(23 类)、icon/tarball 形状规则零 diff。本轮新增的 targeted 探针只动探针选择器(`PROBE_TARGET_REPO`),**不产生新键空间、不改边车形状**;新增条目 1636 个全部落进既有字段集。
2. **screenshots.json(legacy)首次增长(+1)。** 289→290:+1 键 `shuxidemosheng/dsh-skill-doctor`,零删除,孤儿 0。**0009 核查结案**:系社区 PR `#18969`(`8e6991bae`)随条目更新顺手写入共享文件,并非探针/prune 反向写入。
3. **stars.json 的全文件重写是缩进重排假象,不是重采样。** diff 11556 行看似全换,语义比较:除随仓下架移除 1 键(`nonentity303/dsh-plugin-manager`)外**值 100% 零改动**,`checkedAt` 分布为 `2026-08-19`: 1442、`2026-09-04`: 1、`2026-11-02`: 1——**不是新采样**,历史采样纪律不变。**0009 核查结案**:全文件重写来自维护者提交 `260ad6cda` 把缩进由 1 空格重排为 2 空格。教训入档:**边车"全文件 diff"≠重采样,判定必须看值字段与日期。**
4. **added-dates 645→687(+43/−1,值零改动)。** 删键 1 个(`zhiqiangme/…/archive/dsh-opencode2api`,随仓下架);43 个新键是改名/换 URL 钉日期(对应 0008 实测 **10** 对改名与若干迁移);死键稳定在 20;join 667/14730,其余 14063 条由 build-site 三路推导。
5. **capabilities 仍是 2026-09-24 那次扫描。** 3802 条全部 `dsh-trust-check@0.1.13`、`scannedAt` 全部落在 `2026-09-24T17:02:46–17:41:52Z`;新增键 0、删 3;对 14730 条名单 join 3742(25.4%),孤儿 60。
6. **根目录仍散落 3 个 plugin yml**(详情见下文「仓库散落与历史遗留产物」);CRLF 69→83。

## 0007 变更(历史,基线 `8f1a1800e`)

1. **schema 零变化。** `scripts/lib/entries.mjs` 与白名单(六键 `url name category description icon tarball`)、`CAT_IDS`(23 类)本轮零 diff;没有新字段、没有新类目。下面各节关于字段规则的结论原样有效,行号也仍是该文件当前的行号。
2. **三个边车继续只减。** capabilities −8、stars −2、screenshots −1,downloads 624 键不动(0005 起连续三轮);`added-dates.json` 是唯一变大的(键 625→645,+23/−3;文件行 +24/−4,值零改动)。
3. **capabilities 仍是 2026-09-24 那次扫描。** 3805 条记录的 `tool` 全部 `dsh-trust-check@0.1.13`、`scannedAt` 全部落在 `2026-09-24T17:02:46–17:41:52Z`,**新增键 0 个**(只删了 8 个),`previous` 字段一条都没有;对 13136 条名单 join 到 **3745(28.5%)**,孤儿键 **60**(0005 时 3764/7924 = 47.5%)。覆盖率继续下滑仍是分母效应。
4. **`updates.json` 的键空间多了一个例外。** `$releaseHistoryV1`(cache-only,`lib/release-history.mjs:7`)的键是**小写 `owner/repo`**,不是条目 URL 原文;`probe-updates.mjs:80-81` 读出后立刻从 map 里 `delete`,`build-site` 也只把它拆成 `docs/release-history/` 分片、从不写回 `docs/updates.json`。§join 那条规则不变——只是多了一个必须显式剥掉的键。
5. **npm 归属第一次有代码级例外。** `scripts/lib/npm-name.mjs`(12 行,`npm-name.test.mjs` 6 例)让 `tests4gptplay/dsh-dots` 的经典条目解析到已发布的 `@tests4gptplay/dsh-dots`,其余条目一律用 `package.json` 声明名。这是探针侧的身份修正,不是 schema 变化;但它确实破了下面那条"npm 键只能由 registry 的 `repository` 字段回链采集"的纯度——破法是**硬编码一条**,不是加字段。
6. **仓库根仍散落 3 个 plugin yml**(0006 起就在,上游合并失误):`hj178250__dsh-exam-gen.yml`、`leotier196__dsh-lifeboard.yml`、`runweok__dsh-auto-task.yml`。`validateEntries` 与 build-site 只认 `data/plugins/`,所以它们不进名单、也不触发 schema 校验(逐文件核查见下文专节)。

## 定位

`data/` 是全仓库唯一人工编辑层:`data/plugins/*.yml` 一个插件一个文件(实测 **16390 个**,0009 基线 2026-12-19,覆盖 **15788 个唯一仓库**、来自 **10414 个不同 owner**;0008 为 14730/9421,0007 为 13136/8460,0006 为 11744/7652,0005 为 7924/5114,0004 为 6704/4298,0003 时 4489 条 / 2821 owner,0002 基线 4392,初问快照 2286;全部满足 `<owner>__<repo>.yml` 命名,monorepo 子包形如 `owner__repo--packages-my-plugin.yml`,sub 用单 `-` 连接)。除 `plugins/` 外的 data 文件全部是机器写或冻结的派生物(拓扑见下;另有一张误提交的 `data/icons/*.png`,见下文遗留物清单)。为什么一文件一插件:以前所有人往 README 同一分类的同一位置追加,合并一个 PR 就撞掉下一个——独立文件永不冲突(`contributing.md:77`)。投稿者也不必再 regenerate README(合并后由 main 重生成,见 [readme-pipeline](../readme-pipeline/00-map.md))。

## 条目 schema(validateEntries 白名单,scripts/lib/entries.mjs:169-256)

| 字段 | 规则 |
|------|------|
| `url` | 必须 `https://github.com/<owner>/<repo>[/tree/<branch>/<sub>]`;全列表唯一 |
| `name` | 显示文本,惯用 `owner/repo`(子包加 `#subname`)。**0002 新增硬规则(:202-208)**:写成 owner/repo 形式的 name **必须等于 url 的 owner/repo**(大小写不敏感;`#` 之后自由;纯显示名如 "Session Lens" 不受查)。理由:#5756 查出 6 条"名字指着一个仓库、链接指向另一个",其中 5 条的名字仓库**根本不存在**——"the name is the link text, so it must name the repository the link goes to" |
| `category` | ∈ CAT_IDS(23 个:`agi ui usage theme model identity session memory tools wsl browser vision voice docs skill workflow git notify dev security remote market fun`;wsl 为 0001 新增,#3664;0002–0009 未再增删)|
| `description.en` | 必填,单行 |
| `description.zh` | 可省;存在即非空非换行;**未知 locale(如 ja)拒绝** |
| `icon` | **0004 新增,可省**(:120-134 `iconProblem`,:247-253 调用):必须是 https,host ∈ ICON_HOSTS 四域(`raw.githubusercontent.com`/`user-images.githubusercontent.com`/`camo.githubusercontent.com`/`github.com`),且 pathname 以 `.png/.jpg/.jpeg/.webp` 结尾(大小写不敏感)。SVG 与第三方图床一律拒。github.com 只校验 host+扩展名,不像 tarball 那样要求路径含 `/releases/` |
| `tarball` | 可选;仅 GitHub 域 https `.tgz/.tar.gz`,github.com 路径必须含 `/releases/`(TARBALL_HOSTS 三域)|

- 显式禁项:**手写 `npm:` 键被校验拒绝**——npm 归属只能由 registry 的 package.json `repository` 字段回链自动采集,"防止某个包把自己挂到并未认领它的仓库上"(`contributing.md:286-287`)。这靠白名单实现:`ENTRY_KEYS`(:166)是 `url name category description icon tarball`(加上 `readEntries` 注入的 `file`),报错文案会把允许的六个键**逐个列出**(:176-181),所以 0004 加了 `icon` 之后,这条报错也跟着变了口径。
- YAML 手写高频错误已内建诊断:`description` 含 `": "` 未引号 → readEntries 定位肇事行并给出改写建议。**0002 起语法错误还有一道兜底**:pr-gate 会先解析每个变更的 `.yml`,不合法就报 `文件:行号`(#4680 的 `zh:` 行是 GBK 乱码,曾被静默丢弃五天)。
- dumpEntry 省略空翻译键("未译"≠"译成空"),lineWidth -1 超长单行、双引号风格。
- **0004:`icon` 的信任边界是一次纯形状校验,不是一次拉取。** 判据只有"https + 四域 + 位图后缀";没有探测这个 URL 是否 200(与 tarball 有 `probe-tarballs` 兜底 404 不同),也没有尺寸/大小/去重检查。所以死图标不会被摘,只由消费端回退到作者头像——"不会让访客去不可担保的图床取图"这句承诺只保证**取图源是 GitHub**,不保证图还在。
- **0004:`icon` 的执行点集中在别处。** `validateEntries` 在全仓库只有 `generate-readme.mjs:95` 一个调用方,所以 `icon` 规则实际在 pr-check 的再生成步骤(`pr-check.yml:206/210`)和合并后的 sync-readme(`sync-readme.yml:86`)上生效;`build-site` 只 `readEntries()` 后把它透传进 `docs/plugins.json`(`build-site.mjs:52-56, :1629`,缺省即省略),不重校验,`README` 也不渲染它。**0009 实测全库共 3500 条带 `icon`(21.4%)**,其中 **`raw.githubusercontent.com` 3494 条、`github.com` 6 条**(0004 初上线时仅 13 条;其余两个允许域当前为 0)。
- **0004:`readEntries` 的 `file` 现在是 POSIX 路径**(:68-75 `toPosix`,:105 注入)。原因不是跨平台洁癖:`file` 会被 echo 进 `::error file=…` 注解,并与 `git diff --name-only` 的输出比对,两者在任何平台都是 POSIX;Windows 上 `path.join` 给出的 `data\plugins\x.yml` 与 git 的打印永不相等,`check-submission.mjs` 于是回"没有新增/修改的条目文件——nothing to verify"并以 `ok:true, checked:0` 退出(:506-509)——一个把"通过"与"根本没跑"混成同一结果的失败模式。这个洞的代价是:pr-gate 只能用 `checked === 0` 兜底,把它变成一条"gate examined no entries"的红 check(`pr-gate.yml:269, :346-348`),作者看到的是"重跑一遍/这是 gate 的 bug",而问题既不在他的条目、也不在重跑。CI 全在 `ubuntu-latest`,所以真实触发面是 Windows 本地跑 check-submission。
- **同类 bug 已出现过一次**:`lib/added-dates.mjs:18` 早就在自己的边界上做 `file.replaceAll('\\','/')`。同一类分隔符假设散落在两个模块里,0004 修的是更靠上游的那一处;回写方向还留着一个同类洞——`dumpEntry`(:265-274)只写 url/name/category/description/tarball,**不写 icon**,任何"读进来再写回去"的工具都会静默丢掉这个字段(目前唯一调用方是一次性的 `migrate-to-yaml.mjs`,所以还没人踩到)。

## 分类体系(0009 census,2026-12-19;历史段保留作对照)

**0009 头部**:ui **3274(20.0%)**、tools **2408(14.7%)**、session **1293(7.9%)**、workflow **1074(6.6%)**、dev **886(5.4%)**,前五类合计 **8935 / 54.5%**;技术标签仍 **34 组**,命中至少一个 **12259/16390(74.8%)**;**英文与中文描述均 100.0% 齐备(16390/16390)**(修掉了 `census.py` 英文撇号吞行 bug,见 §0009 第 4 条);monorepo 子包 **1654 条 / 1065 仓**。类目占比相对 0008(14730 条)漂移温和:ui +0.2pp、workflow +0.2pp、session/skill/security/agi 各 +0.1pp,notify −0.2pp,tools/usage/memory/remote/docs/browser/wsl 各 −0.1pp。

共 23 类全部有脚本看守(`generate-readme` ↔ `contributing.md` ↔ `reorder-categories.py` 三处联动:改序重排要动 `CAT_IDS` 与 `locales` 两个 categories 块再再生 README)。历史头部对照:**0008(14730 条)** ui 2917(19.8%)、tools 2175、session 1153、workflow 934、dev 790(前五合计 7969 / 54.1%,monorepo 1482 条 / 937 仓);**0007(13136 条)** ui 2620(19.9%)、tools 1918、session 1024、workflow 799、dev 718(前五合计 7079 / 53.9%,monorepo 1328 条 / 838 仓;中段顺序 0004 时 dev 474 > workflow 442,0007 起 workflow 稳超 dev)。注:0006–0008 笔记中记录的"中文描述齐备 95%"(如 0008 14060/14730、0007 12547/13136)现已证实为 `census.py` 英文撇号解析缺陷导致的低估。

**旧表(0005 基线 7924 条,保留作早期结构对照)**:ui 1558(19.7%)、tools 1061、session 567、dev 474、workflow 442、model 419、usage 418、memory 344、theme 310、notify 287、skill 285、fun 261、remote 238、security 216、browser 165、git 161、vision 161、docs 127、market 112、voice 102、wsl 82、identity 80、agi 54;前五类合计 51.8%。taxonomy 是活的:usage/vision/security/browser/git/docs/remote/voice/wsl 都是长胖后新增或拆出来的(注:wsl 尚未写进 `contributing.md:137` 的"拆分名单"原文,上游文档滞后)。

**wsl 类抽查**:0009 口径 **91 条(0.6%)**、**24 位独立 owner**(较 0008 的 90 条 / 23 位仅增 1 条);单人集中度仍极高——`173787247` 在 `wsl` 下占 **68 条(74.7%)**,其余 23 位 owner 各 1 条(96% 单件);`173787247` 全表仍 **70 条**(另 2 条在 `security`,居 census Top 12 第 2 位)。schema 侧 wsl 没有专属变化;双语类目名 `wsl: 'WSL & Windows Interop'/'WSL 与 Windows 互操作'`,CAT_EMOJI 🐧(`entries.mjs:43`)。下载转化沿用的仍是旧数据,不能据此断言当前需求。

**普查脚本解析器演进**:0002 修了 `strip_comment` 剥行内注释(不误切 URL `#sub` 与引号内 `#tag`/`#12B7F5`);0005 补了 JSON-in-.yml 回退;0006 补了折叠标量与整文件缩进;**0009 修了普通标量英文撇号误触发多行引号的 bug**(见 §0009 第 4 条,并建 `test_census.py` 回归护栏),16390 条零失败、中英描述均 100.0%。

主题类特殊通道:**Themes & Appearance(theme)**下的条目自动进入 dsh-market 的 Themes Tab 一键安装(`contributing.md:290-294`)。

## 边车 JSON 与 CRLF 现象

| data 文件 | 写入方 | git 追踪? | 说明 |
|-----------|--------|-----------|------|
| `stars.json` | probe-stars | ✅(刻意不 ignore) | 提交地板,保证"抓取失败保留旧值";0009 为 **1440 键**(join 1403 / 孤儿 37,`checkedAt`: `2026-08-19` 1438 / `09-04` 1 / `11-02` 1) |
| `downloads.json` | probe-downloads | ✅ | 独立 `downloads-v1-` cache;提交版仍 **624 键**(join 594 / 孤儿 30,`checkedAt`: `2026-08-19` 623 / `08-25` 1);0009 运行态合并 npmjs + npmmirror 双源 |
| `added-dates.json` | 人工(冻结基线 + 改名锚定) | ✅ | **键 = 条目 URL 原文**(含子路径),不是 slug;**759 键**(0009,join 739 / 死键 20),值纯日期/ISO 时间戳。2026-08-15 前日期冻结于此,之后只做人工锚定,其余由 build-site 从 git 推导 |
| `screenshots.json`(legacy)| 人工(已停用)→ prune 渐进清空 | ✅ | 有终点的 fallback;**290 键**(0009,join 290 / 孤儿 0)。0008 的 +1 系社区 PR `#18969`,0009 两笔社区误写(`#22065`/`#24341`)已被维护者回退 |
| **`capabilities.json`(0002 新增)** | `scripts/probe-capabilities.mjs` | ✅ | **3789 键**(0009,join 3728 / 22.7%,孤儿 61),仍停 2026-09-24 快照;0009 起已在 `/p/` 详情页渲染(见下) |
| `npm-map.json` / `readmes.json` / `tarballs.json` | 各探针 | ❌(`.gitignore:10,15-16`) | 只在 Actions cache(`probe-data-v2-`) |
| `updates.json` | probe-updates | ❌ **从未进过 git 历史**(也未写进 `.gitignore`) | 只在 `updates-v1-` cache;0007 起内部多一个 `$releaseHistoryV1` 键(小写 `owner/repo` → Release 历史),读入后必须立刻剥掉,否则会被当成一条 URL 条目 |
| `screenshots-declared.json` / `-live.json` | probe-screenshots | ❌(`.gitignore:23-24`) | 0009(`#22117`)起进独立 `screenshots-v1-` Actions cache(此前刻意不缓存),防 targeted refresh 丢失声明截图 |
| **`releases.json`(0006 新增)** | `scripts/probe-releases.mjs` | ❌(`.gitignore:17`) | 逐条 `{statistics:{downloads,checkedAt}, manifest:{version,enginesDsh,peerDependencies,tarball,checkedAt}}`;**当前没有任何 workflow 调 probe-releases**,仓库与 Actions cache 里都不会自动出现它(消费口径见 `contributing.md:298-306`) |

**`capabilities.json` 的形状(0002 新增边车)**:`{url: {version, spec, capabilities[], redLines[], scannedAt, tool}}`,`capabilities` ∈ {shell, fs-write, fs-read, network, env, credentials, llm, dynamic-code, host-runtime, subagent}。**0004 的扫描器升级始终没有落到这份提交文件上**:仓库里 **3789** 条记录(0009)的 `tool` 仍全部是 `dsh-trust-check@0.1.13`,而 `package.json` 的 devDependency 已经是 `^0.2.1`(新记录会多带可选的 `previous` 上一版能力与 npm build provenance,见 `lib/capabilities.mjs:36-37`,但提交快照里一条都没有)。文件 `scannedAt` 全部落在 `2026-09-24T17:02:46–17:41:52Z`,即一次扫描快照;0009 只删了 13 个键、**新增 0 个**。与当前名单 URL join 为 **3728/16390(22.7%)**,孤儿 **61**——从 0005 的 47.5%、0007 的 28.5%、0008 的 25.4% 降到 22.7%,仍是分母持续放大稀释,不是旧扫描失效。语义见 [probes-and-decay/01](../probes-and-decay/01-probe-family.md);它除被 build-site 透传进 `docs/plugins.json`(`build-site.mjs:1620-1624`)外,**自 0009 起也直接在 `/p/` 详情页渲染为第一方能力审计卡片**(`build-site.mjs:1426-1478`,未扫描条目标注 `未检出 / Not scanned`,绝不伪装成无风险)并汇总进指南实时审计表(`:736-745`)。

`added-dates.json` 的规则值得单独记一笔(0009 更新计数与行号):它是**唯一由维护者持续增补的提交边车**,键是条目 URL 原文(含 monorepo 子路径),值是首个 added 日期。**759** 个键里 **739 个对得上当前名单(4.5%)**,其余 **20 个**是被改名/换 URL 甩下的旧键(死键数量连续多轮稳定在 20),没人清理;也就是说 **15651 条完全靠推导**——build-site 先翻默认语言 README 的 `-p` 历史,再翻 `data/plugins/` 的 `--name-only` 账本,最后用 `lib/added-dates.mjs:15-21` 的 `--diff-merges=first-parent --diff-filter=A` 取最老一次新增;还推不出来就拒绝构建(`build-site.mjs:177-183` 注释,`:245-368` 推导,失败分支 `:361-367`)。人工键的用途因此很窄:**改名/换 URL 时把原日期钉回来**(否则新文件名的首个 added commit 会把老条目重新算成当天)。0009:键 687→**759(+72/−0,值零改动)**,对应本轮 **10 对** git 改名与若干子路径/仓名迁移;0008 为 645→687(+43/−1,对应实测 **10 对**改名,非此前误记的 12 对);0007 为 625→645(+23/−3)。

join 键统一是**条目 URL 原文**(含 monorepo 子路径),0007 起唯一例外是 cache-only 的 `$releaseHistoryV1`(键为小写 `owner/repo`,消费方必须先剥掉)。URL→repo/sub 的 decompose 在探针里各有一份实现且行为不一(stars/updates 丢 subdir,npm/readmes/screenshots/prune 保留)——已知重复债。0002 新增一份**共享**实现:`scripts/lib/terms.mjs` 的 `slugOf/termOf`,由 build-site 与 adopt-discussions 共用(此前两处各自小写化,劈了评论线程)。

实测数据卫生事实:**98 个 yml 带 CRLF**(0009,2026-12-19 实测;5→11→15→28→69→83→**98**——单调增长,至今无人拦);`validateEntries` 不查换行风格,`js-yaml` 容忍之,照常收录;`generate-readme` 已对 CRLF 免疫(`normalizeNewlines`)。另:`data/updates.json` 仍既不在 `.gitignore` 里、也从未被提交——本地跑一次探针就会在 `git status` 里冒出来,和它的兄弟文件不一致。

边车演进规律总账:0004–0009 连续六轮验证同一规律——**机器探针类提交边车(`stars`/`downloads`/`capabilities`)只随下架删除而缩小、从不随新收录扩大**(`capabilities` 0009 新增 0 / 删 13,`stars` 新增 0 / 删 4,`downloads` 0 变);真正增长的提交边车只有人工维护的 `added-dates.json`(+72);至于 legacy `screenshots.json`,0008 的 +1 源自社区 PR `#18969`,0009 两笔社区误写均被维护者回退,规律依然成立。

## 仓库散落与历史遗留产物(非主数据面)

除 `data/plugins/*.yml` 与五张提交边车外,仓库里还存在四类零脚本引用的历史/误提交文件,读仓库时需与正式数据面区分:

1. **根目录散落的 3 个 `.yml`**(0006 合并失误遗留,因 `readEntries()` 只扫 `data/plugins/*.yml` 而不入名单、不经 schema 校验):
   - `hj178250__dsh-exam-gen.yml`(`#15601`):带非法 `category: education`(不在 23 类 `CAT_IDS` 中),且**不在 `data/plugins/` 内**;
   - `runweok__dsh-auto-task.yml`(`#15078`):`category: workflow`,**不在 `data/plugins/` 内**;
   - `leotier196__dsh-lifeboard.yml`(`#14526`):`category: ui`,**与 `data/plugins/leotier196__dsh-lifeboard.yml` 逐字节重复**。
2. **`pr-body.md`**(仓库根,8 行):PR `#11682`(`koishi-fumo-code/dsh-fx-arena`)的 PR 说明正文草稿误提交至根目录(后多次在批量提交中被误改又恢复,如 `9fb2ced14`),无任何脚本或 workflow 读取。
3. **`data/icons/abdelrhmanwaelbishr__dsh-all-over-chinese-to-english.png`**:`data/icons/` 下唯一一张本地图片文件(随 PR `#14098` 误提交);对应条目 `data/plugins/abdelrhmanwaelbishr__dsh-all-over-chinese-to-english.yml` 的 `icon:` 字段实际指向 `https://raw.githubusercontent.com/abdelrhmanwaelbishr/dsh-all-over-chinese-to-english/main/icon.png`,仓库内无脚本引用 `data/icons/`。
4. **`design-mocks/`**(`a-minimal.html` / `b-warm.html` / `c-dark.html`):早期站点改版的三套静态设计稿(`297bb585b`,最终采纳 design B 暖纸卡片网格),不参与构建或部署。

## 待回答的问题

- [x] `added-dates.json` 的键与层级(0004 已核:键=条目 URL 原文;0009 复核 759 键中 739 个命中当前名单、20 个死键,其余 15651 条由 build-site 三路推导;2026-08-15 前的日期冻结 + 改名人工补录)
- [x] 边车 key 结构与 join → 见 [probes-and-decay/00-map](../probes-and-decay/00-map.md)
- [x] **0008 悬案结案(0009 已查清)**:`stars.json` 11556 行 diff 系维护者 `260ad6cda` 把缩进由 1 空格重排为 2 空格(值零改动);legacy `screenshots.json` 0008 +1 系社区 PR `#18969`(`8e6991bae`)误写,0009 两笔社区误写(`#22065`/`#24341`)已被维护者回退
- [ ] 同 URL 多语言/多分类冲突在 `validateEntries` 与 `build-site` parity 两层的分工细节
- [ ] **0002 新增**:`updates.json` 是否该补进 `.gitignore`(现在靠"没人提交"维持不追踪);0007 之后它内部还多了一个 `$releaseHistoryV1` 缓存,更该明确它只属于 cache
- [ ] **0002 新增,0009 持续增长**:CRLF 从 5→11→15→28→69→83→**98** 单调增长,是否该在 `pr-check` 加一条归一化守卫(而非只让下游免疫)
- [ ] **0004 新增**:20 个已改名条目的旧 URL 仍留在 `added-dates.json` 里(死键),要不要随改名一起清;以及 `dumpEntry` 不写 `icon` 的回写洞,是否该在有人加"读改写"工具前补上
- [ ] **0007 新增**:`publishedNpmName()` 是代码里的单条硬编码,要不要把它挪进数据(例如 `data/npm-aliases.json`),让"npm 身份"也走 schema 而不是走 if;以及 `$releaseHistoryV1` 与其余边车不是一个键空间,下一个消费方怎么避免再踩一次

## 正文

- 01 · 从 PR 到收录的数据生命周期(待写:新条目落地→首夜探针→出现在站点/市场/README 各面的时序)
