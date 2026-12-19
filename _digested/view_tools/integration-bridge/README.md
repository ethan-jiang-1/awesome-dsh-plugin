# integration-bridge — 集成桥

> 把外部服务/协议接进 DSH:远程 MCP 网关、OAuth API 平台、异构数据源。

## 定义

连接层的工具:把外部 MCP server、SaaS API 网关或数据库系统接进 DSH 会话。判定标准:插件的核心价值在于“把外部系统的能力与鉴权稳定连通进来”,而非在本地独立实现业务逻辑。

## 成员(人工确认,2 张 ★★★ 源码卡)

| 条目 | 实时(2026-12-19) | 边车 ⚠(08-19) | 说明 |
|------|---:|---:|------|
| omdsh-dev/dsh-data-agent | 145★ / 2,613/mo | 55★ / 1,746 | 不引驱动:把九种数据库 CLI 包成 7 个工具,再给 schema 建一部版本化 Catalog([01](01-dsh-data-agent.md) ★★★) |
| yikart/AiToEarn#dsh-plugin-aitoearn | 30,447★(主仓) / — | — | 内容变现桥:OAuth 2.1 全套自实现(DCR+PKCE+设备码)的远程 MCP 桥 + 13 子技能包,双站(cn/ai)授权隔离、15s mtime 热重同步([02](02-aitoearn.md) ★★★) |

**未立卡成员(待孵,第 3 例候选)**:百度官方 org 的 `baidu/aiqicha-dsh-mcp-oauth` 及 `legal` / `tender` 两个变体(0008 新入,同为 OAuth 远程 MCP 桥,2026-12-02 建仓)——与 `AiToEarn` 同属 OAuth MCP 桥接形态,待源码级复核后决定是否立为本子分类第 3 张卡。

## 立卡条件

被 ≥5 个条目复用同一桥接协议;或成为某类外部服务在 DSH 生态的事实接入面。

> 历史破例:`dsh-data-agent`(⚠ 55★ / 下载 1,746 / 0 扩散)初立卡时作为本子分类首个数据库桥接高下载样本破例立 ★★★;`AiToEarn`(主仓 30,447★ / 插件本地 1,433 行 / 无 npm)作为注册表首个 OAuth 2.1 自管理 + skills bundle 双提供方桥破例立 ★★★。默认门槛未变。

## 生长与路线对照

本子分类已呈现两种截然不同的桥接工程路线:

| 维度 | [dsh-data-agent](01-dsh-data-agent.md)(本地 CLI 数据桥) | [AiToEarn](02-aitoearn.md)(OAuth 自管理远程 MCP 桥) |
|---|---|---|
| 连接通道 | 本机 8 种数据库 CLI 子进程 + ClickHouse HTTP(不走 MCP) | 自维护 Streamable HTTP MCP 客户端 + 13 子技能包 |
| 凭据与刷新 | `passwordRef` 经 DSH `ctx.credentials` 按次解析,走子进程 env/stdin | 自实现 OAuth 2.1(DCR+PKCE+设备码),明文落盘 `~/.aitoearn/oauth.json`(0600),每 15s 轮询 mtime 免重启重握手 |
| 本地与云边界 | 数据查询直连用户内网/本机库;无外部 SaaS 中转 | 内容、发布与账号托管全经 AiToEarn 云(cn/ai 双站互斥),无脱云降级 |
| 结构性代价 | `readonly` 默认关、`sql-write` 不接审批栈、preset `{{cwd}}` 在 0.2.1-rc.5+ 存在变量漂移风险 | 服务端工具面不可钉版、云不可用则 13 类工具全灭、明文令牌文件脱离 DSH 沙箱 |

> 另与 `single-purpose` 中的托管代理薄壳([treg](../single-purpose/01-treg.md))对照:`treg` 复用官方 `dsh-mcp-client` 并用静态环境变量 `!!js` 门控,代码极薄(150 行)但不支持动态 OAuth 令牌刷新注入;`AiToEarn` 为突破静态 cordis config 限制选择全套自维护 OAuth + MCP 客户端(1,433 行),换来免重启热刷新与动态工具面同步。
