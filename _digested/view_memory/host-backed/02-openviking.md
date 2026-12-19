---
kind: card
domain: memory
subcategory: host-backed
repo: volcengine/OpenViking
commit: 4a94e6f37ec219e4128255c1f3304c2474f19047
evidence: 3
status: active
asof: 2026-12-19
---

# OpenViking — 宿主背书的跨 Harness 记忆插件:官方接线基线,正在长出伴生扩展环

> 证据等级:★★★(源码级;`volcengine/OpenViking@4a94e6f37ec219e4128255c1f3304c2474f19047`,2026-12-19,精读 `examples/dsh-memory-plugin/` 全部源码与 `examples/agent-hook-plugin/lib/` 共享内核)。
> 数据截止 `edb224dca`(2026-12-19,16,390 条)。实时声量:`43,854★`(**宿主主仓背书**,pushed `2026-12-19`)/ npm `@openviking/dsh-memory-plugin` `43,981/月`(2026-11-19 ~ 2026-12-18);⚠ 历史边车 `29,567★`(2026-08-19),见 [`_data/health.md`](../../_data/health.md)。

![一图总览](02-openviking.svg)

## 它替谁解决什么问题

**已经在生产或测试环境里运行火山引擎 OpenViking 服务端(或想在 DSH Desktop / `dsh web` / Claude Code / Codex 等多工具间共用同一套 `viking://` 记忆与技能库)的开发者与工程团队。** 没有官方适配器时,团队的笨办法是要么每换一个会话手动查 `ov` CLI 再把旧结论贴进对话框,要么自己从零写 DSH pre-step 召回、会话事件捕获、MCP 代理桥接和 `viking://` 路径误读拦截——既要处理 DSH 的环境变量擦除、Electron Desktop 进程复用、子会话与 fork 会话去重,还要跟进 DSH 0.1.7~0.2.x 的生命周期演进。

对围绕 OpenViking 做增强面板、隐私开关或多账户管理的插件作者来说,此前只能直接打补丁或重写整套客户端;当前版本通过 `ctx.provide("openvikingMemory", ...)` 暴露了会话级隐私策略服务与共享 `~/.openviking/pending/` 离线写入队列,让伴生插件可以在不改官方包的前提下做控制面扩展。

## 适用面:谁该用、谁别用

- **适合**:已部署或愿意维护 OpenViking 服务端(要求支持 `viking://~` home alias,自动提交策略需服务端 `>=0.4.14`),需要跨会话/跨工具共享记忆、知识资源与技能包,且使用 DSH `>=0.1.7-rc.2 <1.0.0-0`(含 `dsh web` 与 Desktop)的个人开发者与小团队;以及要基于 `openvikingMemory` 服务或 `~/.openviking/` 队列开发伴生 UI/管理工具的插件作者。
- **不适合**:
  - 只需要轻量单机 SQLite/Markdown 记忆、不愿额外部署和维护 OpenViking 服务端与配置 `~/.openviking/ovcli.conf` 的个人用户;
  - 严禁对话正文离开本机且连的是远端托管 OpenViking 实例、或要求「中途切隐私模式能回溯抹掉已上传/已排队消息」的强合规场景(策略切换只拦后续轮次,不删历史记录);
  - 停留在 DSH `<=0.1.5` 或打算在 `minimal` / `sdk-minimal` 预设下依赖内置技能的用户(`<=0.1.5` 启动即自停,`minimal` 无 `tool-skill` 挂载)。
- **前置条件**:一台可达的 OpenViking 服务端(默认回退 `http://127.0.0.1:1933` 无鉴权,远端或 trusted 模式需写 `~/.openviking/ovcli.conf` 权限 `0600`);`@deepseek-ai/dsh` `>=0.1.7-rc.2 <1.0.0-0` 与 Node `^22.19.0 || >=24`(DSH `>=0.2.1-rc.2` 需 Node `>=24.9`,Desktop 自带运行时);源码直装需先跑 `node ../memory-plugin-shared/sync.mjs` 生成未入库的 `shared/` 与 `skills/`。

## 业务价值

- **能算清的**:
  - **真实插件采用量已脱离主仓星标可单独核对**:主仓 `43,854★`(2026-12-19,⚠ 08-19 边车 `29,567★`)属 OpenViking 宿主项目背书,不能算插件热度;但 npm 包 `@openviking/dsh-memory-plugin@1.0.9` 月下载达 **43,981/月**(2026-11-19 ~ 2026-12-18),为纯插件侧实测消费量。
  - **第三方候选扩散至 6 条(+2)**:`edb224dca` 下 `delta` 命中 **4 同名(+1) + 2 描述(+1) = 6 个第三方条目**(重实现、配置面板、Studio 增强、多账户切换、双向隐私开关、写入队列看板),其中至少 4 条明确围绕官方插件扩展控制面或共享队列。
  - **零运行时外部 npm 依赖、跨 7 宿主共享同一内核**:插件 `package.json` 零 `dependencies`,仅声明 3 个 DSH peer;核心流控/HTTP/离线队列/URI 防护从 `examples/agent-hook-plugin/lib/` 按 import 闭包同步,一处修复覆盖 7 个宿主目标。
- **只是预期(推断)**:自动画像注入、每步召回、`viking://` 误用拦截与可选客户端摘要压缩可能减少跨会话重复交代背景的次数和工具试错成本;但 OpenViking 服务端侧记忆抽取/检索精度与端到端延迟未在本次实测,无法量化工时节省或召回准确率。

## 一屏事实

| 项 | 值 |
|----|-----|
| 官方条目 | `volcengine/OpenViking#examples/dsh-memory-plugin`([registry](../../../data/plugins/volcengine__OpenViking--examples-dsh-memory-plugin.yml)) |
| 类目 | memory(`667` 条,占比 `4.1%`) |
| 自述 | pre-step 自动召回与画像注入、会话捕获、`viking://` URI 防护、对接 OpenViking 服务端的 recall/write 记忆工具 |
| 声量 | 实测 **43,854★**(2026-12-19,**宿主主仓背书**)/ npm **43,981/月**(11-19~12-18);⚠ 历史边车 `29,567★`(2026-08-19) |
| 第三方扩散 | **6 个候选**(4 同名 + 2 描述;0009 新增 `superpenshine/dsh-openviking-su` 与 `huaiaishuai/dsh-memory-box`,详情见下) |
| 仓库 commit | `volcengine/OpenViking@4a94e6f37ec219e4128255c1f3304c2474f19047`(2026-12-19,`main`,目录 `examples/dsh-memory-plugin/`) |
| 包形态 | npm `@openviking/dsh-memory-plugin@1.0.9`(Apache-2.0);DSH bundle(`cordis.patch.yml` 3 行),0 运行时 `dependencies`,3 个 `@deepseek-ai/dsh-*` peer(`>=0.1.7-rc.2 <1.0.0-0`) |
| 适配层规模 | DSH 专属源码 13 个 `.mjs` 共 **1,177 行**(含 191 行 doctor 与 45 行 MCP proxy 入口)+ 10 个测试文件 **1,391 行**;共享内核 `shared/` 与 5 个 `skills/` 由 `sync.mjs` 在 `prepack` 生成 |

## 它到底是什么

不是一个孤立的记忆插件,而是 **OpenViking 跨 7 宿主记忆客户端体系的 DSH 适配器(`examples/dsh-memory-plugin/`)**,把 OpenViking 服务端(REST `/api/v1/*` + Streamable-HTTP `/mcp`)接进 DSH 的四个运行面:

1. **事件驱动的召回与捕获流**:DSH 不暴露完整 transcript 文件给插件(`host.mjs:67` `transcript: false`),所以适配器在进程内订阅 `agent/created`、`agent/pre-step`、`session/event`、`compaction/start`、`session/dispose` 与 `session/flush`,把事件逐条交给跨宿主共享的 `runStage()` 状态机(`index.mjs:152-233`、`host.mjs:53-106`、`agent-hook-plugin/lib/flow/index.mjs:84-150`)。
2. **stdio → Streamable-HTTP MCP 代理**:通过 `@deepseek-ai/dsh-mcp-client` 拉起本地子进程 `servers/mcp-proxy.mjs`,把服务端广告的全部工具暴露为 `mcp__openviking__*`(`mcp.mjs:17-19`、`mcp-env.mjs:19-38`、`servers/mcp-proxy.mjs:21-45`)。不用直连 `/mcp` 的原因是服务端 `stateless_http=True` 会对 `GET /mcp` 返回空闲 200 SSE 流,导致 MCP SDK 客户端卡死 `tools/list`(见 `README.md:122` 与 `agent-hook-plugin/lib/mcp-proxy-core.mjs:1-150`)。
3. **独立的捆绑技能提供方**:通过 `@deepseek-ai/dsh-skill-filesystem` 挂载隔离的 `providerName: "openviking"`(`includeDefaultRoots: false`、`watch: false`),交付 5 个内置技能(`skills.mjs:5-22`、`sync.mjs:85-89`)。
4. **会话级隐私策略 Cordis 服务**:通过 `ctx.provide("openvikingMemory", service)` 暴露 `normal` / `read-only` / `off` 三档按会话控制面,并沿 `session.header.parentSession` 向上继承最严策略(`index.mjs:48-147`、`policy.mjs:7-200`)。

## 怎么接进 DSH

**① Bundle 入口与依赖声明**:`package.json:36-40` 声明 `"dsh": { "bundle": { "patch": "./cordis.patch.yml" } }`,`cordis.patch.yml:1-3` 仅一行 `insert`:`id: openviking-memory-runtime`、`name: '@openviking/dsh-memory-plugin'`。插件导出 `name = "openviking-memory"` 与 `inject = ["agents", "sessions", "tools"]`(`index.mjs:17-18`),peer 范围锁定 `@deepseek-ai/dsh-llm`、`@deepseek-ai/dsh-mcp-client`、`@deepseek-ai/dsh-skill-filesystem` 的 `>=0.1.7-rc.2 <1.0.0-0`(`package.json:48-52`)。

**② 生命周期与工具钩子全表**(`index.mjs:174-253`):

| 注册点 / 服务 | 源码位置 | 作用与关键细节 |
|---|---|---|
| `ctx.provide("openvikingMemory")` | `index.mjs:125-147` | 向伴生插件提供会话隐私策略读写、`registerPolicyResolver`、`onPolicyChange` 与实时快照 |
| `agent/created` | `index.mjs:182-202` | 检测 `source === undefined` 时判定为 DSH `<=0.1.5` 并永久静默关闭(`:183-187`);重放离线队列、仅当 `agent.status === "idle"` 时 `agent.inject()` 画像,受 `untilAborted` 保护(`:258-269`) |
| `agent/pre-step`(`prepend: true`) | `index.mjs:206-222` | 先 `await next()` 拿到最终批次;`off` 模式剥离已注入 `<openviking-context>`(`:209-212`);仅抽真实用户输入(`decode.mjs:24-37`)触发召回,保留原 `decision` 属性(如 `startsRequestSeries`)并追加 `createUserMessage`(`host.mjs:38-45`) |
| `session/event` | `index.mjs:224-229` | 仅 `normal` 策略下捕获 `user/message`、`assistant/message`、`tool/call`、`tool/result` 与 `compaction/start`(`:20-21`) |
| `session/flush` + `ctx.effect` | `index.mjs:172-174,231-233` | 等待当前会话所有 `inFlight` 请求落定;退出时对打开会话触发 `session/dispose`(3,000ms 预算,`host.mjs:65`) |
| `tools/pre-execute` / `tools/post-execute` | `index.mjs:239-241`、`uri-guard.mjs:6-28` | 对 `read`/`glob`/`grep`/`edit`/`write`/`str_replace_editor` 传入 `viking://` 路径直接 `deny` 并提示对应 MCP 工具(技能路径指 `add_skill`);对 `bash`/`pwsh` 放行并附带 `additionalContexts` 提醒 |
| `tools/execute` | `index.mjs:242-244`、`mcp.mjs:28-48` | 为无 `session` 参数的 `mcp__openviking__session_history` 注入当前会话及 `isSeeded` 父链 ID(`session-id.mjs:26-34`),绕开 DSH 冻结调用参数与共享代理无调用方身份的限制 |
| `mcpClient` + `skillFilesystem` | `index.mjs:251-253` | 放在 `apply()` 最末且**故意不 await**,避免挂起的 MCP `tools/list` 阻塞上述生命周期注册;`mcpEnabled: false` 时二者同关 |

**③ Electron Desktop 与凭据传递细节**:DSH 会擦除子进程继承环境中形如凭据的变量,且子进程看不到 `cordis.patch.yml`。因此 `mcp-env.mjs:19-38` 通过子进程 `env` 显式写入 `ELECTRON_RUN_AS_NODE: "1"`(防止 Desktop 下 `process.execPath` 拉起第二个 Electron 窗口)与 `forwardConnectionEnv(config)`(强制 `OPENVIKING_CREDENTIAL_SOURCE=env`),确保代理与进程内运行时连到完全相同的端点与凭据。

## 关键实现

文件布局(`examples/dsh-memory-plugin/`,总计 1,177 行 DSH 适配代码):

```text
cordis.patch.yml             #   3 行:Cordis bundle insert 声明
package.json                 #  99 行:零 dependencies,3 peer,prepack 跑 sync.mjs
index.mjs                    # 269 行:全部钩子绑定、inFlight 跟踪、openvikingMemory 服务与策略同步
policy.mjs                   # 200 行:三档策略、1000 条 LRU、16 层 parentSession 最严继承、MCP 写工具判定
host.mjs                     # 108 行:DSH Host 适配对象、8 类工具 URI 引导、createUserMessage 包装
decode.mjs                   #  85 行:合成消息过滤、单事件转 turn、200 条 toolNames 游标
compressor.mjs               #  57 行:可选客户端召回压缩(无工具 ctx.llm.stream + 超时/取消竞态)
mcp.mjs + mcp-env.mjs        #  87 行:挂载 dsh-mcp-client、stdio proxy 环境构建、session_history 补参
config.mjs                   #  47 行:ovcli.conf / ov.conf / env / cordis.patch.yml 分层合并
session-id.mjs               #  34 行:dsh-<id> Windows 路径安全化 + SHA-256 前 12 位防碰撞 + 父链拼接
uri-guard.mjs + skills.mjs   #  54 行:pre/post URI 守卫包装 + 隔离 ctx.skills provider
servers/mcp-proxy.mjs        #  45 行:stdio→streamable-HTTP MCP 代理入口(复用 shared/mcp-proxy-core.mjs)
scripts/ov-memory-doctor.mjs # 191 行:独立 CLI 诊断(安装/配置/凭据/队列/连通性,不打印完整 API key)
shared/ & skills/            # 未入库:由 ../memory-plugin-shared/sync.mjs 按 import 闭包从 agent-hook-plugin/lib/ 生成
```

核心链路(均已核对到源码行号):

- **注入与缓存友好性**:召回与画像一律通过 `createUserMessage` 生成 `source: { kind: "plugin:openviking-memory", plugin: "openviking-memory", form: "instructions"|"recall"|"notice" }` 消息(`host.mjs:38-45,93-105`),不写 system prompt(避开 `minimal` 等 `complete: true` 预设抹掉插件注入,且事件可重放、可被压缩感知)。`decode.mjs:9-37` 排除 `plugin`、`plugin:*` 及非 `user`/`tool` 的一等合成消息(如 `time-context`),确保只有真实用户输入触发召回与捕获。
- **捕获、离线队列与提交**:`session/event` 经 `flow/capture.mjs:78-176` 送往服务端;网络失败或服务不可达时,`agent-hook-plugin/lib/pending-queue.mjs:1-120` 以目录 `0o700` / 文件 `0o600` 写入 `~/.openviking/pending/<sha256>_<retries>.json`(默认最多重试 3 次、TTL 7 天、每次启动最多重放 50 条),下一次 `agent/created` 自动重放。`compaction/start` 与 `session/dispose` 显式 commit;日常则通过 `PATCH /api/v1/sessions/<id>/config` 把 `pending_token_threshold` 与 `idle_timeout_seconds`(下限 300s)下发给服务端自动提交(`flow/commit.mjs:21-60`)。
- **URI 防护精度**:`agent-hook-plugin/lib/uri-guard.mjs:26-62` 扫描路径键与非正文键,故意跳过 `content`/`old_string`/`new_string` 等正文参数(避免写文档提到 `viking://` 时误拒),并先用等长空格遮蔽 `{{ov_privacy:...}}` 密封引用再匹配 `\bviking://` 正则。
- **隐私策略双保险**:当某会话被设为 `read-only` 或 `off` 时,`index.mjs:48-96` 同时调用 `agent.ctx.tools.restrict({ deny })` 与 `agent.ctx.tools.guard(...)`,在工具列表与执行期双重拦停;`policy.mjs:72-83` 优先认 MCP `annotations.readOnlyHint`,无注解时回退写工具集合与前缀正则,显式放行 `search`、fail-closed 拦截 `invoke_mcp_tool`、`policy.mjs:147-163` 沿父链最多追溯 16 层取最严模式(`off > read-only > normal`)。
- **可选客户端召回压缩**:默认关闭;开启 `recallCompress: "client"` 后,`compressor.mjs:5-57` 直接调当前 agent 的 `ctx.llm.stream({ tools: [] })` 做单轮无工具摘要压缩,经 `Promise.race` 强绑超时与取消信号,且不写入会话日志。
- **HTTP 认证与防劫持**:`agent-hook-plugin/lib/ov-http.mjs:27-120` 统一发送 `Authorization: Bearer`(故意不发 `X-API-Key`),仅当 `cfg.sendIdentityHeaders` 为真时附带 `X-OpenViking-Account`/`X-OpenViking-User`,并把返回非 JSON 的 2xx(例如认证网关/WAF 登录页 HTML)判为失败而不是静默成功。

## 为什么它突出

- **从“单向官方示例”演进为“带控制面扩展点的官方基线”**:`edb224dca` 下注册表共有 **6 个第三方条目**命中 `openviking`(4 同名 + 2 描述,较上期 +2):

| 第三方条目 | 类目 | 命中类型 | 方向(注册表自述级,未读源码) |
|---|---|---|---|
| `A2chitect/dsh-openviking-enhance` | `ui` | 同名 | DSH Web 端 Studio 面板 + 会话提交状态胶囊 + 右侧检索面板(独立 tarball) |
| `Rxiain/dsh-openviking` | `memory` | 同名 | 独立重实现(`memsearch`/`memadd`/`memcommit`/`memlearn` 等工具) |
| `xbzbing/dsh-openviking-manager` | `memory` | 同名 | 官方插件配置界面、连接诊断、输入栏会话开关与主题隔离召回调优 |
| `superpenshine/dsh-openviking-su` | `memory` | 同名(0009 新增) | 为 `dsh-memory-plugin` 提供按对话下拉切换的多账户支持 |
| `Kingzhoudk/dsh-memory-switch` | `memory` | 描述 | 跨渠道会话记忆双向开关,安装 OpenViking 时拦截其召回、捕获与提交 |
| `huaiaishuai/dsh-memory-box` | `memory` | 描述(0009 新增) | 将 OpenViking 写入队列变成可暂停/补写/清理/AI 自修的可视化看板 |

- **源码级解释了扩散结构**:官方插件自己故意不提供设置 UI(`docs/DETAIL.zh.md:56`),但暴露了 `openvikingMemory` Cordis 服务(`index.mjs:142-147`)与磁盘队列 `~/.openviking/pending/`(`pending-queue.mjs:33`),于是社区沿着「UI 配置面板 / 会话开关 / 多账户切换 / 队列看板」四个空缺自然长出伴生扩展;同时 `npm` 侧 **43,981/月** 的下载量证实了真实安装基础。

## 代价与边界

- **强依赖外部 OpenViking 服务端与版本线**:无本地独立存储模式;默认未配置时退回 `http://127.0.0.1:1933` 无鉴权端点(`scripts/ov-memory-doctor.mjs:121-122`),远端部署则全部会话正文与工具结果(开启 `captureToolResults` 时)均通过 HTTP 离开本机,且服务端需支持 `viking://~` 与自动提交策略(`>=0.4.14`)。
- **失败默认 fail-open**:`index.mjs:163-166` 捕获所有阶段错误并只打 `ctx.logger?.debug`,`ov-http.mjs:44-47` 把网络错误折叠为 `{ ok: false, status: 0 }`;服务挂掉或鉴权失效时会话照常进行,只有离线队列在 `~/.openviking/pending/` 积压(7 天后自动过期清理,`pending-queue.mjs:30`),需靠 `ov-memory-doctor` 排查。
- **隐私模式边界**:切到 `read-only` 或 `off` **不回溯删除**此前已发往服务端或已落入 `~/.openviking/pending/` 的消息(`README.md:187`);`setSessionPolicy` 的进程内 LRU 仅保 1,000 条(`policy.mjs:111,175-179`),持久化必须由外部插件通过 `registerPolicyResolver` 实现;`read-only` 下 `mcp__openviking__invoke_mcp_tool` 会被 fail-closed 整体拒绝(`policy.mjs:25`)。
- **单 MCP 代理的进程级作用域限制**:整个 DSH profile 只拉起一个 `servers/mcp-proxy.mjs` 子进程(`README.md:126-129`),其 `actor` peer 固定在启动目录解析(Desktop 下启动目录是 profile 目录而非代码仓,默认无仓库 peer);且 `mcp__openviking__remember` 写入服务端短会话而非当前 `dsh-<id>` 流。
- **多工作区配置进程期缓存不热更新**:`configFor(cwd)` 对每个目录只解析一次并缓存到进程结束(`index.mjs:28-32`),修改 `ovcli.conf` 后必须彻底重启 DSH(Desktop 需 `⌘Q` 或托盘退出)。
- **凭据经子进程环境转发与离线队列落盘**:虽然 `pending-queue.mjs:39-40` 在 POSIX 显式设 `0o700`/`0o600`,但 Windows 上 `chmod` 为尽力而为(`:51-53`),离线 JSON 含明文对话载荷;MCP 代理子进程通过环境变量持有 resolved `apiKey`(`mcp-env.mjs:23-28`),同机有权读取进程环境的程序可见。
- **DSH 1.0 硬拒与宿主版本漂移风险**:`peerDependencies` 设为 `<1.0.0-0`,跨大版本会被 DSH 拒绝加载;源码直装容易踩未执行 `sync.mjs` 缺 `shared/` 或 profile 本地装旧版 `@deepseek-ai/dsh-skill` 遮蔽宿主包的坑(`README.md:36,87-106`)。

## 可信度与复现

证据等级 **★★★**:完整阅读 `examples/dsh-memory-plugin/` 全部 13 个生产 `.mjs` 模块、`package.json`、`cordis.patch.yml`、`README.md`、`docs/DETAIL.zh.md`、`locale/zh.json`,以及 `examples/memory-plugin-shared/sync.mjs` 与 `examples/agent-hook-plugin/lib/` 中 `flow/{index,start,prompt,capture,commit,tool}.mjs`、`ov-http.mjs`、`pending-queue.mjs`、`uri-guard.mjs`、`credentials.mjs`、`mcp-proxy-core.mjs` 的核心实现。OpenViking Python/Rust 服务端本体与 6 个第三方衍生仓的源码**未读**,文中涉及衍生功能与服务端行为之处均已标明出处。

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/volcengine/OpenViking.git /tmp/ov
git -C /tmp/ov sparse-checkout set examples/dsh-memory-plugin examples/memory-plugin-shared examples/agent-hook-plugin/lib
git -C /tmp/ov rev-parse HEAD                    # 4a94e6f37ec219e4128255c1f3304c2474f19047
wc -l /tmp/ov/examples/dsh-memory-plugin/*.mjs \
      /tmp/ov/examples/dsh-memory-plugin/scripts/*.mjs \
      /tmp/ov/examples/dsh-memory-plugin/servers/*.mjs

# 扩散核验(在 awesome-dsh-plugin 仓库根)
grep -ril openviking data/plugins/ | wc -l       # 7(1 锚自身 + 6 第三方候选)
```

## 待验证

- **OpenViking 服务端抽取与检索实测**:服务端侧记忆抽取质量、`viking://~` 分层索引召回准确率、自动提交触发成本以及 `recallCompress: "client"` 在真实模型下的延迟与收益,本次未部署实测。
- **6 个第三方衍生的真实代码耦合度**:`xbzbing/dsh-openviking-manager`、`Kingzhoudk/dsh-memory-switch`、`superpenshine/dsh-openviking-su` 是否真正消费 `ctx.get("openvikingMemory")` 服务或改写 `ovcli.conf`、`huaiaishuai/dsh-memory-box` 是否直接读写 `~/.openviking/pending/` 均来自注册表自述,尚未逐仓源码核验。
- **真实 DSH Desktop 表现**:官方 `README.md:73,220` 自承 CI 仅在 Linux 上用 npm `dsh` 模拟 Desktop profile,真实 macOS/Windows Desktop 下的 Electron 代理寿命、休眠重连与客户端压缩延迟仍需真机验证。

## 相关档案

- memory 类全貌:[../README.md](../README.md)
- 子分类成员与横向对照:[README.md](README.md)
