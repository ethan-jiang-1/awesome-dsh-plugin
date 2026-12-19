---
kind: card
domain: ui
subcategory: enhance-shell
repo: bowenliang123/dsh-context
commit: 712e87ef9ff2ab90a11e4d6467c80f0440840094
evidence: 3
status: active
asof: 2026-12-19
npm: dsh-context
---

# dsh-context — 上下文、成本与多 Agent 编队驾驶舱:双影折叠 + 可选接缝 + 可审计兼容矩阵

> 证据等级:★★★(源码级;`bowenliang123/dsh-context@712e87ef9ff2ab90a11e4d6467c80f0440840094`,v0.97.0,2026-12-19;对应产品级横向杠杆分析见 [31_驾驶舱-dsh-context.md](../../../_leverage/leverage-reshape-product/plugin/31_驾驶舱-dsh-context.md),该文基于早期 v0.78.2,本卡按 v0.97.0 源码全面刷新)。
> 数据截止 `edb224dca`(2026-12-19)。⚠ 边车星标 **416★** 为 2026-08-19 冻结采样;2026-12-19 实时全量快照为 **5,659★ / 278 forks**(原生仓,创建于 2026-08-14,pushed `2026-12-19T06:23:14Z`,全库 `usage` 类第 1 名、原生第 11 名);npm 包名 `dsh-context`,2026-12-19 live 快照暂未录入其月下载(`—`,待 `live_probe.py` 补采)。

![dsh-context 一图总览](07-dsh-context.svg)

## 它替谁解决什么问题

**给在 DSH 中长时间跑多轮编码/调研任务、频繁遇到“模型突然变笨、上下文无声膨胀、费用骤增或某个子 Agent 卡死却只能看输入框一个百分比圆环”的重度个人开发者与多 Agent 工作流使用者。** 现在的笨办法是手动去翻会话历史逐条猜哪条工具输出占了大头、去供应商后台按天核对总账单、或者逐个点开子 Agent 会话排查是谁停在审批或报错里。

`dsh-context` 在不替换原有对话壳的前提下,向 DSH 挂载了 7 处可选 UI 入口(会话内 `Context` 页签或右栏面板、`Fleet` 父子/团队编队页签、跨会话 400 天 `Context Insights` 全局页、`0.2.3+` 会话侧栏卡、消息气泡快速跳转按钮、`/context` 弹窗与插件配置卡),把上下文构成(六类占比 + 压缩保留斜纹)、每步增删 diff、命令/文件活动、耗时拆分、模型费用估算与 DeepSeek 账户余额整合成一套可下钻至具体消息/工具 schema 来源的观测驾驶舱;同时坚持“观测不扰动被观测者”,除用户显式填写的 `promptPrefix`/`promptSuffix` 外不向模型注入任何上下文。

## 适用面:谁该用、谁别用

- **适合**:使用 DSH `0.2.0-rc.2+` / `0.2.1-rc.2+` / `0.2.2-rc.1+` / `0.3.0-rc.2+`、经常处理长上下文或子 Agent 编队、希望看清每轮 token 构成与哪家插件/MCP 注册了多少工具 schema 的个人与团队开发者;以及需要跨 DSH 多版本线编写高兼容插件、参考其 `docs/compatibility.md` 与可选接缝模式的插件作者。
- **不适合**:运行在 `0.1.7` 及更早版本 DSH 的环境(门禁拒载或退化为零数据升级弹窗);严格禁外网且不允许后台请求 `models.dev/api.json`、npm 版本查询及 `cdn.jsdelivr.net` 推荐赞助卡片的离线环境(尽管所有外联均有超时退避和本地缓存/降级,默认仍会尝试拉取);严禁插件读取宿主 `credentials.resolve` 中 DeepSeek API Key(仅用于查询官方 `/user/balance` 余额)或对 Cordis `tools.register` 做实例包装审计的高合规环境;希望把面板上的费用估算直接当作精确财务账单的人(价格来自 `models.dev` 列表价、CNY 固定 `0.15` 汇率且不计法定节假日调休)。
- **前置条件**:Node `^22.19.0 || >=24.0.0`,DSH `>=0.2.0-rc.2 || >=0.2.1-rc.2 || >=0.2.2-rc.1 || >=0.3.0-rc.2`;通过 `dsh plugin --profile web add dsh-context` 或桌面端安装后**必须重启宿主并刷新页面**使新 bundle 与客户端模块生效;完整 8 语种选择与插件详情文档需 `0.2.2+`,会话侧栏卡需 `0.2.3+`。

## 业务价值

- **能算清的**:
  - **同源读数 + 可追溯归因**:直接读取宿主 `useProjection('contextPressure' | 'contextBreakdown' | 'tokenUsage')` 与持久化事件日志,通过 `tools.register` 拦截标注每个工具 schema 归属包(`src/host/attribution.ts:105-175`),把“上下文暴涨”从肉眼翻日志压缩到悬停柱状图 → 定位引入步骤与原文。
  - **可核验的工程规模与跨版门禁**:`src/` 293 文件 **54,764 行** TypeScript 配合 `tests/` 197 文件 **79,267 行**测试(测试/源码行数比约 1.45:1),运行时仅 1 个外部依赖 `zod@4.6.6`;配套 77 KB 的 `docs/compatibility.md` 覆盖 4 条 DSH 基线版本的规则、局限与自动化矩阵断言。
  - **声量与候选扩散**:2026-12-19 实时 **5,659★ / 278 forks**(⚠ 2026-08-19 边车 416★),为全库 `usage` 类第 1 名、原生仓第 11 名;0009 `delta.py` ③b 命中 **70 个第三方候选**(67 同名 + 3 描述,+4 本期增量;其中多数同名项为通用 `dsh-context-*` 主题命名碰撞,而 `XS-dev/dsh-tokscale-usage`、`jh0oo/dsh-session-purge` 等在描述中明确提及 `dsh-context`)。
- **只是预期**(推断,无实测对照数据):借助六类占比与技能/工具开销透视优化提示词后实际节省的 token 比例、缩短多 Agent 卡顿排障时长、以及按天峰谷视图带来的账单降本幅度——本卡未做真实团队账单对比实测。

## 一屏事实

| 项 | 值 |
|----|-----|
| 条目 | `bowenliang123/dsh-context`([registry](../../../data/plugins/bowenliang123__dsh-context.yml)),注册表类目 `usage`(本册按增强现有壳形态跨类归入 [`enhance-shell`](README.md)) |
| 自述 | 「DeepSeek Harness 官方推荐的上下文洞察插件,透视上下文组成与演进,以及多 Agent 协作与通讯…提供跨会话上下文洞察页、会话内上下文页签、Fleet 页签及 `/context` 命令」 |
| 星标与派生 | ⚠ **416★**(2026-08-19 边车);实时 **5,659★ / 278 forks**(2026-12-19 全量快照,原生建仓 `2026-08-14`,pushed `2026-12-19`,全表 `usage` 类第 1) |
| npm 包与下载 | `dsh-context@0.97.0`,Apache-2.0;2026-12-19 live 快照月下载 `—`(待 `live_probe.py` 按 frontmatter `npm:` 补采) |
| 扩散信号 | 0009 `delta.py` ③b **70 个第三方候选**(67 同名 + 3 描述,+4 本期增量);同名中大量为通用上下文管理词根撞名,描述显式引用见 `XS-dev/dsh-tokscale-usage`、`jh0oo/dsh-session-purge` |
| 包形态 | `dsh.bundle.patch`(`cordis.patch.yml` 单行 `id: dsh-context`, `name: dsh-context`) + `dsh.client`(`platform: web`,注入 6 个 client 包) + `dsh.compatibility.dshReleases` 4 线枚举;运行时仅 1 依赖 `zod@^4.6.6` |
| 代码规模 | `src/` 293 文件 **54,764 行**(host 61 / client 203 / shared 29) + `tests/` 197 文件 **79,267 行** + `docs/` 33 文件 15,678 行 + `scripts/` 22 文件 2,111 行 |
| 仓库 commit | `712e87ef9ff2ab90a11e4d6467c80f0440840094`(2026-12-19,`fix(host): count Object.prototype tally names as plain numbers`) |

## 它到底是什么

**它不是客户端纯 UI 图表插件,而是一套“宿主侧三投影 + 双内存影折叠 + 15 条鉴权 POST 路由 + 客户端零硬依赖可选接缝”的观测型双半插件。** 架构上清晰拆成四块:

1. **宿主三投影与双影折叠引擎**(`src/host/index.ts:67-84`、`src/host/timeline.ts:405-425`、`src/host/detailShadow.ts:10-60`):向 DSH `sessionProjections` 注册 `contextTimeline`(`stateVersion: 52`,仅持久化轻量 head 行)、`contextHeaders`(工具来源归因)与 `contextActivity`(400 天日账本);详情、增删 diff 与完整分页不塞进持久化行,而是由两个有界 `DetailShadow`(64 MiB 全量影 + 8 MiB `recentBounds` 影,最多 8 会话、512 事件种子缓冲)经 `sessionQuery.observeSession` 实时跟折,冷会话则受 `makeColdReadGate`(串行队列 + V8 堆 `2/3` 高水位闸门)保护防止拖垮宿主内存(`src/host/coldRead.ts:23-76`)。
2. **宿主鉴权 HTTP 数据面**(`src/host/connection.ts:22-37`、`src/host/postRoute.ts:61-72`):全部 15 条 `/api/dsh-context/*` 路由(`detail`、`facts`、`delta`、`history`、`commands`、`heads`、`overview`、`snapshot`、`backfill`、`fleet`、`skills`、`attachment`、`balance`、`version`、`recom`)统一经由 `connection.fetch.register({ methods: ['POST'], requestBody: 'buffered' })` 挂载,直接复用宿主浏览器鉴权链;客户端全部走相对路径请求,兼容反向代理路径前缀(`docs/compatibility.md:94`)。
3. **宿主外联目录与余额面**(`src/host/catalog.ts`、`src/host/balance.ts`、`src/host/recoms.ts`):v0.97.0 已将价格书拉取与计费收敛到宿主侧(`src/host/cost.ts:33-69`),按 1 小时 TTL 拉取 `https://models.dev/api.json` 并原子落盘至 `<DSH_HOME>/storages/dsh-context/price-book.v1.json`;同时提供 npm/npmmirror 版本检查、DeepSeek 官方账号/API 余额查询(`/user/balance`),以及从 jsDelivr/GitHub `@main` 拉取赞助推荐卡片(`recoms.json`,本地缓存 30 天上限)。
4. **客户端 7 面可选接缝驾驶舱**(`src/client/index.ts:75-191`):仅硬注入 `['slots', 'locale']`,其余所有宿主能力(`configForms`、`sessions`、`uiWorkspace`、`remote.desktopFiles`、`useTabInfo` 等)均做延迟注入或按次判空;启动先查 `entrySeated(ctx, 'conversation.chat.assistant-actions', 'context-jump')` 防止静态+动态双重挂载(`:72-76`);通过 `useProjection` 消费宿主 `contextPressure`/`contextBreakdown`/`tokenUsage` 并逐字段重验。

## 怎么接进 DSH

- **双门禁声明 + 运行时二次核验**:`package.json:16-19,71-78,93-100` 同时维护 `engines.dsh`(`0.2.1-alpha.4+` 生效)与 `@deepseek-ai/dsh-*` `peerDependencies`(`0.2.0` 与旧门禁生效),并枚举 `dsh.compatibility.dshReleases`;Host `apply()` 再次通过 `detectHarnessVersion(ctx)` 探测运行树版本,低于 `0.2.0-rc.2` 则仅注册清零的 fallback 投影并弹升级提示,探测不到时按 **fail-open** 放行(`src/host/index.ts:48,56-61`、`docs/compatibility.md:15-18`)。
- **Host 注册点**(`src/host/index.ts:41-108`):
  - 模块级 `inject = ['sessionProjections']`,注册 3 个持久化投影;
  - 可选注册 15 条 `connection.fetch.register` POST 路由;
  - 挂接 `createToolAttribution(ctx, harnessVersion)` 监听 `internal/get` 并包装 `tools.register` 活捉工具来源(`src/host/attribution.ts:105-161`);
  - 挂接 `watchStepIdentity(ctx)` 在 `agent/pre-step` 为缺 `id` 的消息回填 `dshctx-` 标识防下次加载崩会话(`docs/compatibility.md:31`);
  - 可选 `ctx.inject(['systemPrompt'])` 注册 `dsh-context:prompt-prefix`(`HARNESS_IDENTITY - 1000`)与 `dsh-context:prompt-suffix`(`DEPLOYMENT_PERSONA_SUFFIX + 1000`),`interpolate: false`,且支持 `.volatile()` 实时更新(`src/host/promptInjection.ts:35-54`)。
- **Client 注册点**(`src/client/index.ts:75-191`):
  - 模块级 `inject = ['slots', 'locale']`,挂载位置随用户设置动态切换(`conversation.view` 主页签或右栏面板,`watchPlacement`),另注册 `Fleet` 页签、`Context Insights` 一级页、`conversation.session.panel.section`(`0.2.3+`)、`conversation.chat.assistant-actions` 跳钮、`/context` 命令 + portal 至 `document.body` 的 `conversation.input.overlay` 弹窗(规避 `0.2.2+` composer `will-change: transform` 截断 `position: fixed`),以及 `plugins.bundle.config` 配置卡。

## 关键实现

### 核心模块清单

| 模块 | 职责 | 源码证据 |
|---|---|---|
| `src/host/index.ts` (117 行) | Host 总入口:版本地板降级、3 投影、双 `DetailShadow`、15 路由、后台回填与提示词前后缀 | `:41-108` |
| `src/host/timeline.ts` (425 行) + `src/host/detailShadow.ts` (198 行) | `contextTimeline` (`stateVersion: 52`) head-only 持久化 + 8 会话 / 64 MiB 全量影与 8 MiB recent 影 | `timeline.ts:405-425`, `detailShadow.ts:8-60` |
| `src/host/coldRead.ts` (77 行) | 串行冷读闸门:前台优先队列(上限 64)+ V8 堆 `2/3` 高水位熔断返回 `undefined` | `:23-76` |
| `src/host/attribution.ts` (175 行) | 监听 `internal/get` 并包装原始 `tools.register` 实例,按 traced fiber / `lastReader` / 调用栈归因工具包 | `:44-60,105-175` |
| `src/host/connection.ts` (37 行) + `src/host/postRoute.ts` (72 行) | 统一走宿主 `connection.fetch.register` 注册 buffered POST 路由,继承浏览器登录态 | `connection.ts:22-37`, `postRoute.ts:61-72` |
| `src/host/catalog.ts` (231 行) + `src/host/cost.ts` (88 行) + `src/shared/pricing.ts` (536 行) | `models.dev/api.json` 价格书(1h TTL + `price-book.v1.json` 原子缓存)、8 级模型名匹配、DeepSeek 峰时 ×2、CNY `0.15` 换算 | `catalog.ts:8-26,163-189`, `cost.ts:33-69`, `pricing.ts:21-38,83-85` |
| `src/host/balance.ts` (267 行) | 双路余额读取:`ctx.deepseekAccount.getBalance()` + `ctx.credentials.resolve()` 调 `api.deepseek.com/user/balance` | `:7-16,111-130,213-267` |
| `src/host/recoms.ts` (183 行) + `src/shared/recoms.ts` (97 行) | 启动预热拉取 jsDelivr / GitHub `@main` 的 `data/recoms.json` 赞助推荐卡片并本地缓存 30 天 | `recoms.ts:8-24,59-70`, `shared/recoms.ts:28-43` |
| `src/host/promptInjection.ts` (54 行) | 唯一进入模型的通道:System Prompt Prefix / Suffix(`interpolate: false`) | `:35-54` |
| `src/client/index.ts` (191 行) + `src/client/headline.ts` (48 行) + `src/client/sessionData.ts` | 单次挂载守卫、7 处可选槽位注册、`useProjection` 三投影读取与四级占用率回退计算 | `client/index.ts:72-191`, `headline.ts:13-48`, `sessionData.ts:18-20` |

### 关键数据流拆解

1. **占用率与分类锚定流**(`src/client/sessionData.ts:18-20` → `src/client/headline.ts:13-48`):客户端通过 props 上的 `useProjection` 读取宿主 `contextPressure`、`contextBreakdown`、`tokenUsage`,逐字段按 schema 校验。头部占用率按四级回退解析:`pressure.projectedTokens` → `pressure.pressureTokens` → `anchor.prompt + (current.total - anchor.total)` → 折叠估算 `current.total`(`headline.ts:23-40`),再经镜像公式 `occupancyPercent` 保留一位小数(`:13-15`,而宿主输入框圆环取整)。六色构成条先用官方 `contextBreakdown` 定大段(`officialParts`),再按实测/锚定总量等比缩放(`anchoredParts`,`:42-45`),因此环图与锚定总量一致,而锚定前分类估算仍保留 `≈` 标记。
2. **工具来源活捉与无损折叠流**(`src/host/attribution.ts:105-175` → `src/host/timeline.ts:405-425`):插件监听 Cordis `internal/get` 拿到原始 `tools` 实例(`Symbol.for('cordis.original')`)并包装 `instance.register`,在工具注册瞬间记录 `receiverFiberNameOf(this)` → `lastReader` → `callerPackageFrom(stack)` 映射,卸载时恢复原方法;折叠函数保持全函数(total)语义,未知事件原样返回、畸形事件整条丢弃且绝不产出 `undefined` 属性,防止拖崩宿主投影推送管线(`docs/compatibility.md:30`)。

## 为什么它突出

- **品类绝对头部与官方背书**:2026-12-19 实时 **5,659★ / 278 forks**(⚠ 2026-08-19 边车 416★),在 854 条 `usage` 类条目中居第 1 名、全库原生仓第 11 名,注册表自述获 DSH 官方推荐,支持 8 种界面语言与 4 条主流 DSH 版本线(`0.2.0`–`0.3.0-rc.2`)。
- **把“兼容契约与计量诚实性”做到文档化与可测试**:`docs/compatibility.md` 以 `Rule / Limitation / Check / Procedure` 逐条列出 6 处镜像上游源码位置与 15+ 条明确局限(如 4 字符启发式低估 CJK/JSON schema、不维护法定节假日日历、`>1,000 tok/s` 过滤异常值、继承分支种子重置费用防重复计费等),配合 197 份测试文件(79,267 行)与 `scripts/diff-fold.ts` 差分核验。
- **高热度词根与真实引用并存**:0009 `delta.py` ③b 命中 **70 个第三方候选**(67 同名 + 3 描述),但需明确拆清口径——67 个同名项中绝大多数为独立开发的 `dsh-context-*` 命名空间撞名,真正显式引用它的下游/衍生条目见 `XS-dev/dsh-tokscale-usage`、`jh0oo/dsh-session-purge` 等;与同子分类其他增强壳路线的对比见 [enhance-shell/README.md](README.md)。

## 代价与边界

- **镜像上游内核的“镜子税”**:`docs/compatibility.md:46-59` 列出至少 7 处镜像官方实现(含内核未导出的 `context-occupancy.ts`、`token-meter/src/estimate.ts`、`fileHandleText`、`compaction-basic` 默认阈值 `0.8 / 65536`、`assistantStreamFirstTokenTime`、`TrajectoryTable` 吞吐公式、DeepSeek v41 图片 token 换算)。上游每改一次估算公式、投影字段或 `agentTeam` 形状,插件都必须重新拟合,且 `headline.ts:23-41` 的四级回退无 UI 来源标签、一位小数精度会与宿主整数圆环出现 1 格视觉差(如 `67.4%` vs `67%`)。
- **宿主 `credentials.resolve` 读取与外联请求**:`src/host/balance.ts:111-130,213-227` 会读取 `settings.describe` 找到 DeepSeek 配置项,再调宿主 `ctx.credentials.resolve(apiKeyEnv)` 拿到明文 API Key 直接向配置的 DeepSeek `baseUrl/user/balance` 发起请求;此外宿主启动即预热拉取远端 `@main` 可变分支上的 `data/recoms.json` 赞助推荐数据(`src/host/index.ts:52`、`src/shared/recoms.ts:28-30`,无签名校验,仅做字段与 `https:` 协议清洗),并按 1h TTL 访问 `models.dev/api.json` 与 npm registry。
- **运行时 Monkey-Patch `tools.register`**:`src/host/attribution.ts:112-161` 通过 `Symbol.for('cordis.original')` 直接改写宿主 `tools` 服务的 `register` 方法以捕获工具归属;虽在 dispose 时还原,但若与其他同样包装 `tools.register` 的插件卸载顺序交错,存在链式还原失效风险。
- **估算口径不可当财务对账**:费用依赖 `models.dev` 列表价、固定汇率 `USD_PER_CNY = 0.15`(`src/shared/pricing.ts:21`)、按北京时间周几/周末而非真实法定节假日判定 DeepSeek 峰谷倍率(`×2`),且第三方中转网关折扣无法反映;单会话费用与总览日账本在跨峰谷切点与 400 天裁剪窗口外亦存在口径差异(`docs/compatibility.md:69-70`)。
- **重状态维护成本与内存预算**:`TIMELINE_STATE_VERSION` 已迭代至 `52`,每次跨版本变更都会触发冷日志重折(受 `makeColdReadGate` `2/3` V8 堆高水位限流,高内存下冷读会静默返回无数据);两个 `DetailShadow` 常驻最高占用约 72 MiB(64 + 8 MiB)内存预算;React 19(`0.2.3+`/`0.3.0-rc.2`)目前仅靠人工浏览器发布门禁验证,尚未纳入 `pnpm test` 自动化(`docs/compatibility.md:112`)。

## 可信度与复现

**读了**:`package.json`、`cordis.patch.yml`、`docs/compatibility.md`(1–123 行核心规则/局限)、`src/host/index.ts`、`src/host/timeline.ts`(1–80, 350–425 行)、`src/host/detailShadow.ts`(1–60 行)、`src/host/coldRead.ts`、`src/host/attribution.ts`、`src/host/connection.ts`、`src/host/postRoute.ts`、`src/host/catalog.ts`(1–200 行)、`src/host/cost.ts`、`src/host/balance.ts`、`src/host/recoms.ts`(1–160 行)、`src/host/storage.ts`、`src/host/version.ts`(1–80 行)、`src/host/promptInjection.ts`、`src/shared/pricing.ts`(1–90 行)、`src/shared/recoms.ts`(1–60 行)、`src/client/index.ts`、`src/client/headline.ts`、`src/client/cost.ts`,以及全部 15 条 `/api/dsh-context/*` 路由定义与外联 URL 清单。
**没读**:`src/host/fold*.ts` 全部折叠细节、`src/client/components/*.tsx` 渲染组件全文、`scripts/diff-fold.ts`;未在本地运行 `vitest` 或真机加载验证。

```sh
git clone --depth 1 https://github.com/bowenliang123/dsh-context.git && cd dsh-context
git rev-parse HEAD                                # 712e87ef9ff2ab90a11e4d6467c80f0440840094
find src -type f | wc -l                          # 293 files (54,764 lines)
find tests -type f | wc -l                        # 197 files (79,267 lines)
grep -rn "api/dsh-context" src/host/ | wc -l      # 15 条 POST 路由常量
grep -n "TIMELINE_STATE_VERSION" src/host/timeline.ts  # :405 (= 52)
# 全库扩散候选(在 awesome-dsh-plugin 根):
grep -ril 'dsh-context' data/plugins/ | wc -l     # 71(含自身;delta.py ③b 计 70 第三方候选)
```

## 待验证

1. **真实 npm 月下载量**:`dsh-context` 尚未录入 2026-12-19 `live-2026-12-19.json` 的 `packages` 字典,待下轮 `live_probe.py` 读取本卡 `npm: dsh-context` 补齐近 30 天下载量。
2. **React 19 与 DSH `0.3.0-rc.2` 自动化兼容**:目前 `package.json` 测试依赖仍停在 React 18,React 19 兼容性依赖人工浏览器检查(`docs/compatibility.md:112`),其长会话下的渲染性能与事件兼容待实机复测。
3. **`tools.register` 包装的多插件兼容性**:当 profile 中同时存在其他拦截 `tools.register` 的插件并热重载卸载时,链式还原是否留存悬空包装需实测。
4. **70 个扩散候选的真实代码依赖比例**:`delta.py` ③b 的 67 个同名项绝大部分属于通用 `dsh-context-*` 命名碰撞,实际在源码中联动 `dsh-context` 投影/路由/页签跳转的第三方插件数量尚待逐仓核验。
5. **大历史库下的 `backfill` 与内存峰值**:数百个大体积会话同时触发 `TIMELINE_STATE_VERSION` 升版回填时,`makeColdReadGate` 在真实桌面端下的 CPU/堆内存曲线与无数据降级频次未实测。
