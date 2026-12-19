# free-providers — 免费/订阅聚合

> 面向“免 Key 开箱可用”或“一站式聚合多免费池与多账号渠道”的模型供给入口；核心价值在降低算力获取门槛与跨池兜底，核心风险在协议伪装、云中转隐私与 ToS 边界。数据截止 `edb224dca`（2026-12-19）。

## 定义

1. 插件自带至少一条**免 Key / 匿名 / 维护者协付**的免费模型车道，或把多家不同厂商的免费池与账号渠道打包进同一插件统一分发；
2. 负责向 DSH 注册模型路由（`ctx.llm.registerAdapter`），并常伴随本地 OpenAI/Anthropic 兼容转发网关或跨车道降级链；
3. **边界划界**：仅接用户自有单一/成对平台账号且不提供匿名/协付免费池的，归 [provider-connect](../provider-connect/README.md)；不自带免费算力、只在已有配置之上做任务规划与选路的，归 [routing-gateway](../routing-gateway/README.md)。

## 成员（人工确认）

| 条目 | 实时声量（2026-12-19） / ⚠ 08-19 边车 | 说明 | 第三方候选（`edb224dca`） | 单卡 |
|---|---|---|---|---|
| `Ebony-Vinyl/dsh-our-free-model` | `99,881★ / 2,900f` · ⚠ `—` | 全库 #1 原生仓：OpenCode 指纹免费车道 + Kilo 免费池 + GitHub Star 门禁 EAC 网关 + 10 渠道包 + 78 聚合商 + 本地网关/插件平台 | 8（余额栏、接力链、选择器、下游业务插件） | [01-dsh-our-free-model](01-dsh-our-free-model.md) ★★★ |

**未立卡观察池**：`iJetLi/dsh-providers-hub`（`255★ / 55f`，OFM `vendor/channel-pack/` 吸收的 10 渠道 MIT 上游）、`yu-wenchao/dsh-opencode-free-models#dsh-opencode-free-models`、`itongxiaojun/dsh-openrouter-free-models`。

## 立卡条件

实测 `≥500★`，或催生 `≥5` 个第三方伴生/硬耦合插件，或提供全赛道首个代表性供给机制。

## 生长

本分支已被 `dsh-our-free-model` 拉成全库最强的流量黑洞——但它同时展示了两件值得行业警醒的事实：一是**星标机制化**（用 GitHub OAuth + 12 小时 Star 复检作为自建 EAC 协付网关的入场券，直接制造 99,881★ / 2,900f 的极高星叉比），二是**平台化膨胀**（单个插件吸收上游 10 渠道包、内建 Ed25519 自更新、Tauri 桌面壳、本地转发与 Worker 沙箱子插件市场，成为寄生在 DSH 内的“次级生态”，已有 8 条第三方插件专门围绕它的网关、余额与 `combos` 构建）。选用本分支任何插件前，务必先审阅单卡中的**正文可见性、ToS 伪装与自更新信任边界**。
