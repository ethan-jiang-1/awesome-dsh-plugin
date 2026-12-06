# registry-data · 数据模型

> 状态:**0008 边车“三减一增一不变”,且出现首个序列化重写假象**(基线 `upstream@9dd2d8e54`,2026-12-04)。`lib/entries.mjs`、schema 白名单、`ENTRY_KEYS`、`CAT_IDS` **连续三轮零 diff**。提交边车五个:capabilities 3805→**3802**(只减 3,仍 2026-09-24 扫描)、stars 1445→**1444**(值零改动,但全文件重排——见 §0008 第 3 条)、screenshots 289→**290**(**首次增长 +1**,legacy 文件不减反增)、`downloads.json` **624 不变**(0005 起连续四轮);`added-dates.json` 645→**687**(+43/−1,值零改动)。cache-only 侧零新增。规模数字换到 0008 census(**14730 条 / 9421 owners**)。最近核验:`9dd2d8e54`,2026-12-05;0007/0006/0005 层级的结论保留在各节。

## 0008 变更

1. **schema 零变化(连续第三轮)。** `scripts/lib/entries.mjs` 与六键白名单、`CAT_IDS`(23 类)、icon/tarball 形状规则本轮零 diff。本轮上游新增的 targeted 探针只动探针选择器(`PROBE_TARGET_REPO`),**不产生新键空间、不改边车形状**;新增条目 1636 个全部落进既有字段集。
2. **screenshots.json(legacy)首次增长。** 289→**290**:+1 键 `shuxidemosheng/dsh-skill-doctor`(本轮新收录条目),零删除,孤儿 0。这打破了「边车只随下架收缩、不随收录增长」的多轮模式——该文件号称“已停用→prune 渐进清空”,却为一条新条目添了行;谁在写(prune 反向?人工?)未查。
3. **stars.json 的全文件重写是假象,不是重采样。** diff 11556 行看似全换,语义比较:除随仓下架移除 1 键(`nonentity303/dsh-plugin-manager`)外**值 100% 零改动**,`checkedAt` 仍 `2026-08-19`(前 2000 键 1442 个)——**不是新采样**,历史采样纪律不变。但蹟跡的是:本轮 `probe-stars.mjs` 零 diff,重排是谁写回的(上游维护者本地未提交版本?手工格式化?)待查。教训入档:**边车“全文件 diff”≠重采样,判定必须看值字段与日期。**
4. **added-dates 645→687(+43/−1,值零改动)。** 删键 1 个(`zhiqiangme/…/archive/dsh-opencode2api`,随仓下架);43 个新键是改名/换 URL 钉日期,本轮未逐条核对对应关系(沿 0007 方法论);死键稳定在 **20**;join 667/14730,其余 14063 条由 build-site 三路推导。
5. **capabilities 仍是 2026-09-24 那次扫描。** 3802 条全部 `dsh-trust-check@0.1.13`、`scannedAt` 全部落在 `2026-09-24T17:02:46–17:41:52Z`;新增键 0、删 3(随仓下架:`SiriusWJ/dsh-updater-npm`、`nonentity303/dsh-plugin-manager`、`Witherwithwinter/DeepSeek-Balance-Whale-Widget-Bowl`)。对 14730 条名单 join **3742(25.4%)**(0007 为 28.5%),孤儿 60 不变——继续分母效应。devDependency `^0.2.1` vs 记录 `0.1.13` 的扫描器落差仍未收敛;新增 1636 条里能力披露覆盖 **0 条**(“边车只随删除缩小”连续第四轮,本轮唯一例外是上面的 screenshots +1)。
6. **根目录仍散落 3 个 plugin yml**(0006 起就在,原样);CRLF 继续单调长:69→**83**(2026-12-05 实测,5→11→15→28→69→83,第九轮无人拦)。

## 0007 变更(历史,基线 `8f1a1800e`)

## 0007 变更

1. **schema 零变化。** `scripts/lib/entries.mjs` 与白名单(六键 `url name category description icon tarball`)、`CAT_IDS`(23 类)本轮零 diff;没有新字段、没有新类目。下面各节关于字段规则的结论原样有效,行号也仍是该文件当前的行号。
2. **三个边车继续只减。** capabilities −8、stars −2、screenshots −1,downloads 624 键不动(0005 起连续三轮);`added-dates.json` 是唯一变大的(键 625→645,+23/−3;文件行 +24/−4,值零改动)。
3. **capabilities 仍是 2026-09-24 那次扫描。** 3805 条记录的 `tool` 全部 `dsh-trust-check@0.1.13`、`scannedAt` 全部落在 `2026-09-24T17:02:46–17:41:52Z`,**新增键 0 个**(只删了 8 个),`previous` 字段一条都没有;对 13136 条名单 join 到 **3745(28.5%)**,孤儿键 **60**(0005 时 3764/7924 = 47.5%)。覆盖率继续下滑仍是分母效应。
4. **`updates.json` 的键空间多了一个例外。** `$releaseHistoryV1`(cache-only,`lib/release-history.mjs:7`)的键是**小写 `owner/repo`**,不是条目 URL 原文;`probe-updates.mjs:80-81` 读出后立刻从 map 里 `delete`,`build-site` 也只把它拆成 `docs/release-history/` 分片、从不写回 `docs/updates.json`。所以"提交边车五个 / cache-only 五个"的口径不变,§join 那条规则也不变——只是多了一个必须显式剥掉的键。
5. **npm 归属第一次有代码级例外。** `scripts/lib/npm-name.mjs`(12 行,`npm-name.test.mjs` 6 例)让 `tests4gptplay/dsh-dots` 的经典条目解析到已发布的 `@tests4gptplay/dsh-dots`,其余条目一律用 `package.json` 声明名。这是探针侧的身份修正,不是 schema 变化;但它确实破了下面那条"npm 键只能由 registry 的 `repository` 字段回链采集"的纯度——破法是**硬编码一条**,不是加字段。
6. **仓库根仍散落 3 个 plugin yml**(0006 起就在,上游合并失误):`hj178250__dsh-exam-gen.yml`、`leotier196__dsh-lifeboard.yml`、`runweok__dsh-auto-task.yml`。`validateEntries` 与 build-site 只认 `data/plugins/`,所以它们不进名单、也不触发 schema 校验;`ls data/plugins/*.yml` = 13136 不含它们。

## 定位

`data/` 是全仓库唯一人工编辑层:`data/plugins/*.yml` 一个插件一个文件(实测 **14730 个**(0008 基线,2026-12-05),来自 **9421 个不同 owner**;0007 为 13136/8460,0006 为 11744/7652,0005 为 7924/5114,0004 为 6704/4298,0003 时 4489 条 / 2821 owner,0002 基线 4392,初问快照 2286;全部满足 `<owner>__<repo>.yml` 命名,monorepo 子包形如 `owner__repo--packages-my-plugin.yml`,sub 用单 `-` 连接)。除 `plugins/` 外的 data 文件全部是机器写或冻结的派生物(拓扑见下)。为什么一文件一插件:以前所有人往 README 同一分类的同一位置追加,合并一个 PR 就撞掉下一个--独立文件永不冲突(contributing.md:47)。投稿者也不必再 regenerate README(合并后由 main 重生成,见 [readme-pipeline](../readme-pipeline/00-map.md))。

## 条目 schema(validateEntries 白名单,scripts/lib/entries.mjs:169-256)

| 字段 | 规则 |
|------|------|
| `url` | 必须 `https://github.com/<owner>/<repo>[/tree/<branch>/<sub>]`;全列表唯一 |
| `name` | 显示文本,惯用 `owner/repo`(子包加 `#subname`)。**0002 新增硬规则(:202-208)**:写成 owner/repo 形式的 name **必须等于 url 的 owner/repo**(大小写不敏感;`#` 之后自由;纯显示名如 "Session Lens" 不受查)。理由:#5756 查出 6 条"名字指着一个仓库、链接指向另一个",其中 5 条的名字仓库**根本不存在**——"the name is the link text, so it must name the repository the link goes to" |
| `category` | ∈ CAT_IDS(23 个:`agi ui usage theme model identity session memory tools wsl browser vision voice docs skill workflow git notify dev security remote market fun`;wsl 为 0001 新增,#3664;0002/0003/0004 窗口内未增删)|
| `description.en` | 必填,单行 |
| `description.zh` | 可省;存在即非空非换行;**未知 locale(如 ja)拒绝** |
| `icon` | **0004 新增,可省**(:120-134 `iconProblem`,:247-253 调用):必须是 https,host ∈ ICON_HOSTS 四域(`raw.githubusercontent.com`/`user-images.githubusercontent.com`/`camo.githubusercontent.com`/`github.com`),且 pathname 以 `.png/.jpg/.jpeg/.webp` 结尾(大小写不敏感)。SVG 与第三方图床一律拒。github.com 只校验 host+扩展名,不像 tarball 那样要求路径含 `/releases/` |
| `tarball` | 可选;仅 GitHub 域 https `.tgz/.tar.gz`,github.com 路径必须含 `/releases/`(TARBALL_HOSTS 三域)|

- 显式禁项:**手写 `npm:` 键被校验拒绝**——npm 归属只能由 registry 的 package.json `repository` 字段回链自动采集,"防止某个包把自己挂到并未认领它的仓库上"(contributing.md:220-222)。这靠白名单实现:`ENTRY_KEYS`(:166)现在是 `url name category description icon tarball`(加上 `readEntries` 注入的 `file`),报错文案会把允许的六个键**逐个列出**(:176-181),所以 0004 加了 `icon` 之后,这条报错也跟着变了口径。
- YAML 手写高频错误已内建诊断:`description` 含 `": "` 未引号 → readEntries 定位肇事行并给出改写建议。**0002 起语法错误还有一道兜底**:pr-gate 会先解析每个变更的 `.yml`,不合法就报 `文件:行号`(#4680 的 `zh:` 行是 GBK 乱码,曾被静默丢弃五天)。
- dumpEntry 省略空翻译键("未译"≠"译成空"),lineWidth -1 超长单行、双引号风格。
- **0004:`icon` 的信任边界是一次纯形状校验,不是一次拉取。** 判据只有"https + 四域 + 位图后缀";没有探测这个 URL 是否 200(与 tarball 有 `probe-tarballs` 兜底 404 不同),也没有尺寸/大小/去重检查。所以死图标不会被摘,只由消费端回退到作者头像——"不会让访客去不可担保的图床取图"这句承诺只保证**取图源是 GitHub**,不保证图还在。
- **0004:`icon` 的执行点集中在别处。** `validateEntries` 在全仓库只有 `generate-readme.mjs:95` 一个调用方,所以 `icon` 规则实际在 pr-check 的再生成步骤(pr-check.yml:206/210)和合并后的 sync-readme(sync-readme.yml:83)上生效;`build-site` 只 `readEntries()` 后把它透传进 `docs/plugins.json`(build-site.mjs:48-52, :1169,缺省即省略),不重校验,`README` 也不渲染它。本轮 13 条带 `icon` 的条目全部落在 `raw.githubusercontent.com`。
- **0004:`readEntries` 的 `file` 现在是 POSIX 路径**(:68-75 `toPosix`,:105 注入)。原因不是跨平台洁癖:`file` 会被 echo 进 `::error file=…` 注解,并与 `git diff --name-only` 的输出比对,两者在任何平台都是 POSIX;Windows 上 `path.join` 给出的 `data\plugins\x.yml` 与 git 的打印永不相等,`check-submission.mjs` 于是回"没有新增/修改的条目文件——nothing to verify"并以 `ok:true, checked:0` 退出(:506-509)——一个把"通过"与"根本没跑"混成同一结果的失败模式。这个洞的代价是:pr-gate 只能用 `checked === 0` 兜底,把它变成一条"gate examined no entries"的红 check(pr-gate.yml:269, :346-348),作者看到的是"重跑一遍/这是 gate 的 bug",而问题既不在他的条目、也不在重跑。CI 全在 `ubuntu-latest`,所以真实触发面是 Windows 本地跑 check-submission。
- **同类 bug 已出现过一次**:`lib/added-dates.mjs:18` 早就在自己的边界上做 `file.replaceAll('\\','/')`。同一类分隔符假设散落在两个模块里,0004 修的是更靠上游的那一处;回写方向还留着一个同类洞——`dumpEntry`(:265-274)只写 url/name/category/description/tarball,**不写 icon**,任何"读进来再写回去"的工具都会静默丢掉这个字段(目前唯一调用方是一次性的 migrate-to-yaml.mjs,所以还没人踩到)。

## 分类体系(0008 census,2026-12-05;0007 段保留作历史)

**0008 头部**:ui **2917(19.8%)**、tools 2175、session 1153、workflow 934、dev 790,前五类合计 **7969 / 54.1%**;技术标签仍 **34 组**,命中至少一个 **10994/14730(74.6%)**;中文描述齐备 **14060/14730(95%)**;monorepo 子包 **1482 条 / 937 仓**。类目占比漂移不大:tools +0.2pp、workflow +0.3pp、docs/voice/fun +0.1pp,dev/git/market 微降。

共 23 类全部有脚本看守(generate-readme ↔ contributing.md ↔ reorder-categories.py 三处联动:改序重排要动 CAT_IDS 与 locales 两个 categories 块再再生 README)。**0007 头部**:ui **2620(19.9%)**、tools 1918、session 1024、workflow 799、dev 718,前五类合计 **7079 / 53.9%**;中段顺序已经翻过——0004 时 dev 474 > workflow 442,0007 是 workflow 799 > dev 718。技术标签仍是 **34 组**,命中至少一个 **9753/13136(74.2%)**;中文描述齐备 **12547/13136(95%)**;monorepo 子包 **1328 条 / 838 仓**。

**旧表(原标题写的是 "2026-10-24",但这串数相加 = 7924,对不上那天——它对应的是 0005 基线;保留作对照)**:ui 1558(19.7%)、tools 1061、session 567、dev 474、workflow 442、model 419、usage 418、memory 344、theme 310、notify 287、skill 285、fun 261、remote 238、security 216、browser 165、git 161、vision 161、docs 127、market 112、voice 102、wsl 82、identity 80、agi 54;前五类合计 51.8%。taxonomy 是活的:usage/vision/security/browser/git/docs/remote/voice/wsl 都是长胖后新增或拆出来的(注:wsl 尚未写进 contributing 的"拆分名单"原文,上游文档滞后)。

**wsl 类抽查**:0008 口径 **90 条(0.6%)**;那位 owner `173787247` 全表仍 **70 条**(与 0004 的 70→70 同数,仍在 census Top 12)。0004 记的"80 条里 68 条来自同一作者、浓度 85%"未在本轮重算,引用时按 0004 口径。schema 侧 wsl 没有专属变化;双语类目名 wsl: 'WSL & Windows Interop'/'WSL 与 Windows 互操作',CAT_EMOJI 🐧(entries.mjs:43)。下载转化沿用的仍是旧数据,不能据此断言当前需求。

**0002 勘误(普查脚本)**:census.py 的手写 YAML 解析器此前不剥行内注释,两条把 PR 模板注释一起粘进 `category:` 行的投稿(js-yaml 认为合法,读作 tools/model)会在 ① 表里凭空长出两个类目。已修(`strip_comment`,只切"前面是空白且不在引号内"的 `#`,URL 的 `#sub` 与描述里的 `#tag`/`#12B7F5` 都不受影响),tools 576 / model 213 是 0002 口径下修正后的数(2026-10-24 已是 878 / 362)。

主题类特殊通道:**Themes & Appearance(theme)**下的条目自动进入 dsh-market 的 Themes Tab 一键安装。

## 边车 JSON 与 CRLF 现象

| data 文件 | 写入方 | git 追踪? | 说明 |
|-----------|--------|-----------|------|
| `stars.json` | probe-stars | ✅(刻意不 ignore) | 提交的地板,保证"抓取失败保留旧值" |
| `downloads.json` | probe-downloads | ✅ | 独立 downloads-v1 |
| `added-dates.json` | 人工(冻结基线 + 改名锚定) | ✅ | **键 = 条目 URL 原文**(含子路径),不是 slug;687 键(0008),值纯日期/ISO 时间戳。2026-08-15 前的日期冻结于此,之后只做人工锚定,其余由 build-site 从 git 推导 |
| `screenshots.json`(legacy)| 人工(已停用)→ prune 渐进清空 | ✅ | 有终点的 fallback;**0008 反例:+1 键**(新收录 `shuxidemosheng/dsh-skill-doctor`),见 §0008 第 2 条 |
| **`capabilities.json`(0002 新增)** | `scripts/probe-capabilities.mjs` | ✅ | 见下 |
| `npm-map.json` / `readmes.json` / `tarballs.json` | 各探针 | ❌(.gitignore 明列)| 只在 Actions cache |
| `updates.json` | probe-updates | ❌ **从未进过 git 历史** | 只在 updates-v1 cache;0001 误记为已提交,0002 更正。0007 起内部多一个 `$releaseHistoryV1` 键(小写 `owner/repo` → Release 历史,见上),读入后必须立刻剥掉,否则会被当成一条 URL 条目 |
| `screenshots-declared.json` / `-live.json` | probe-screenshots | ❌(.gitignore)| 刻意不缓存,重算免费 |
| **`releases.json`(0006 新增)** | `scripts/probe-releases.mjs` | ❌(.gitignore:17)| **cache-only 第五个**;逐条 `{statistics:{downloads,checkedAt}, manifest:{version,enginesDsh,peerDependencies,tarball,checkedAt}}`;**当前没有任何 workflow 调 probe-releases**,仓库与 Actions cache 里都不会自动出现它(消费口径见 contributing.md「GitHub Release statistics」)|

**`capabilities.json` 的形状(0002 新增边车)**:`{url: {version, spec, capabilities[], redLines[], scannedAt, tool}}`,`capabilities` ∈ {shell, fs-write, fs-read, network, env, credentials, llm, dynamic-code, host-runtime, subagent}。**0004 的扫描器升级始终没有落到这份文件上**:仓库里 **3802** 条记录(0008)的 `tool` 仍全部是 `dsh-trust-check@0.1.13`,而 package.json 的 devDependency 已经是 `^0.2.1`(新记录会多带可选的 `previous` 上一版能力与 npm build provenance,见 `lib/capabilities.mjs:36-37`,但这里一条都没有)。文件 `scannedAt` 全部落在 2026-09-24T17:02:46–17:41:52Z,即一次扫描快照;0008 只删了 3 个键、**新增 0 个**。与当前名单 URL join 只有 **3742/14730(25.4%)**,孤儿 60——0005 时 3764/7924 = 47.5%、0007 时 28.5%——分母 4489→6704→7924→11744→13136→14730,是覆盖率被新条目稀释,不是旧扫描失效。语义见 [probes-and-decay/01](../probes-and-decay/01-probe-family.md);它被 build-site 透传进 `docs/plugins.json`,**站内页面不渲染**。

`added-dates.json` 的规则值得单独记一笔(0004 已核对,0008 更新计数):它是**唯一被人工改写的边车**,键是条目 URL 原文(含 monorepo 子路径),值是首个 added 日期。687 个键里 **667 个对得上当前名单**(4.5%),其余 **20 个**是被改名/换 URL 甩下的旧键,没人清理;也就是说 **14063 条完全靠推导**——build-site 先翻默认语言 README 的 `-p` 历史,再翻 `data/plugins/` 的 `--name-only` 账本,最后用 `lib/added-dates.mjs:15-21` 的 `--diff-merges=first-parent --diff-filter=A` 取最老一次新增;还推不出来就拒绝构建(build-site.mjs:173-176 注释, :240-362,失败分支 :356-362)。人工键的用途因此很窄:**改名/换 URL 时把原日期钉回来**(否则新文件名的首个 added commit 会把老条目重新算成当天)。0008:键 645→687(**+43/−1**,值零改动);删键 1 个随仓下架;43 个新键的日期未逐条核对(沿 0007 方法论,它们对应本轮 12 对改名与若干迁移)。0007:当时 +23/−3,其中 2 删键有改名对应、1 个没有。

join 键统一是**条目 URL 原文**(含 monorepo 子路径),0007 起唯一例外是 cache-only 的 `$releaseHistoryV1`(键为小写 `owner/repo`,消费方必须先剥掉)。URL→repo/sub 的 decompose 在探针里各有一份实现且行为不一(stars/updates 丢 subdir,npm/readmes/screenshots/prune 保留)——已知重复债。0002 新增一份**共享**实现:`scripts/lib/terms.mjs` 的 `slugOf/termOf`,由 build-site 与 adopt-discussions 共用(此前两处各自小写化,劈了评论线程)。

实测数据卫生事实:**83 个 yml 带 CRLF**(0008,2026-12-05 实测;0007 时 69,2026-10-24 时 28 个,0003 时 15,0001 时 11,初问 5——单调增长,至今无人拦);validateEntries 不查换行风格,js-yaml 容忍之,照常收录。generate-readme 已对 CRLF 免疫(`normalizeNewlines`)。**0002 新增一条同类观察**:`data/updates.json` 既不在 .gitignore 里、也从未被提交——本地跑一次探针就会在 `git status` 里冒出来,和它的三个兄弟(npm-map/readmes/tarballs 都在 .gitignore)不一致。

0004 边车 diff 观察(历史):`added-dates.json` 525→548 键(+25/-2,全是改名钉日期,值零改动);`stars.json` 1472→1464 键(删 9 加 1,只随条目删除减);`capabilities.json` 3844→3843 键(**只减 1、零新增**,仍是 2026-09-24 那次扫描);`downloads.json` 本轮文件未动(624 键);`screenshots.json` 继续整文件轮转。一句话:**边车随名单删除而缩小,从不随名单增长而扩大**——0004 新增 2255 条里能力披露覆盖 0 条;0005 新增 1281 条里同样 0 条,且边车又因删除缩了 22 行。**0008 仍是同一结论**:新增 1636 条里能力披露覆盖 **0 条**(capabilities 新增键 0、删 3),stars −1,只有 added-dates 这个**人工**文件在长;唯一反例是 legacy screenshots.json +1(见 §0008 第 2 条)。**0008 新增一条观察**:stars.json 出现全文件序列化重写但值零改动(见 §0008 第 3 条)——边车 diff 从此要先做语义比较再下结论。

## 待回答的问题

- [x] added-dates.json 的键与层级(0004 已核:键=条目 URL 原文;0007 复核 645 键中 625 个命中当前名单、20 个死键,其余 12511 条由 build-site 三路推导;2026-08-15 前的日期冻结 + 改名人工补录)
- [x] 边车 key 结构与 join → 见 [probes-and-decay/00-map](../probes-and-decay/00-map.md)
- [ ] 同 URL 多语言/多分类冲突在 validateEntries 与 build-site parity 两层的分工细节
- [ ] **0002 新增**:`updates.json` 是否该补进 .gitignore(现在靠"没人提交"维持不追踪);0007 之后它内部还多了一个 `$releaseHistoryV1` 缓存,更该明确它只属于 cache
- [ ] **0002 新增,0004 加剧,0007 继续**:CRLF 从 5→11→15→28→**69** 单调增长,是否该在 pr-check 加一条归一化守卫(而非只让下游免疫)
- [ ] **0004 新增**:20 个已改名条目的旧 URL 仍留在 added-dates.json 里(死键),要不要随改名一起清;以及 `dumpEntry` 不写 `icon` 的回写洞,是否该在有人加"读改写"工具前补上
- [ ] **0007 新增**:`publishedNpmName()` 是代码里的单条硬编码,要不要把它挪进数据(例如 `data/npm-aliases.json`),让“npm 身份”也走 schema 而不是走 if;以及 `$releaseHistoryV1` 与其余边车不是一个键空间,下一个消费方怎么避免再踩一次
- [ ] **0008 新增**:stars.json 被全文件重排但 `probe-stars.mjs` 零 diff——重排是谁写回的(上游维护者本地版本?手工格式化?);以及 legacy screenshots.json 为一条新条目 +1 键,写入方是谁(prune 不该增,人工?)——两个都指向“上游有人手改边车”的可能,值得下轮核对提交者身份

## 正文

- 01 · 从 PR 到收录的数据生命周期(待写:新条目落地→首夜探针→出现在站点/市场/README 各面的时序)
