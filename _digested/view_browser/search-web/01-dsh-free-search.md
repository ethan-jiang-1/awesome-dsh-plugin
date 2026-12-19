---
kind: card
domain: browser
subcategory: search-web
repo: DDDMUC/dsh-free-search
commit: 592c1819cefb2b484540459b0b4c3e82f98a107c
evidence: 3
status: active
asof: 2026-12-19
npm: dsh-free-search
---

# dsh-free-search — 全栈免 Key 联网检索与质量抓取链:36+11 引擎、按 Key 冷却与 IPv6 防 SSRF

> 证据等级:★★★(源码级;`DDDMUC/dsh-free-search@592c1819cefb2b484540459b0b4c3e82f98a107c`,2026-12-19)。
> 数据截止 `edb224dca`(2026-12-19)。实时星标 **2,258★** / **95 forks**(`stars-2026-12-19.json`,建仓于 `2026-08-14`,**`dsh-native` 原生仓**,官方 `browser` 类原生第一、全库原生仓第 20 位);⚠ 历史边车(`2026-08-19`)为 `21★` / npm 月下载 `2,141`;实时 npm 月下载待首轮 `live_probe.py` 补探(当前记 `—`)。

![dsh-free-search 架构总览](01-dsh-free-search.svg)

## 它替谁解决什么问题

日常用 DSH 查中文/英文资料、翻 GitHub/V2EX/知乎/学术论文,但不想给官方搜索充值按次付费,也不想手工给每个商业搜索 API 写轮换脚本的个人开发者与研究人员。传统笨办法是:① 裸用单个免费搜索(如 DuckDuckGo),一遇到反爬、地区限制或大陆直连不通就整轮报错;② 在 `cordis.patch.yml` 里把 `web.searchProvider` 静态改写成某个插件 ID,一旦停用插件,宿主还留着悬空配置导致所有联网搜索直接报错 `configured web provider is not registered`;③ 碰到微信公众号(`#js_content` 初始隐藏)或重度 JS 渲染页时,基础 HTTP `web_fetch` 抓回一堆 `<style>` 或空壳,只能手动复制网页再贴给模型。

这个插件一次性接管 DSH 的 `web_search` 与 `web_fetch` 双 Provider,内置 36 个引擎(含 18 个免 Key 通道)与 11 个可按需从设置页安装的扩展引擎,用失败分类冷却 + 多 Key 环轮换撑住稳定性,再配一套带 IPv6 防 SSRF、微信正文显形、本地无头渲染兜底的 T0–T4 抓取链,并在不需要 DSH 宿主时提供同内核的 14 工具独立 stdio MCP 服务器。

## 适用面:谁该用、谁别用

- **适合**:希望零 API 费用即可在 DSH `0.2.1-rc.2`~`0.3.0-rc.2` 上获得高可用中英文联网搜索、多源并发合并、学术论文全文/引文检索与网页抓取的个人与小团队(Node ≥ 22);对代理/Clash `fake-ip`(`198.18.0.0/15`)与微信公众号/长 CSS 新闻站正文清洗有刚需的中文环境用户;以及想在 Claude/其他 MCP 宿主中复用同一套引擎链的用户(`dsh-free-search-mcp`)。
- **不适合**:需要操作已登录个人网站后台(填表、点按钮、读写 Cookie/登录态)的场景(本插件只做公网检索与无状态抓取,连本地无头兜底也强制隔离临时目录);严禁在宿主机运行 `--no-sandbox` 无头 Chromium 渲染不受信任公网页面、或禁止插件通过 Web 设置页触发 `pnpm add` 安装扩展包的强合规终端。
- **前置条件**:Node ≥ 22、DSH `>=0.2.1-rc.2 <0.4.0-0`、`@deepseek-ai/schemastery >= 3.18.4`(需无旧版嵌套遮蔽,见 `lib/index.js:89-105`);执行 `dsh plugin add dsh-free-search` 即可开箱使用 11 个默认启用免费/免 Key 档引擎;如需付费引擎则在设置页填入对应 Key(或走宿主 `credentials` / 环境变量)。

## 业务价值

- **能算清的**:
  - 零付费 Key 即可启用 **11 个**默认回退链引擎(`DEFAULT_CHAIN_ENABLED`:Exa/Tavily/Keenable/Firecrawl/Parallel/You.com 免 Key 档 + Bing/AnySearch/DDG/DDG-Lite/SearXNG,`lib/engine_meta.js:219-232`),内置总计 **36 个**引擎 + **11 个**独立可选扩展引擎包(`packages/`),并支持多 Key 轮换与按单 Key 持久化冷却;
  - `toolbox: true` 模式把 10 个长尾工具(`weather`/`video`/`domain`/`multi`/`research`/`cache`/`platform`/`diagnose`/`paper`/`citations`)折叠为 **1 个** `extra_search` 工具声明(`lib/toolbox.js:11-24,85-136`),显著压低每轮对话的工具 Schema Token 税;
  - 运行时接管而非静态改写 `web.searchProvider`:停用插件时不会留下悬空配置把宿主搜索弄坏(`cordis.patch.yml:15-27`);
  - 同包双形态:既作 DSH 原生插件,又自带 `bin/mcp.js`(**14 个** MCP stdio 工具,`lib/mcp_server.js:26-245`),一次配置覆盖多个 MCP 客户端;
  - 社区原生声量与衍生实证:2026-12-19 实测 **2,258★ / 95 forks**(较 2026-08-19 边车 21★ 增长超百倍),注册表已出现明确自述脱胎于本项目的第三方衍生(`drscrewdriver/dsh-union-search`,34★)。
- **只是预期**(推断,无第三方基准测试):多引擎并发去重重排与 `meta.uncertainty` 置信度提示能减少模型基于单一聚合站或过期摘要产生幻觉;微信 `#js_content` 显形与 `<style>` 瘦身能提高长网页进入上下文的有效信息密度。

## 一屏事实

| 项 | 值 |
|---|---|
| 注册表条目 | `DDDMUC/dsh-free-search`([registry](../../../data/plugins/DDDMUC__dsh-free-search.yml)),`browser` 类(2026-08-16 PR `#771` 首录) |
| 注册表自述(⚠ 略滞后) | 「共 42 个引擎……12 个 MCP 工具」(实测 `v1.3.5` 为 **36 内置 + 11 可选扩展 = 47 引擎** + 1 深度研究包;DSH 侧 12 原生工具,独立 MCP 侧 **14 工具**) |
| 星标 / 分叉 | **2,258★** / **95 forks**(2026-12-19 全量实测快照;建仓 `2026-08-14`,**DSH 原生仓**,最近 push `2026-12-19`;⚠ 2026-08-19 边车 21★) |
| npm / 下载 | `dsh-free-search` v`1.3.5`,MIT,公开 npm;实时月下载 `—`(待 `live_probe` 首探;⚠ 2026-08-19 边车月下载 `2,141`) |
| 宿主兼容 | `engines.node: >=22`;`engines.dsh: >=0.2.1-rc.2 <0.4.0-0`;显式声明 8 个兼容版本(`0.2.1-rc.2` ~ `0.3.0-rc.2`) |
| 包形态 | `dsh.bundle.patch` + `dsh.client` Web 设置页/侧栏动态面板 + `bin`(`dsh-free-search-mcp`、`dsh-free-search`) + 12 个独立 `packages/*` 子包 |
| 代码规模 | `lib/` 共 **32,780 行** JS(`lib/client.js` 7,750 + `lib/index.js` 5,356 + 30+ 引擎与路由/冷却/研究/SSRF/MCP 模块)+ `bin/` 117 行 |
| 仓库 commit | `592c1819cefb2b484540459b0b4c3e82f98a107c`(2026-12-19,`release 1.3.5`) |
| 证据等级 | ★★★(源码级,2026-12-19) |

## 它到底是什么

**它是一个以「高可用公网检索 + 质量分级网页抓取 + 学术/垂直证据研究」为核心的完整 Web 数据层插件(32,780 行 JS),而非简单包一两个免费搜索 API 的薄封装。**

整套系统由四条主干构成:
1. **搜索引擎路由与按 Key 冷却调度层**:将 36 个内置引擎按 `keyless`、`optionalKey`、`setup`(`instance`/`cli`)、`explicitOnly`(按次计费模型搜索默认关闭)四维建表(`lib/engine_meta.js:29-106`),叠加上游多 Key 环、失败分类持久化冷却(`lib/cooldown.js`)、中英语言池、Multi 并发去重重排与 `meta.uncertainty` 启发式告警(`lib/index.js:124-160`);
2. **质量链 `web_fetch` 抓取器(`fs-quality-fetch`)**:按 T0 自定义端点 → T1 直连 HTTP(S)+HTML 瘦身/微信显形 → T1.5 本地无头浏览器 `--dump-dom` → T2/T3 Exa/Firecrawl → T4 Crawl4AI → 可选 Parallel MCP 逐级兜底(`lib/fetch_provider.js:1-6,578-710`),全程套在覆盖 IPv6 过渡前缀的 SSRF 防线内(`lib/ssrf.js`);
3. **12 原生工具 / `toolbox` 单工具折叠 + 独立 14 工具 MCP**:提供垂直领域、单站平台(GitHub/V2EX/Bilibili/Reddit 等)、视频、天气、研究证据包、已抓页面全文缓存检索、学术论文全文与引文工具;
4. **插件内微扩展机制与 Web 控制台**:通过 17 条经宿主鉴权的 POST 桥路由驱动 7,750 行 React 设置与右侧栏「搜索动态」面板,并可在设置页调用 `pnpm` 安装/卸载 11 个外部引擎包与 1 个 `deepresearch` 包,装完热重扫免重启 DSH。

## 怎么接进 DSH

- **防悬空 Bundle Patch**(`cordis.patch.yml:15-33`):只插入 `id: web-search-free` 行,刻意**不写** `- id: web` 覆盖,彻底消除插件禁用后残留 `searchProvider: ddg` 导致全站报错的历史坑(Issue `#51`)。
- **核心注入与防重入**(`lib/index.js:1857-1861,2277-2319`):`inject = ["web", "settings", "tools", "systemPrompt"]`。启动前先跑 `assertSchemasterySupportsVolatile(z)` 防旧版嵌套依赖遮蔽(`lib/index.js:89-105`);`apply()` 用 `WeakSet` 做重入保护并随 `ctx.effect` 清理(防止正常重载被锁死,Issue `#173`);若发现其他插件已占用同名 provider id,拒绝静默复用并直接抛错显露冲突(`lib/index.js:2305-2319`)。
- **双 Provider 运行时原子接管**(`lib/index.js:3606-3765`):
  - 调用 `ctx.web.registerSearchProvider(provider)` 与 `ctx.web.registerFetchProvider(fetchProvider)`;
  - 等待 `settings` 服务就绪后,把 `searchProvider` 与 `fetchProvider` 变更合并进**单次** `sctx.settings.mutate("web", ops)`(避免同 tick 两次写入触发版本号冲突);
  - 仅在未配置或处于出厂默认(`deepseek-search-api`/`deepseek-official` + `http`/空)时接管;若用户开启了官方 DeepSeek 搜索开关(`fetchProvider === "deepseek-fetch-api"`)或手工指定了其他 provider,则自动让路并打日志提示。
- **Web 设置桥与前端 UI 槽**(`package.json:126-134`, `lib/index.js:1561-1756,3592-3603`):向 `webServer` 逐条 `sctx.effect` 注册 17 个 `/api/dsh-free-search-settings/*` POST 路由(单条失败自动回滚已注册路由,Issue `#194`);`lib/client.js` 注入插件管理器配置行、斜杠命令(`/free-search-engine`)、工具结果渲染器与右侧栏「搜索动态」面板。

## 关键实现

```text
DDDMUC/dsh-free-search/
├── cordis.patch.yml               # 只插 web-search-free,不动 web.searchProvider
├── bin/
│   ├── mcp.js               (35)  # 独立 stdio JSON-RPC MCP 入口(14 工具)
│   └── restore.js           (82)  # CLI 恢复官方搜索 provider 工具
├── lib/ (32,780 行 JS)
│   ├── index.js          (5,356)  # apply/接管/12 工具/17 桥路由/多 Key 环/提示词注入
│   ├── client.js         (7,750)  # React 设置页 + 右侧栏搜索动态面板
│   ├── engine_meta.js      (233)  # 36 内置引擎能力矩阵与默认 11 免费回退链
│   ├── cooldown.js         (205)  # 按 Key(FNV1a+尾4位)持久化冷却与 Reset 时间解析
│   ├── fetch_provider.js   (781)  # T0–T4 抓取链 + HTML 瘦身/微信显形/无头 --dump-dom
│   ├── ssrf.js             (212)  # IPv4/IPv6 + NAT64/6to4/Teredo 拦截 + fake-ip 白名单
│   ├── toolbox.js          (135)  # 10 长尾工具折叠为 1 个 extra_search(含 Schema 校验)
│   ├── external_install.js (465)  # 定位 DSH 内置 pnpm + 包名白名单安全安装/卸载
│   ├── mcp_server.js     (1,005)  # 14 工具无宿主 MCP 实现
│   └── engines/ + scholar_* + research.js + serp_engines.js (5 个 opt-in HTML 抓取器)
└── packages/                      # 11 个独立外部引擎包 + 1 个 deepresearch 扩展包
```

1. **按 API Key 粒度持久化冷却与双档回退**(`lib/cooldown.js:30-133`, `lib/index.js:2521-2575,2864-2901`):
   - `resolveApiKey` 按 `ctx.credentials.resolve(envName)` → 旧版配置字段 → `process.env` 顺序取多把 Key 组成环,并通过 `rememberSecret` 登记进脱敏表(`lib/redact.js`)避免日志泄密;
   - `cooldown.js` 用 FNV-1a 8 位哈希 + 尾 4 位(`key:<env>:<hash>-<tail>`)标记每把 Key,解析上游报错里的 `Retry-After`、`resets in N`、`resets at ISO` 或月度限额,原子落盘跨重启生效;单把 Key 额度耗尽只冻结该 Key 不连累同引擎其他 Key,`auth` 类错误仅内存会话级冻结;
   - 9 个双档引擎(`exa`/`tavily`/`keenable`/`firecrawl`/`parallel`/`you`/`searxng`/`degoog`/`anysearch`)支持 `keylessFirst`/`authFirst`/`authOnly`/`keylessOnly`/`keyedNoFallback` 五种策略自动切换。
2. **纵深 SSRF 防护与质量链 `web_fetch`**(`lib/ssrf.js:14-74,136-212`, `lib/fetch_provider.js:70-120,218-280,581-705`):
   - `ssrf.js` 不仅拒绝非 `http(s)`、嵌凭据 URL、IPv4 私有/回环/链路本地/CGNAT/多播与 IPv6 ULA/回环,还显式展开 IPv6 8 组字段拦截 **NAT64(`64:ff9b::/96`)、6to4(`2002::/16`)、Teredo(`2001::/32`)** 等过渡前缀(堵死 `http://[64:ff9b::a9fe:a9fe]/` 绕过访问 `169.254.169.254`),并通过 `makeSafeLookup` 重查每一跳重定向 DNS;同时开放 `allowFakeIpCidrs` 兼容 Clash/mihomo `198.18.0.0/15`,但 `isHardBlocked` 确保回环与 RFC1918 即使写入白名单也绝不放行;
   - T1 直连拿到 HTML 后,`slimHtml` 先剥离 `<script>/<style>/<noscript>/<template>` 和 ≥512B 的 `data:` URI(防止大内联 CSS 吃光宿主 200K 截断预算),`revealWeChatContent` 定向清除 `mp.weixin.qq.com` `#js_content` 的隐藏内联样式;
   - 直连失败或过短时,T1.5 自动查找系统 Chrome/Edge 跑 `--headless=new --no-sandbox --dump-dom --virtual-time-budget=10000`,挂载独立临时 `--user-data-dir` 避免污染或读取用户日常 Cookie,并提前跳过 `.pdf` 及检测内置 PDF 查看器外壳(防止空壳截胡 Firecrawl),结束时用 POSIX 进程组 `-pid` 或 Windows `taskkill /T /F` 杀整棵浏览器进程树。
3. **Fail-Closed 桥路由鉴权与受管 `pnpm` 扩展安装**(`lib/index.js:994-1019,1074-1099,1561-1579`, `lib/external_install.js:19,39-120`):
   - 因插件精确路由 `/api/dsh-free-search-settings/*` 比宿主 `/api` 前缀更长会绕过默认中间件,`bridgeAuthRejection` 主动调用宿主 `connection.admit(req)`(旧版退回 `requestRejection`),只要 `connection` 服务不可用即 **fail-closed 返回 `503`**;再叠加 `isBridgeRequestAllowed` 拦截 `sec-fetch-site: cross-site`、异源 `Origin` 与非法 `Host`,且全线限定 `POST`;
   - 扩展安装通过 `resolvePnpm` 优先查找 DSH Desktop 自带的 `<dshHome>/dsh-runtimes/*/dependencies/pnpm/bin/pnpm.cjs` 用当前 `process.execPath` 无 Shell 直接执行(解决无全局 `pnpm` 机器报错,Issue `#188`),包名经服务端白名单与 `ALLOWED_NAME` 正则双重校验。
4. **单工具 `toolbox` Schema 折叠**(`lib/toolbox.js:11-24,51-136`):开启 `toolbox` 后,10 个辅助工具转入内存 Map,只向模型暴露一个 `extra_search({ mode, args })`;执行时仍走原工具的 `validateJsonSchemaValue`、`execute`、`render`、`projectContent` 与 `finalizeContent`,不复制业务逻辑,参数错误时直接返回该子工具的完整 Schema 引导模型一次重试成功。

## 为什么它突出

- **全库 `browser` 类第一 DSH 原生仓**:2026-12-19 实测 **2,258★ / 95 forks**(全库原生仓 Top 20),建仓于 `2026-08-14` 后持续高频迭代至 `v1.3.5`(`2026-12-19` 当日发版),兼容覆盖 `0.2.1-rc.2` 到 `0.3.0-rc.2` 连续 8 个宿主 rc 版本。
- **把大量真实生产坑沉淀为可复用防线**:防悬空 `searchProvider` 运行时原子接管、防 `schemastery` 嵌套遮蔽、逐条 `effect` 原子路由注册、IPv6 过渡前缀 SSRF 拦截、微信 `#js_content` 显形、DSH 内置 `pnpm` 定位、以及 `toolbox` 单工具 Schema 折叠,每一条在源码里都有对应的 Issue 注释与独立 `tools/assert-*.mjs` 断言脚本。
- **已有真实生态外溢**:不仅自身衍生出 12 个模块化子包与独立 14 工具 MCP,在注册表中已孵化出明确标注「脱胎于 `dsh-free-search`」的第三方联合搜索插件(`drscrewdriver/dsh-union-search`)。

## 代价与边界

- **无头兜底使用 `--no-sandbox` 渲染公网任意 URL**(`lib/fetch_provider.js:225-241`):尽管使用了临时 `--user-data-dir` 隔离日常 Cookie 并先过 `assertPublicUrl` 校验初始 URL,但在宿主 OS 用户权限下以 `--no-sandbox` 启动 Chromium 访问不受信任公网页面仍有浏览器渲染器漏洞逃逸风险(可在设置中关掉 `browserFetch`),且 Chromium 内部发生的 JS 重定向/子资源请求不经过 Node 侧 `makeSafeLookup` DNS 重查。
- **单仓体量庞大与维护复杂度高**:`lib/` 达 32,780 行(`lib/index.js` 单文件 5,356 行、`lib/client.js` 7,750 行),涵盖 36 内置引擎、HTML 抓取解析器与大量宿主版本兼容分支;外部免 Key 端点与网页 DOM 结构易随上游变动失效(如 `firecrawl` 免 Key 拦截、HTML SERP 反爬墙)。
- **插件内运行 `pnpm` 修改 Profile 依赖**:设置页一键安装/卸载外部引擎和自动升级会直接向当前 DSH Profile 执行 `pnpm`,在只读容器、企业私有源或内网离线环境下会失败;若以 `link:` 开发模式安装也需额外处理。
- **凭据回退兼容遗留明文配置**:虽然优先读取宿主 `ctx.credentials`,但 `resolveApiKey` 仍保留从插件 `settings` 配置字段与 `process.env` 读取的兼容路径(`lib/index.js:2528-2539`),老配置若未迁移到 `credentials` 仍可能以设置文档形式落盘。
- **无状态抓取不触达登录态页面**:无法操作需要账号登录、表单交互或人机验证的网站(遇到 401/407 或 CAPTCHA 只能返回错误或降级到付费云抓取层)。

## 可信度与复现

**读了**:`package.json`、`cordis.patch.yml`、`LICENSE`、`bin/mcp.js`(35 行)、`lib/engine_meta.js`(233 行)、`lib/ssrf.js`(212 行)、`lib/cooldown.js`(205 行)、`lib/toolbox.js`(135 行)、`lib/external_install.js`(前 160 行)、`lib/fetch_provider.js`(前 120 行 + 200–280 行 + 530–710 行)、`lib/mcp_server.js`(前 120 行)、`lib/serp_engines.js`(前 35 行 + 366–376 行)、`lib/client.js`(前 50 行)以及 `lib/index.js` 关键段(1–160、994–1115、1530–1770、1857–1899、2255–2320、2520–2575、2860–2960、3565–3765、5225–5356 行)。**没读**:30+ 个单引擎解析实现细枝、`lib/research.js`(1,419 行)、`lib/scholar_*.js` 全部学术接口、`lib/client.js` 完整 7,750 行 React UI 与 `packages/*` 12 个外部子包源码。

```bash
git clone --depth 1 https://github.com/DDDMUC/dsh-free-search.git && cd dsh-free-search
git rev-parse HEAD                                              # 592c1819cefb2b484540459b0b4c3e82f98a107c
find lib -type f -name '*.js' | xargs wc -l | tail -n 1         # 32,780 行
node -e 'import("./lib/engine_meta.js").then(m=>console.log(m.ALL_ENGINES.length,m.KEYLESS_ENGINES.length,m.DEFAULT_CHAIN_ENABLED.length))'  # 36 18 11
grep -n "no-sandbox" lib/fetch_provider.js                      # L229
```

## 待验证

- `dsh-free-search` 在 npm registry 的当前 30 天实时下载量(待 `live_probe.py` 首探补充,目前仅有 2026-08-19 边车 2,141/月)。
- `browserDumpDom` 开启 `--no-sandbox` 时是否能通过自定义配置切回带沙箱模式,以及无头浏览器拉起时对页内 `fetch`/重定向访问内网 IP(如 `127.0.0.1` 或 `169.254.169.254`)是否有额外 Chromium 参数约束。
- 11 个默认免 Key 档引擎(特别是 Exa/Tavily/Keenable/Firecrawl/Parallel 匿名端点)在大陆网络与海外网络的当前实际可用率与限流阈值。
- `lib/index.js` `/api/dsh-free-search-settings/update` 一键自升级路由的具体执行机制与完整性校验策略。
- `lib/research.js` 与 `packages/deepresearch` 在长任务中的 Token 预算控制与多源冲突裁定逻辑。
