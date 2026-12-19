# compression — 上下文压缩与无损压缩回溯

> 把长会话压进有限窗口,或在宿主原生压缩后保住可验证原文与前缀缓存:主动代理摘要折叠 vs 被动无损事件 DAG 归档。数据截止 `edb224dca`(2026-12-19)。

## 定义

围绕“长会话爆窗与压缩失真”的两条工程路线:
1. **主动改写请求表示**:站在宿主与模型 API 之间折成可逆摘要并顶掉宿主原生压缩;
2. **被动无损归档与作用域工具面控制**:不替换宿主原生压缩,镜像完整事件流并沿 `compaction/summary` 建 SHA-256 血缘 DAG 供压缩后按需精确回读,同时靠缓存稳定导航提示与 Scoped 工具面护住前缀缓存。

## 成员(人工确认)

| 条目 | 实时声量(2026-12-19) / ⚠ 08-19 边车 | 说明 | 第三方候选(`edb224dca`) | 单卡 |
|------|--------|------|------|------|
| `ranxianglei/billion-context` | `9,555★`*(主仓) / `3,076,174/月` · ⚠ 无记录(缺口) | 主动路线:本地 HTTP/WS 压缩代理 + `acp-kernel`;DSH 侧用两行 bundle 条目抢压缩车道并关掉宿主原生自动压缩;可逆 `decompress` | `9`(2 同名 + 7 描述) | [01](01-billion-context.md) ★★★ |
| `Minglink/dsh-infinite-gen-5`(注册表旧名 `dsh-infinite-gen-4`) | **`5,150★`** / `765f` / 未发 npm · ⚠ 无记录(缺口) | 被动路线 + 注册表漂移实证:本体已从早期破甲提示转型为多宿主逆向工作台(v1.6.3);不替换宿主压缩,内置零 LLM 本地 SQLite LCM 压缩 DAG 归档 + 抗重放 `ig5dash` + Scoped Core8/Full44 工具面 | `1`(`dsh-ig5-badge-hider`) | [02](02-dsh-infinite-gen.md) ★★★ |

> ⚠ 两条在 2026-08-19 星标边车里均无记录,**不是 0**;`billion-context` 的 `9,555★` 与 npm `3.08M/月` 属跨 22 宿主的主项目与 `bili` CLI,不可单算为 DSH 适配层热度;`dsh-infinite-gen-5` 为 `session` 类目最高星原生仓(`5,150★`),但须注意其高星同时承载了逆向工作台与历史仓名重定向,且未发布 npm。

## 立卡条件

≥300 星,或被 ≥3 个条目引用其压缩协议。

> 立卡记录:`billion-context` 按主仓高星(`9,555★`)+ npm `3.08M/月` + `9` 条第三方候选立卡;`dsh-infinite-gen-5` 按 `session` 全类目最高星原生仓(`5,150★ / 765f`)与纠正注册表图文漂移、剖析被动 LCM 无损压缩架构立卡。门槛未变。

## 生长

两张 ★★★ 源码卡恰好给出了 DSH 长会话压缩工程的**两条截然相反的设计路线**:

| 维度 | 主动代理替代([01-billion-context](01-billion-context.md)) | 被动无损归档([02-dsh-infinite-gen](02-dsh-infinite-gen.md)) |
|---|---|---|
| **与宿主原生压缩关系** | 彻底顶掉(`bili-compaction-gate` 借 cordis INTERNAL `internal/config` 把嵌套 `compaction-basic` 改为 `disabled: true`) | 完全保留(`hostCompactionReplaced: false`),仅监听 `agent.session.log` 镜像 5 类事件与 `compaction/summary` 血缘 |
| **是否劫持模型流量** | 是(重写 `globalThis.fetch` 与 Codex WS 经本地代理转发全量 prompt/凭据) | 否(零流量代理、零额外 LLM 调用) |
| **可逆恢复机制** | 模型自主调 `compress`/`decompress`,三层 LSM block 覆盖渲染 | 模型经 `ig5_profile(memory=search/read/expand)` 按 `kind/id/sha256` 从 `memory.sqlite` 逐页回读原文 |
| **前缀缓存策略** | `tokenSnapshot` 写死 + `apply()` 阻塞 ≤2s 等工具落地防首轮换表 | `order: 85` 导航提示省略动态计数防反复刷快照 + Scoped Core8 工具面(但补丁默认 `toolset: full` 抵消该优势) |
| **主要结构性代价** | 依赖非公开钩子、双层压缩静默冲突风险、代理见全量凭据 | 非通用压缩器(仅 `ig5_*` 会话激活)、`CC-BY-NC-SA-4.0` 非商用、默认 `approvalMode=auto` + `POST /ig5-action` 无鉴权写面 |

**跨类边界**:DSH 原生 ACP 曾有一个实现(`billion-context-dsh`),2026-10-24 已停维护并指向上游 `ranxianglei/billion-context`,因此不立卡;`dsh-infinite-gen-5` 虽已转型为多宿主逆向工作台,但因其在注册表仍占 `session` 类目最高星位且内含完整的被动无损压缩归档架构,故保留在本子分类并如实标清边界。
