# provider-connect — 模型平台直连

> 复用用户本机已登录的单一或成对商业 AI 平台（桌面端/IDE/订阅套餐）额度直连 DSH；按用户本人账号真实扣费，不提供公共免费池。数据截止 `edb224dca`（2026-12-19）。

## 定义

1. 以特定商业产品/订阅体系（如 WorkBuddy、Trae、Qoder、ChatGPT/Codex、Claude、Command Code、Antigravity）为目标，通过 `ctx.llm.registerAdapter` 注册对应平台路由；
2. 凭据来自**用户自己的登录态**（官方 OAuth、PAT、或读取本机已安装桌面客户端的登录文件/密钥），扣费与限流完全归属用户本人账号；
3. **边界划界**：自带匿名免费车道或聚合十余家免费/白嫖渠道包的，归 [free-providers](../free-providers/README.md)；在多个已配置供应商或官方 CLI 之上做任务拆分、选路与成本核算的，归 [routing-gateway](../routing-gateway/README.md)。

## 成员（人工确认）

| 条目 | 实时声量（2026-12-19） / ⚠ 08-19 边车 | 说明 | 第三方候选（`edb224dca`） | 单卡 |
|---|---|---|---|---|
| `dingminhua/dsh-connect-workbuddy` | `2,745★ / 262f` · ⚠ `—` | WorkBuddy 国内/国际双区并行直连：`ELECTRON_RUN_AS_NODE` 借 App 解密凭据 + 子进程隔离 Turing SDK + 自动换号池 + 积分胶囊 | 3 强耦合伴生/分支（全库 `workbuddy` 词命中 118 条） | [01-dsh-connect-workbuddy](01-dsh-connect-workbuddy.md) ★★★ |

**未立卡观察池**（2026-12-19 全量实测）：
- `XDTrees/dsh-workbuddy-xdpool`（`744★ / 81f`，同仓另挂 `XDTrees/dsh-xdpool`，WorkBuddy 多账号轮换容错池）
- `V1ki/dsh-plugin-subscriptions`（`682★ / 128f`，ChatGPT/Claude/Grok 三大订阅直连 + 生图/生视频/搜索）
- `WSL043/dsh-codex-subscription`（`626★ / 67f` · ⚠ 边车 `15★`，ChatGPT OAuth Codex 订阅直连）
- `Mars-Sea/dsh-commandcode-provider`（`522★ / 42f` · ⚠ 边车 `62★`，Command Code 路由，旧边车榜首）
- `lili-luo/dsh-plugin-bundle`（`373★ / 45f`，0009 增量雷达新星，单仓三条目转接 Antigravity/Devin ACP 与 DuMate）
- `dingminhua/dsh-connect-trae`（`356★ / 45f`，同作者 Trae 中国区直连）

## 立卡条件

实测 `≥500★` 且具代表性平台适配机制，或被 `≥3` 个第三方插件直接复用其路由/模型契约。

## 生长

本分支是 `model` 类里**数量最多、迭代最频繁、与上游猫鼠博弈最激烈**的一支。以 WorkBuddy 一系为例，全库已出现 **118 条**提及 `workbuddy` 的条目；头部 `dsh-connect-workbuddy` 为跟上桌面端静态加密（5.6+ `$wbEncrypted`）、.NET 引导器目录变化（5.12+）、Turing 风控设备头与 6004/14003 错码分化，已演进至 `v5.41.1`（7.9 万行 TS + 305 测试目录项），并反向长出调用其签到路由与对外转协议的伴生插件。选型本分支时，第一眼要看的是**上游接口是否官方公开、账号风控声明是否诚实、以及版本维护是否跟得上桌面端更新**。
