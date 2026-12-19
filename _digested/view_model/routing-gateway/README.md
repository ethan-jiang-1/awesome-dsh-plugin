# routing-gateway — 路由与网关

> 位于已有模型配置与官方 CLI 之上的调度层：按任务特征、预算上限、故障健康度或工作包依赖自动分配模型与执行通道。数据截止 `edb224dca`（2026-12-19）。

## 定义

1. 核心职责是**选路、拆包、故障切换、预算控制或统一网关编排**，而不是提供免 Key 免费算力；
2. 消费用户已在 DSH 或本机配置好的正规模型 API / 官方厂商 CLI / 订阅连接，对其输出可控的路由决策、执行收据或故障转移；
3. **边界划界**：以提供匿名/协付免费模型池为主的，归 [free-providers](../free-providers/README.md)；以逆向/OAuth 接入单一商业平台账号为主的，归 [provider-connect](../provider-connect/README.md)。

## 成员（人工确认）

| 条目 | 实时声量（2026-12-19） / ⚠ 08-19 边车 | 说明 | 第三方候选（`edb224dca`） | 单卡 |
|---|---|---|---|---|
| `Alice-Marx/dsh-model-router` | `1,038★ / 39f` · ⚠ `—` | 双版本发行（纯路由 / 完整 Bot 工作区）：DAG 分配求解器 + 锁文件预算预占 + 15 款官方 CLI 沙箱托管 + 远程电脑配对 | 0 确证衍生（另有 7 条独立同名 `model-router`） | [01-dsh-model-router](01-dsh-model-router.md) ★★★ |

**未立卡观察池**（注意：以下多条均名为 `dsh-model-router`，但彼此为独立实现，**并非** `Alice-Marx` 分支）：
- **透明故障切换 / 虚拟 ModelID 派**：`welsione/dsh-model-router`（单逻辑 ModelID 汇聚多供应商 + 首 token 前切换冷却 + tier1/2/3）、`bill277048-hash/DSH-model-router`（规则路由 + 首 token 前无感 failover + cooldown 熔断）；
- **输入栏步级选路派**：`Neptune810/dsh-model-router`（接管输入栏模型选择器按 agent 步骤调模型与思考档位；`ebluffy/dsh-model-router` 为其英文分支）；
- **轻量委托派**：`yunxiao11xie/dsh-model-router`（串行 `delegate` 工具 + 国内模型档案）、`WangZW928/dsh-model-router-lite`（引导原生子 agent 选模）。

## 立卡条件

实测 `≥500★`，或在路由求解、首 token 前故障切换、预算控制面形成被广泛参照的架构样板。

## 生长

当前 DSH 的路由赛道已经分化出两条截然不同的架构接缝：**透明虚拟 Provider 派**（注册虚拟模型 ID，在 `ctx.llm` 层做首 token 前静默 failover 与熔断，主打“对主对话无感”）与**显式规划与执行工作台派**（以 `Alice-Marx/dsh-model-router` 为代表，纯路由版甚至不注册 `ctx.llm` provider，而是在 `ctx.tools` / `ctx.commands` / `typert` 层做 DAG 拆包、人工确认费用预览、事务性预算预占和 15 款官方 CLI 的隔离 worktree 执行，完整版更演化为内嵌 DS-Bot 的持久化多 Bot 工作区）。另外需特别注意：注册表里多款 `model-router` 插件共用相似名称甚至相同插件 ID，不可盲目同装。
