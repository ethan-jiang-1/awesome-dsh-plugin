# system · 全局运转图

> 状态:**0009 已核验**(基线 `upstream/main@edb224dca`,2026-12-19,本文行号以该基线为准)。本轮(窗口 `9dd2d8e54..edb224dca`,15 天 / 3020 commits / 2417 files / +19754 −3198)是**下载口径扩展 + 站点 SEO/AdSense 治理轮**:`probe-downloads.mjs` 与 `download-window.mjs` 合并 `npmjs.org` + `npmmirror` 双源下载量;`site/` 新增 10 篇双语原创指南与 8 个旗舰分类编辑层,`build-site.mjs`(1325→**1795** 行)上线索引质量门(`stars >= 15 || downloads >= 5000`)与详情页零 AdSense + 能力审计卡片;`check-site-health.mjs`(168→**156** 行)改读 `/catalog.json`;`build-site.yml`(366→**395** 行)为声明/活体截图增设独立 `screenshots-v1-` 缓存(`#22117`);`contributing.md`(300→**308** 行)补 pnpm 24h 冷却与 `allowBuilds` 实测;`#2976` 集中清掉 64 条失效条目。**拓扑仍是 probe→lib→build 三层,没有被这次改动打破**;规模上 `scripts/` 仍 **54 个 `.mjs`**(顶层 40 + `lib/` 14,含 **15 个 `*.test.mjs`**),总行数 8301→**8971** 行(workflow 实际点名 **8 个唯一测试**,7 个未接入 CI);workflow 十条零增删,仅 `build-site.yml` 有 diff;`site/` 扩至 **11 个顶层文件 + `assets/` 12 个静态文件**。最近核验:`edb224dca`,2026-12-19。历史层级:0008(基线 `9dd2d8e54`,2026-12-04,定向探针 `lib/probe-target.mjs` + `check-probe-target.mjs` 与截图缓存击穿 `lib/screenshot-bust.mjs`,scripts 49→54、测试 13→15);0007(基线 `8f1a1800e`,2026-11-25,Release 历史分片发布面 + 8 条 workflow 加 `repository_owner` fork 门);0006(基线 `29b3ed46e`,2026-11-18,Release 探针家族、`slugHref()`、市场索引名仲裁、downloads 缓存回写 `#14322`);0004 的变更见下文 ⭐0004 标注。

## 0009 变更

1. **下载量双源合并(`413e53fda`)。** `probe-downloads.mjs`(236→**331** 行,+104/−9)与 `download-window.mjs`(16→**84** 行,+68)、`download-window.test.mjs`(23→**72** 行,+50/−1)合并 `npmjs.org` 与 `registry.npmmirror.com` 同窗口 30 天下载量(`combineDownloads()` 产 `{downloads, npm, npmmirror, checkedAt, start, end}`):npmmirror 返回 404 按 0 计,请求失败时沿用同窗口已缓存 `npmmirror` 或省略该键、绝不伪造 0,并设 `MIRROR_CIRCUIT_LIMIT = 30` 熔断与 `SKIP_NPMMIRROR=1` 开关;`build-site.mjs:1608-1613` 在 `docs/plugins.json` 透传 `downloadsNpm` / `downloadsNpmmirror`。
2. **站点原创编辑层 + SEO/AdSense 门控(`f3e312235`/`f6e573f9b`/`35dcd711c`/`2fa7741da`/`3dcd0d393`)。** `build-site.mjs` 从 1325 涨到 **1795** 行(+504/−34);`site/` 顶层从 7 个文件扩至 **11** 个(新增 `about.en.html` / `about.zh.html` / `guide-template.html` / `guides-content.mjs` 1034 行),另 `assets/` 12 个静态文件不变。新增 **10 篇双语原创指南**(含 2026 精选与 0.2.3+ 路由迁移、GEO `FAQPage`/`Dataset` JSON-LD 与实时审计统计表)、**8 个旗舰分类**(`ui/tools/session/workflow/dev/model/memory/theme`)编辑导语、`/p/` 详情页**第一方能力审计卡片**(`build-site.mjs:1426-1478`,消费 `capabilities.json` 与 `CAPABILITY_LABELS`)及可分享栈/审计链接;上线索引质量门(`build-site.mjs:1280-1283`:`stars >= 15 || downloads >= 5000` 才入 sitemap,其余长尾页 `noindex, follow` 但照常在线可浏览,sitemap 缩减约 90%);AdSense 收窄至原创编辑页与旗舰分类,`/p/` 详情页因嵌入第三方 README 明确零广告(`build-site.mjs:1505-1508`);ItemList JSON-LD 限 Top 50。
3. **线上体检改读 `/catalog.json` + targeted refresh 补截图缓存(`15f3b555d`)。**
   - `check-site-health.mjs`(168→**156** 行,+13/−25)不再数 `/sitemap.xml`——0009 之后 sitemap 仅含可索引子集,改从 `/catalog.json` 的 `items` 去重 `slug` 计数(`:46-56, :121`),与每个已渲染的 `/p/<slug>/` 详情页一一对应;
   - `build-site.yml`(366→**395** 行,+29)为 `data/screenshots-declared.json` / `data/screenshots-live.json` 增设独立 `screenshots-v1-` restore/save 步骤(`:169-180`, `:297-304`),防止 targeted refresh 跳过 `probe-screenshots.mjs` 时向 npm 发布剥离作者声明截图的目录(`#22117`),若缓存未命中则在 `:231-234` 兜底重探。
4. **投稿文档补发版坑与 `#2976` 集中清尸。** `contributing.md`(300→**308** 行,+8,`28de375b5` / `#21964`)在 `:108-114` 新增「Installing what you just published」:记录 DSH 0.2.2-rc.5(pnpm 11.28.5)下两项实测——`dsh plugin add <pkg>` 跳过 24 小时内新发版本,以及带原生构建脚本的依赖以 `ERR_PNPM_IGNORED_BUILDS` 阻塞同 profile 全部安装(需 `allowBuilds`,旧键 `onlyBuiltDependencies` 静默无效)。`260a6eefb` 执行 `#2976` decay 清理(−64 条失效条目、5 条改指)。
5. **五张提交边车计数(0009)**:`stars.json` **1440**(−4,join 1403 / 8.6%)、`downloads.json` **624**(不变,join 594 / 3.6%)、`added-dates.json` **759**(+72,join 739 / 4.5%)、`screenshots.json` **290**(净不变,两笔社区 PR 新增被维护者回退,join 290 / 1.8%)、`capabilities.json` **3789**(−13,join 3728 / 22.7%,仍停 2026-09-24 快照)。

## 0008 变更

1. **Targeted refresh:一次只保鲜一个条目的维护者操作。** `build-site.yml` 的 `workflow_dispatch` 新增 `target_repo` 输入(`owner/repo` 简写 = 只选根条目;monorepo 子包必须逐字给列出 URL;query/fragment/别名/未列出 target 一律前置失败),选择逻辑在 `lib/probe-target.mjs`(33 行)的 `listedProbeUrls()`/`selectProbeUrls()`;`probe-npm.mjs`/`probe-readmes.mjs` 各接受 `PROBE_TARGET_REPO`,targeted 模式**绕过新鲜度门、保留无关与历史行、跳过"未列出 key 清扫"**;`check-probe-target.mjs`(48 行)是 workflow 前置校验(`build-site.yml:103` 输入校验、`:224` `--require-cache`(0008 时为 `:212`):npm-map ≥90%、readmes ≥50% 覆盖其余列出 URL,拒收 target-only 缓存);操作手册 `targeted-refresh.md`(95 行,非 `.mjs`)。正常 push/nightly/untargeted 路径行为不变。
2. **截图 URL 内容版本(缓存击穿)。** `lib/screenshot-bust.mjs`(96 行)把探针记下的 ETag 变成发布 URL 的 `v` 参数(token 截 12 字符、不足 8 返 null = 照原样发布);`probe-screenshots.mjs` 顺手在探针响应里记录 `etag`(主机没给就省略键、不写 null);消费端在 `build-site.mjs:1637`(0008 时 `build-site.mjs` 1317→1325 行,0009 扩至 1795 行,细节归 site-surface)。动机:店面对同 URL 缓存一年,作者换了图、URL 不动,新图永远出不来。
3. **pr-check 两个新测试步 + build-site 挂同款**(`pr-check.yml:235-242`):`targeted-probes.test.mjs`(276 行,离线集成测试——临时树 + fetch 桩跑真探针,断言请求集恰好 2 次/子包不探/无关行保留)与 `screenshot-bust.test.mjs`(90 行,纯规则);`build-site.yml:111` 的 `node --test` 把 `targeted-probes.test.mjs` 与 `download-window.test.mjs` 一并点名(因此全仓 15 个测试里唯一被 CI 接入的是 **8** 个,非 9 个)。门禁视角的逐行读法在 [submission-gates/01](../submission-gates/01-pr-check-and-guard.md) §0008。
4. **边车计数(0008 历史)**:capabilities 3802(0007:3805)、stars 1444(1445)、screenshots 290(289)、downloads 624(不变)、added-dates 687(645);`updates.json` 仍不在 git(cache-only 不变)。

## 0007 变更

1. **Release 历史成为第三个发布面。** `probe-release-history.mjs`(90 行)不新建 workflow,挂在 `probe-updates.mjs` 尾部跑(`probe-updates.mjs:52-53`、`:334-339`);批量 **30 仓/查询**,每仓 **12 条/页**、最多 **256 条**,只收 `isDraft=false && isPrerelease=false`,body 截 **4 KB**;**240 查询/轮**(近期页 210、留 50 配额给别的探针)。`lib/release-history.mjs`(144 行)按 tag+commit 判断新旧页重叠再续接旧页,`REVALIDATE_MS = 7 天`后重扫旧尾。历史只活在 `data/updates.json` 的内部键 `$releaseHistoryV1`(cache-only),`build-site.mjs:1690` 调 `publishReleaseHistory()` 拆成 `docs/release-history/v1/<owner>/<repo>.json`(每仓 ≤1 MiB,总预算 900 MB 减站点现有体积),`docs/updates.json` 只标 `releaseHistory: true`、不内嵌历史。
2. **fork 安全门。** 八条 workflow 的 job 加 `if: github.repository_owner == 'awesome-dsh-plugin' || github.event_name == 'workflow_dispatch'`;`pr-check.yml` / `pr-gate.yml` 不加。对本仓库的直接后果见下面「定位」末句。
3. **npm 身份例外。** `lib/npm-name.mjs`(12 行)+ `npm-name.test.mjs`(29 行):`tests4gptplay/dsh-dots` 的经典条目在主仓被 Dot MCP 占用后仍解析到已发布的 `@tests4gptplay/dsh-dots`,其余条目一律用 `package.json` 声明名。
4. **tarball 安装命令加 `-w`。** 新增 `releaseTarballCmd()`,产出 `dsh plugin --profile web add -w "<tarball>"`——profile 本身是 pnpm workspace 根,不加会在根上失败。
5. **两处小修。** `probe-updates.mjs` 改 `tmp + rename` 原子写、压缩 JSON(不再 pretty-print)、Release 历史采集失败时保留旧缓存;`probe-readmes.mjs` 的 zh README 候选补 `docs/i18n/README.zh-CN.md`。

## 定位

awesome-dsh-plugin 是一台**把人工编辑压缩到最小、其余全部机器再生产**的注册表:**16390** 个人工维护的小 YAML(0009,覆盖 15788 个唯一仓库;0008 为 14730,0007 为 13136,0006 为 11744,0005 为 7924)投影成双语 README(由 main 合并后自动重生成,投稿者不再提交),再投影成静态站点(含 10 篇双语原创指南、8 个旗舰分类导语与全量 `/p/` 详情页)、一个 npm 目录包、一份 **format-1 插件市场索引**(0004 起),以及(0007 起)**每仓一个文件的 Release 历史分片**(`docs/release-history/v1/<owner>/<repo>.json`);收录由三道 fork-安全门禁把关;外部事实(stars/双源下载量/npm 归属/能力披露/存活)由探针家族夜间保鲜,失联条目进单一人审 issue。**0002 新增的两条外部防线**:一条盯**线上字节**(site-health,治"站点静默冻结",0009 改为核对 `/catalog.json`),一条盯**评论线程**(adopt-discussions,治"手工建的帖子 widget 读不到")。**0007 的 fork 门**把"只在上游生效"从约定变成 workflow 里的条件:八条 job 在 fork 上默认不跑,所以本仓看到的 README、边车、`docs/` 产物都是 merge 带进来的,不是在这里构建的。

## 一条 PR 的完整生命周期(0009 复核修订)

```text
贡献者                data/plugins/<owner>__<repo>.yml(唯一投稿物,README 不再随 PR 提交)
   │
   ├─ pr-check.yml(254 行,pull_request,fork 安全,零 token,共 17 步 = 3 步准备 + 14 步检查/测试/构建)
   │    stale-fork 守卫(计数=条目文件数)→ .yml 扩展名守卫
   │    → 条目必须在 data/plugins/ 一层(否则静默不收录的自洽漏洞)
   │    → ⭐0002:改了生成 README 行却没有任何 data/plugins/ 变更 → 拒(#5845/#3168)
   │    → generate-readme --check(仅当 PR 自己动了 README;比对 base.sha...head.sha,
   │      ⭐0002 修:此前比 merge ref,主分支前进后被判假红——96 个开放 PR 里 18 个中招,#5796)
   │    → awesome-lint
   │    → ⭐0004:4 个纯规则 node --test(added-dates / capabilities / adopt-discussions / entries-path,
   │      不联网、不要 token;新增那个专治 Windows 上 `file` 与 git 输出比不中)
   │    → ⭐0007:第 5 个纯规则测试 npm-name(Published npm identity)
   │    → ⭐0008:第 6/7 个:targeted-probes(fetch 桩跑真探针脚本,离线)、
   │      screenshot-bust(ETag→`v` 参数,纯规则);仓库共 15 个 *.test.mjs,
   │      被 workflow 实际点名接入 CI 的是 8 个唯一测试(pr-check 7 + build-site 2,
   │      其中 targeted-probes.test.mjs 两处重叠),其余 7 个未接入 CI
   │    → build-site 试跑(SKIP_PUBLISH_CHECKS=1)
   │    这些步骤的 npm ci 从 ⭐0004 起钉死 registry.npmjs.org(见"规模事实")
   │
   ├─ pr-guard.yml(216 行,hourly '37 * * * *',从 main 调度、处在 PR 爆炸半径外)
   │    抓"没有检查会运行"的两态:删 workflow 文件的 PR / 动 .github 的 stale fork
   │
   ├─ pr-gate.yml(375 行,workflow_run 于 PR check 完成后,基础仓库上下文,有 token)
   │    解析 PR → merge-base 提取 AR 类条目文件(git archive 只取数据不执行)
   │    → check-submission:dsh.bundle / 仓库≥1天 / 每 PR≤3 条 / 已收录仓库豁免
   │    → ⭐0002:每个变更的 .yml 必须能被 js-yaml 解析,否则报 文件:行号(#4680 挂 5 天)
   │    → check-run 判决 success | neutral(fail-open 放行)| failure
   │    ⭐0004:check-submission 拿到的 file 已是 POSIX 路径,"没跑"不再伪装成"通过"
   │      (此前的 Windows 路径 bug 会让它直接回 ok:true / checked:0 退出)
   │
   └─ regate.yml(373 行,every 6h)+ 人评(contributing 八维度,CI 只是前置条件)
        ⭐0002 七类理由:never / stale / aged / unverified / faulted(gate 自己跑挂,1h 冷却)
          / checkStaleRed(红 check 比 check 自己的代码还旧)/ passStale;绿灯满 48h 重访
        ⭐0002:红 check 只在"新鲜"时否决;aged/unverified/faulted 三类照常重问(#5533)

   ⭐0002 新增旁路:held-rescan.yml(262 行,每日 06:19)
        held: author 已修好 → tracking issue;0002 起 **gate 从未运行**(分支与 main 冲突、
        无 merge ref,#2202)也入列,新增 gate 列 ✅/—,补救是维护者 rebase;绝不自动摘标签

merge → push main
   ├─ sync-readme.yml(115 行,escalated):在 main 上重生成双语 README 并提交
   │    ⭐0002:检出 ref: main(排队等到的 sha 早不是 main)+ 三轮
   │      fetch/reset --hard origin/main/regenerate/push,三轮都输就显式红
   │      (2026-09-19 README 陈旧了八小时);仍是全仓唯一 contents: write
   │    ⭐0004:只多了 npm ci 的 registry env(+6 行),重生成逻辑未动
   │    ⭐0007:只加 fork 门(:50-53),README 生成逻辑与触发面零改动(0008/0009 零 diff)
   └─ build-site.yml(395 行;⭐0008 +48 target_repo 输入与预检;⭐0009 +29 screenshots-v1- 缓存):
        ⭐0002 新增触发 workflow_run on "Sync READMEs from data/plugins"
          ——bot 的 GITHUB_TOKEN 推送不触发 push,站点会永远慢一个 merge
        ⭐0002 探针门改事件白名单(schedule|workflow_dispatch):此前每次 README 同步
          都跑全量探针,有一次坐了 40 分钟(纯部署构建 ~12 分钟)
        ⭐0004:workflow_dispatch 新增 skip_probes=true(部署修复不必等一小时探针;
          2026-10-18 索引要赶在用户已经在用的时候上线)
        ⭐0009:新增 screenshots-v1- 独立 restore/save 缓存(:169-180, :297-304),
          修 targeted refresh 跳过 probe-screenshots 时发布无声明截图目录(#22117)
        push 构建:并发组 build-site-push(与 nightly 拆分)
        nightly('23 2 * * *',并发组 build-site-probe):PROBE_ALL 全量探针 → build-site
          → 等待 Pages artifact 可见(最多 90s,⭐0008)→ deploy pages(continue-on-error)
          → 发布 dsh-plugin-catalog / dsh-plugin-updates 到 npm(OIDC)
        探针清单:probe-npm / ⭐0009 probe-downloads(合并 npmjs + npmmirror 双源 30 天下载量)
          / probe-stars / probe-readmes / probe-updates(尾挂 Release 历史)
          + 每次非 targeted 构建都跑的 probe-tarballs / probe-screenshots / probe-capabilities
          (仓库提交的 capabilities.json 仍停 0.1.13 / 2026-09-24:0009 为 3789 条,join 3728/16390 = 22.7%)
        ⭐0004:逐条写进 docs/plugins.json 的可选 icon;并产出 docs/index.json
          (format 1 市场索引,只收"有 npm 包 + 精确版本 + 发布时间"的条目),发布前用 host 同款 parser 校验
        ⭐0007:probe-updates 尾部挂 Release 历史采集($releaseHistoryV1);构建时拆成
          docs/release-history/v1/<owner>/<repo>.json(每仓 ≤1 MiB,总预算 900 MB 减站点现有体积)
        ⭐0007:tarball 安装命令改 `dsh plugin --profile web add -w`;updates.json 改 tmp+rename 原子写 + 压缩 JSON
        ⭐0003(#6105):首页/分类页只 SSR 前 24 张;构建另写 hash-versioned catalog.json 客户端虚拟化
        ⭐0009:站点扩充 10 篇双语原创指南 + 8 个旗舰分类导语 + /p/ 能力审计卡片;
          SEO 索引门(stars>=15 || downloads>=5000,长尾页 noindex,follow);AdSense 仅限原创页与旗舰分类

⭐0002 新增:site-health.yml(50 行,每日 07:23)→ check-site-health.mjs(156 行;0003 时 152,0004 时 168)
     与 data/plugins 条目数比,落后 >tolerance(300)即红
     (dshmarket.com 曾静默冻结 18 天:3,363 页对 4,347 条,1,082 个插件没有页面)
     ⭐0004:页面数由首页改取 /sitemap.xml(因 0003 首页只 SSR 24 张导致每天假红)
     ⭐0009:页面数再从 /sitemap.xml 改取 /catalog.json(:46-56, :121)——因为本轮 SEO 门控
       只把高信号子集放进 sitemap,而 catalog.json 仍与每个 /p/<slug>/ 页面一一对应

⭐0002 新增:adopt-discussions.yml(75 行,discussion:created + 每周二 04:17 扫全量)
     把手工建的评论帖补上 giscus 的 sha1 marker 并移进 plugin 类目(不删/不并/不改标题)

decay-scan.yml(42 行,Mon 03:41):GraphQL 批扫全列表 → 单一 tracking issue,gone/archived/
    dormant/unbundled 四类 flag-only,不确定率>5% 熔断不发,永不自动删除(0009 落地 #2976 清 −64 失效条目)

⭐0007:8 条 workflow 加 fork 门(build-site / sync-readme / decay-scan / pr-guard /
    regate / held-rescan / adopt-discussions / site-health),条件都是
    `repository_owner == 'awesome-dsh-plugin' || workflow_dispatch`;本仓是 fork,
    于是这八条默认跳过,产物只能靠 merge 带进来。pr-check.yml(254 行)/pr-gate.yml(375 行)不加门——PR 事件要在 fork 上照跑。
```

## 贯穿全局的五个设计决策

1. **README 是投影但也是枢纽。** YAML→README(generate-readme)、README→站点(build-site parseReadme)、README→探针花名册。一份数据两次投影,每次投影各配守卫(marker 替换 + 全文 URL 集合校验;bilingual parity 五检)。改数据只有一个入口,读数据却认 README——这是理解全仓库行为的钥匙。
2. **判决必须自我声明其局限。** gate 分不清「通过」与「没查过」时宁可显式失败;配额紧张放行的条目标 neutral 并留给 regate 重访;scan-decay 不确定率超 5% 整份报告不发;`check-site-health` 取数失败一律 exit 1。"a stale red gets noticed by its author, a stale green gets merged." **0002 把这句话推广成一条通则**:不仅 gate 判决会过期,**红 check 本身**也会过期(它可能是在门禁代码还旧的时候红的)。**0004 补了一个反面样本**:Windows 路径 bug 期间,check-submission 在"一条都没比对到"时写下 `ok:true, checked:0` 就退出——`ok` 为真而 `checked` 为零,两个字段各自都"对",合起来是一次假通过。这一层唯一的兜底在 pr-gate:它把 `checked === 0` 当真异常,报一条红 check 说 "The gate checked nothing"——说白了是**下一层替上一层擦屁股**,脚本自己并没有承认"我没跑"。**判决的正确性不能只由判决自己声明。**
3. **workflow 永不写仓库(唯一例外仍是 README bot)。** 部署链 `contents: read`;探针成果活在 git 提交地板(stars/downloads/capabilities)+ Actions cache + "与快照合并";唯一动 committed 文件的是维护者手动工具(prune-legacy-screenshots / maint-rebase)与 sync-readme.yml(bot 提交 README)。0002 新增的两条 workflow 都只读仓库(adopt-discussions 写 Discussions,site-health 只读网页)。**0004 的两个新产物也不破坏这条**:`docs/plugins.json` 的 `icon` 与 `docs/index.json` 都写在 `docs/` 下,而 `docs/` 在 `.gitignore` 里(:9),构建只把它交给 Pages/npm,从不提交。**0007 的 Release 历史分片与 0009 的指南页、审计表同样落在 `docs/` 下,不产生新的提交面**;但 fork 门把例外**再收窄了一格**:在 fork 上唯一那个 `contents: write` 也被跳过,于是"谁能写仓库"不再是仓库的不变式,而是 `repository_owner` 的取值。
4. **错误信息承担教学职责,并按"谁该动"分向。** 该作者动手的:子路径写错给出候选目录与可粘贴修正、stale-fork 给三行恢复命令、"127 submissions wearing a coat" 的拆分劝告、**0002:非法 YAML 给文件:行号与复现命令**;**0004:`icon` 报错点名违规值(如 "must be hosted on GitHub (got evil.example)"/"must point at a raster image"),但不列出允许的四台主机——方向对、照做不了,见 [submission-gates](../submission-gates/00-map.md)**;时间能解决的:明说 "nothing to do, no need to resubmit";**0002 新增第三类——只有维护者能动的**:分支冲突导致 CI 从未运行 → held-rescan 入列并写明补救是 rebase。**0004 的 registry 覆盖注释属于同一类**:它解释了为什么 CI 要绕过 lockfile 里的源(2026-10-19 的 503/504),让下一个人不必再猜一遍。
5. **常量即事故刻度。** 每个阈值注释都指名一次翻车(#1348/#1554/#1608/#1619/#1635/#1673/#1701/#1794/#2797、2026-08-18 配额挤兑、2026-08-25 三义 403、#3512 catalog 冻结三天/#3417/#3698 READMEs 卡旧值/#4196 commit floor 误拦/8-30 218 个 README 冲突 PR/9-07 held 积压 11 件),0002 又添一批:**#4680 乱码挂 5 天、#5083 fault 挂 9 天、#932 超龄 run 打死 7/8 轮、#5533 被跳过 9 次、#5796 18/96 假红、#5845 README-only 投稿、#2202 分支冲突无人管、2026-09-15 两条目被改写到当天、2026-09-19 README 陈旧八小时、2026-09-22 探针误跑 40 分钟、dshmarket.com 冻结 18 天、2026-09-24 giscus 大小写劈线程**,0004 再添三条:**2026-10-19 npmmirror 的 503/504 把 `npm ci` 挂住几十分钟、2026-10-10 起 site-health 因首页改虚拟化而每天假红(10-19 报 48 页对 5,945 条)、2026-10-18 索引修好却等不起一小时探针(才有了 `skip_probes`)**。**0007 的刻度第一次是预算而不是翻车**:Release 历史自查了 30 仓/查询、12 条/页、每仓 ≤256 条、240 查询/轮(近期 210 + 留 50 配额)、7 天重扫旧尾、单文件 1 MiB、站点总预算 900 MB 减现有体积(`lib/release-history.mjs:8-12`、`:111-143`);唯一的新事故是**2026-11-23 npm 镜像把 `0.0.0-stage` 占位版当 `latest`**(`ERR_PNPM_TARBALL_EXTRACT … Invalid checksum for TAR header`),催生 `contributing.md:184-191` "看产物不看回显"。**0009 再添三组实测刻度**:(a) 2026-12-11 实测 0 星 npm 包因镜像与扫描机器人中位月下 ~1,100(p95 ~3,248),故索引质量门定在 `stars >= 15 || downloads >= 5,000`(`build-site.mjs:1273-1282`);(b) `#22117` targeted refresh 跳过截图探针导致 npm 发布无声明截图目录,故为 `screenshots-declared/live` 单独建 `screenshots-v1-` 缓存(`build-site.yml:169-180`);(c) 2026-12-03 在 DSH 0.2.2-rc.5(pnpm 11.28.5)实测 24h 发布冷却与原生依赖 `ERR_PNPM_IGNORED_BUILDS` 10/10 阻塞同 profile 安装(`contributing.md:108-114`)。读这份源码约等于读它的故障史——这正是它适合消化学习的原因。

## 规模事实(0009 基线,2026-12-19)

条目 **16390** / 唯一仓库 **15788**(0009 census;较 0008 的 14730 条 / 14174 仓净增 **+1660 条 / +1614 仓**,+11.3%;文件级对账口径新增 1789 / 删除 129 / 原地改类 5,git diff 口径 `data/plugins/` 2395 文件:A=1779 / D=119 / M=487 / R=10 对)· 独立 owners **10414**、23 类、ui 最大 **3274(20.0%)**· monorepo 子路径条目 **1654**(来自 **1065** 仓)· 上游节奏 0009 单次 **3020 commits / 15 天**(`9dd2d8e54→edb224dca`,2026-12-04→12-19;**2417 files、+19754/−3198**,含 `data/plugins/` 2395 files + 2 份 README + 20 个非插件工程/站点/边车/文档文件;附正:0008 上游实为 2513 commits / 2050 files / +22683 −8147)· workflows **10 条**(零增删;0009 仅 `build-site.yml` 366→**395** 行有 diff,其余 9 条零 diff)· scripts **8971 行 / 54 个 `.mjs`**(顶层 **40** + `lib/` **14**;含 **15 个 `*.test.mjs`** 共 1347 行,非测试 39 个共 7624 行;另有 3 个非 `.mjs` 文件:`maint-rebase.sh` / `reorder-categories.py` / `targeted-refresh.md`),workflow 中 `node --test` 实际点名 **8 个唯一测试**(`pr-check.yml` 7 个 + `build-site.yml` 2 个,`targeted-probes.test.mjs` 两处重叠),**7 个未接入 CI**· `site/` **11 个顶层文件 + `assets/` 12 个静态文件**(共 23 文件;0009 新增 `about.{en,zh}.html`、`guide-template.html`、`guides-content.mjs` 4 个顶层文件)· **5 张提交进 git 的边车**(0009 计数:`stars.json` **1440** / `downloads.json` **624** / `added-dates.json` **759** / `screenshots.json` **290** / `capabilities.json` **3789**,其中 `capabilities` join 3728/16390 = 22.7%)与 **7 张 cache-only(不入 git)边车**(`npm-map.json` / `readmes.json` / `tarballs.json` / `updates.json` 含内部 `$releaseHistoryV1` 键 / `releases.json` / `screenshots-declared.json` / `screenshots-live.json`,其中后两张自 0009 起进独立 `screenshots-v1-` 缓存)· 站点自定义域 awesome-dsh-plugin.com(Pages + Cloudflare)。

**依赖(0004 动了两处,连带进来六个包;0005–0009 均未动)。** devDependencies 五条:`js-yaml`、`marked`、`semver@^7.8.5`、`@deepseek-ai/dsh-plugin-market-index@^0.2.1-alpha.4`、`dsh-trust-check@^0.2.1`(0003 时是 `^0.1.13`);锁文件的包条目 6→12。全部是构建期依赖,没有运行时依赖;`package.json` 没有 `scripts` 段,入口一律 `node scripts/*.mjs`,测试一律 `node --test`。唯一的**预发布**依赖是市场索引那个包(alpha.4),而它不在边缘:**它在站点构建的路径上**——`lib/market-index.mjs` 用它逐条校验(校验失败的条目只丢那一行并计数,`:158-165`,逐条 `parseMarketIndex` 在 `:159`)再整份校验(`:169`),整份不过就直接抛错。所以这颗 alpha 的 bug 同时能打掉"索引"和"站点构建"两件事,不是"装不上就跳过"。它自己又要求 `@deepseek-ai/dsh-package-manifest` **精确 0.2.1-alpha.4**(无 caret)与 peer `@deepseek-ai/cordis@~4.0.5-alpha.2`,这条 alpha 链被锁文件钉死,不会自己漂,但也意味着**升级要人工看一眼**。

**CI 可复现性(0004 引入,0005–0009 无变化)。** 锁文件 12 个包条目里,带 `resolved` 的 11 个有 **7 个钉在 `registry.npmmirror.com`、4 个在 `registry.npmjs.org`**;而六个跑 `npm ci` 的 workflow(`adopt-discussions` / `build-site` / `decay-scan` / `pr-check` / `pr-gate` / `sync-readme`)统一强制 `npm_config_registry=https://registry.npmjs.org/` + `npm_config_replace_registry_host=always`。也就是说 **lockfile 记的源 ≠ CI 实际取的源**,两者靠这条环境变量对齐,内容正确性只剩 `integrity` 哈希一道校验。本地安装没有这层覆盖,仍按 lockfile 走镜像——"本地能装"与"CI 能装"依赖两个不同的源,这是 0004 引入的新耦合,也是下一次装包挂住时第一个该看的地方。

## 各专题导航

| 想搞懂 | 去 |
|--------|-----|
| 6 条门禁工作流逐行机制 | [submission-gates](../submission-gates/00-map.md) |
| YAML↔README 双向管线 | [readme-pipeline](../readme-pipeline/00-map.md) |
| 数据 schema 与边车拓扑 | [registry-data](../registry-data/00-map.md) |
| 站点构建、模板契约、部署链、线上体检 | [site-surface](../site-surface/00-map.md) |
| 探针家族、能力披露、腐坏检测、评论线程 | [probes-and-decay](../probes-and-decay/00-map.md) |
