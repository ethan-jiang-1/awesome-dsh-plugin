---
title: "生成式界面 · dsh-genui"
domain: reshape-product
kind: sample
positioning: "pinned 0.16.0（原 0.15.0）source：60 组件白名单、≤1.6KB 提示+64KB SKILL.md、DOM 围栏 + render_ui 第二通道；无 iframe 沙箱。"
takeaway: "声明式 JSON 白名单 + 同源 React 树（60 组件、≤1.6KB 系统提示 + 64KB 按需 skill + render_ui 第二通道）；无 iframe/CSP 隔离，对照 22_沙箱生成界面。"
read_when: "要让模型输出可交互组件；或要设计容错的内容协议。"
status: observed
updated: 2026-12-19
---
# 生成式界面 · dsh-genui:把回复本身变成产品界面

> **研究范围**：2026-12-19 同步至 **`@changfenhuang/dsh-genui@0.16.0`**（commit `382a4a61`，2026-11-18，另见 `_digested/view_ui/inline-genui/01-genui.md`）；原固定版本复核锚点 `0.15.0`（commit [`e00bdcf`](https://github.com/omdsh-dev/dsh-genui/commit/e00bdcfbf7d4492afc95d5e52af350d6b68882c6)，完整分源见[`08 源码复核`](./_证据/08_生成式界面-dsh-genui-源码复核.md)）保留作历史对照。未运行目标构建与浏览器 e2e。
> **证据成熟度**：`0.16.0`（`382a4a6`）的 60 组件注册表、`≤1.6 KB` 系统提示 + `64 KB` 按需 `SKILL.md`、`render_ui` 第二通道、同源 DOM 渲染与无 iframe 沙箱安全边界均为固定源码 `机制参考`；历史 `0.15.0` tarball provenance 缺口留档，无 `[RUN]`。
> **类**:`2` 内容形态 · **层**:3（槽位/内容）+ 4（身份/模型表达） · **★ 1,172 / npm 60,443**（2026-12-19 实时；2026-10-31 快照 `827★ / npm 48,798`）
> **一句话**：以声明式 JSON 协议（60 组件、`≤1.6 KB` 常驻系统提示 + `64 KB` 按需 `SKILL.md`）加宿主同源 React 渲染器实现生成式界面（主通道为 DOM `dsh-ui` 围栏观察器，第二通道为 `render_ui` 工具 + 会话面板 dock）——与 [`22_沙箱生成界面-dsh-visualize`](./22_沙箱生成界面-dsh-visualize.md) 构成「声明式同源组件 vs 不透明 iframe 沙箱 HTML」的路线对照。
> **借鉴价值**：**① 系统提示压到 ≤1.6 KB、把 64 KB 组件字典外置为按需 `SKILL.md`，解决每轮 token 膨胀；② 主通道（DOM 围栏）+ 第二通道（`render_ui` 工具/dock 面板）共享同一 `processGenuiSpec` 修复流水线；③ strict JSON 白名单与节点级 `partialRepairGenuiSpec` 容错不是浏览器沙箱——无 iframe 隔离，mermaid/ECharts 渲染绕过即同源失守；④ action payload 只是 `[genui-action]` 用户消息，不等于授权或幂等保证。**

> **样本档案**
> **repo**:[`omdsh-dev/dsh-genui`](https://github.com/omdsh-dev/dsh-genui) · **npm**:`@changfenhuang/dsh-genui`（**警惕**：非 scoped `dsh-genui` 是无关的 Vue/OpenTiny 包） · **同步版本**:`0.16.0`（`382a4a6`；原复核 `0.15.0`）
> **目录条目**:`data/plugins/omdsh-dev__dsh-genui.yml`(`ui`)
> **文档装法**:`dsh plugin --profile web add @changfenhuang/dsh-genui` → 重启宿主并刷新页面
> **证据链**：原 `0.15.0` 复核见[`08 源码复核`](./_证据/08_生成式界面-dsh-genui-源码复核.md)；`0.16.0`（`382a4a6`）源码增量同步自 `_digested/view_ui/inline-genui/01-genui.md`。对照沙箱路线见 [`22_沙箱生成界面-dsh-visualize`](./22_沙箱生成界面-dsh-visualize.md)。

---

## 它想干什么 · 为什么值得借鉴

**意图 [DOC]**：README 将 GenUI 描述为 assistant message 中 `dsh-ui` fenced JSON 的呈现器，宣称可在回复中生成可操作组件；本次验证了仓库 source 对 DOM fence channel 的实现，但历史样本并无 npm/source tag 对齐证据。

**意义 [SRC-TARGET/OBS]**：pinned source 证明该实现观察 assistant DOM 内容并解析特定 fence；这不是“宿主给了正式内容协议扩展 API”，且与 DSH chat-node slot 的机制不同。它需要针对 MutationObserver/render ordering/fence fallback 承担 DOM lifecycle 与宿主 MarkDown renderer 的兼容成本。

**用户价值 [DOC/OPEN]**：README 描述排序/过滤/本地滑杆和 action feedback；测试目录包括 debounce/agentloop/fallback cases，但本次未执行。不得将模型收到 action payload 说成业务确认、权限授权或至少一次/至多一次执行保证。

**表达 [DOC/SRC-TARGET]**：README 描述无 action 控件 disabled、无效 fence 回退代码块；pinned source/tests 对部分 schema/fallback path 有支持。复杂引擎静态资源加载失败、异步资源完成后的卸载等不应推成“用户永远看到原文”的普遍保证。


## 0. 一页速览

| 主张/机制 | 固定 source / DOC 证据 | 边界 |
|---|---|---|
| 当前 source identity | 同步至 `omdsh-dev/dsh-genui@0.16.0`（commit `382a4a6`，33,821 行 TS/TSX、161 spec）；原 `0.15.0` 复核留档于 `08` memo | `0.15.0` 历史卡 npm provenance 未补，以 `0.16.0` 源码为主 |
| 组件与提示词分层 | **`COMPONENT_SCHEMAS` 60 个组件类型**（27 diagram kind、14 ECharts preset）；每轮系统提示 `genui:fence` 压在 **≤1.6 KB**（tests 钉 ≤1,600 字符），完整组件字典放随包 **64 KB `SKILL.md`**（rank 600 按需加载） | 复杂 UI 实际成本为“1 次 skill + 1 次 `validate_dsh_ui` + 1 次正文”，非零成本 |
| 双通道渲染 | 主通道为 DOM `dsh-ui` 围栏观察器（`createRoot` 挂宿主 DOM）；**第二通道为 `render_ui` 工具**（宽松 `{ spec }` schema，`tool.call.toolview` 渲染并同步推至 `conversation.input.dock` 面板）+ `dsh-go` 原生桥 | DOM 通道依赖宿主 markdown class，不是 native fence slot；`render_ui` 工具卡片自身未装 `GenuiActionContext`，按钮动作经面板回传 |
| Schema/fallback | `processGenuiSpec` 别名归一→确定性修复→校验→`partialRepairGenuiSpec` 逐错丢坏节点（上限 200 节点 / 8 层）；根不可修退回原代码块 + 诊断条；回合尾 `fence-feedback` 最多 `steer` 2 次 | 未实测运行；首次围栏后会 idle 预取 ~1.25 MB gzip 的 mermaid + three |
| Actions | 正文/面板经 `conversation.send` 发 `[genui-action] <name> <JSON>` 用户消息；quiz 带 `correct` 本地判题；仅 slider 有 debounce | payload 是用户消息，非业务授权或幂等保证；`inputType:password` 配独立 `action` 仍可回传模型 |
| Trust | 声明式 JSON 白名单、无 `eval`/`innerHTML`、`svg` 走 `data:image/svg+xml` 进 `<img>`；**直接挂载宿主同源 DOM，无 iframe/CSP 隔离** | mermaid 正则复检与 ECharts 清洗若被绕过即宿主同源失守；图片/音视频 URL 可外链打点。需要强隔离请看 [`22_沙箱生成界面`](./22_沙箱生成界面-dsh-visualize.md) |
| Tests / CI / RUN | `0.16.0` 含 161 份 spec（28,655 行）与 `scripts/e2e.mjs` / `e2e-visual.mts`；本轮未运行 | 无 `[RUN]`，不宣称实机通过 |

---

## 1. 它在产品里的位置

| 层 | 动作 | 说明 |
|---|---|---|
| 3 槽位 | 会话里的可交互块 + `/panel` 常驻面板 | 不注册新页,寄生在已有容器 |
| **4 身份** | 给模型一套**新的输出词汇** | 本线唯一一例真正改变"模型能说什么"的插件 |

### 1.1 为什么它是"内容形态"而不是"壳"

```
Host --streams Markdown prose & ```dsh-ui fence--> DOM --检测 fence 并按白名单规范化--> GenUI
```

它**没有**新窗口、没有新页面、没有新路由。它只做一件事:**把一种特殊格式的文本,在渲染时换成一个组件**。这条路的代价与收益:

| | 内容协议(它的选择) | 若改成 API(注册渲染器) |
|---|---|---|
| 宿主改动 | **零**(不 patch、不改 `node_modules`) | 需要槽位 |
| 模型侧成本 | 要教会模型一种格式 | 要教会模型调工具 |
| 失败表现 | 退化成代码块(**可读**) | 白屏或空块 |
| 流式支持 | 边到边解析边挂载 | 通常要等完整参数 |

---

## 2. 机制与信任边界

### 2.1 DOM fence 是本项目扩展层，不是 DSH native fence slot

`[DOC][SRC-TARGET]` 固定 source README/source 使用 assistant DOM 中严格标记为 `dsh-ui` 的 fence channel；DOM observer 扫描/挂载 fence，而不是注册一个 DSH fence-level renderer。DSH rc.3 的 `conversation.chat.node` slot 按 `ChatNodeKind` 替换整个节点，不提供围栏内部文本替换 API。两者不能混称“使用原生 GenUI slot”。

> **洞察**：若扩展依赖 DOM 观察，要记录宿主 Markdown renderer、节点 identity、streaming mutation、cleanup owner；DOM workaround 应明确与 native slot 的不同故障面。

### 2.2 Schema / node guards 与 fallback 层次

Pinned `SKILL.md` 定义字段形状；schema tests 存在 root shape/invalid input/node guards/ECharts/map guard 覆盖。README 描述节点错误局部丢弃、坏 fence 保留 Markdown、部分 Mermaid 修复；测试目录覆盖 partial render、repair/fallback。**本次没穷举 schema 所有预算**，不能声称有 node-count/byte-size/action-count 的通用上限，也不能因为 README 写 strict JSON 就声称完全拒绝所有外部 URL scheme。

> **洞察**：协议校验要定义节点级与块级失败原子性，并通过 tests 保证“坏节点不毁兄弟、坏块仍可读”；内容白名单不是浏览器 sandbox。

### 2.3 Action payload 不等于业务授权或幂等调用

README/tests 描述 action payload 回到模型 event loop，无 action 控件 disabled；有离散 dispatch 和滑杆 debounce 测试。Action 是交互意图/消息事件，不能据此声称已有业务 confirmation gate、CSRF protection、idempotency key、duplicate dispatch suppression 或权限授权。

> **洞察**：模型输出的 action 应先经服务侧权限/确认/幂等处理；渲染时 disabled 只消灭 dead-click，不建立业务授权。

### 2.4 Streaming lifecycle、主题和资源错误

DOM fence/partial rendering、fallback、RAF cleanup 有测试源；不等于所有 async asset load/unmount race 都无泄漏。CSS surface chain 区分 card/table surfaces；部分 settings/test 混用 CSS 与 DOM。ECharts/Mermaid/3D static route load 失败与 JSON/schema fallback 是不同错误面，未证明资源加载错误都会退 Markdown。

> **洞察**：对每一异步资源分别定义 loading/error/unmount cleanup UI；“坏 JSON 回退”不能替代 chunk/network failure fallback。

### 2.5 安全边界

README 的约束包括白名单节点、no `eval`/script injection、密码密钥不采集、外部 style 由 trusted host config 管理；README 没有声称 iframe/CSP/origin isolation 等 sandbox。复杂 ECharts options、Mermaid、链接/媒体属性仍需逐路径检查。

> **洞察**：把“受限内容协议”写成攻击面收窄，不叫安全隔离；如果将来允许外部资源、HTML 或 host actions，需要增设明确的 origin/permission/confirmation/URL policy。

---

## 3. 产品体验（README 主张，未实测）

- `[DOC]` README 给出 add → restart → hard refresh → 检查 console marker 的排障路径；marker、panel/fence 示例和导出形式属于文档 claim。
- `[SRC-TARGET]` 固定源码/测试对 DOM fence parsing、partial stream、fallback 与 action feedback 有一定实现/覆盖；本次没有启动宿主确认浏览器中内容、键盘/可访问性或模型消息往返。
- `[OPEN]` 资源 chunk 失败、旧会话回看、跨 session 状态 fingerprint、导出 HTML 在离线/受限网络运行的实际浏览器体验。

---

## 4. 证据与边界

| 证据类型 | 当前结论 |
|---|---|
| 采用信号 | **★ 1,172 / npm 月下载 60,443**（2026-12-19 实时；2026-10-31 快照 `827★ / npm 48,798`），不代表用户数或运行质量 |
| Source pin | 同步 `0.16.0`（commit `382a4a6`，60 组件、`≤1.6 KB` 提示 + `64 KB` `SKILL.md`、`render_ui` 第二通道）；原 `0.15.0`（`e00bdcf`）复核见 `08` memo |
| README claims | `dsh-ui` protocol、action/UI behavior、token/performance estimates；是文档主张，性能数字未测 |
| Source/tests | Schema/guard, DOM fence lifecycle, feedback/debounce/theme tests were read; no target tests run |
| CI/RUN | workflow has configured current/legacy Node+DSH lanes; same-SHA run 未查询或引用成功；本轮无 install/build/test/run |
| Security | No proven iframe/CSP isolation or complete external URL scheme policy; no CSRF/idempotency/confirmation guarantee for actions |
| Resource failures | Markdown fallback applies to invalid/unsupported fence paths; it does not prove ECharts/Mermaid/3D chunk failure renders a fallback placeholder |
| Provenance | This is pinned repo source mechanism at 0.15.0, but not proven identical to the historical npm artifact sampled by the card |


---

## 5. 可迁移洞察

| 触发问题 | 可迁移洞察 | 机制依据 | 为什么有效 / 代价 | 移植时改什么 | 成立边界 | 抄错后果 |
|---|---|---|---|---|---|---|
| 模型输出需要承载富 UI，但宿主没有匹配扩展 API | 当扩展必须嵌入 assistant 文本时，可设计独特 fence + 严格 schema；若改 DOM，必须明确这不是 native renderer API，并承担 host markup/lifecycle coupling。 | `[SRC-TARGET]` pinned 0.15.0 通过 DOM fence detection；`[SRC-DSH]` rc.3 chat-node slot 是整节点替换，不是 fence parser。 | 不改宿主 registry 即能渲染内容；代价是解析/stream/MutationObserver cleanup 与 host Markdown renderer 兼容工作。 | 固定协议 version、DOM ownership、partial fences、observer cleanup 和 invalid fallback。 | 卡片所针对 npm release 未与源码 provenance 对齐；当前 source facts 只归 0.15.0 commit。 | 将 DOM hack 当官方 seam，会在宿主 Markdown DOM/streaming 改动后破碎或重复挂载。 |
| 坏内容不应毁掉可读回复 | 将验证单位细到节点，同时为整块无效内容保留原始文本/代码块退化；记录哪些 repair 是自动修复，哪些是拒绝。 | `[SRC-TARGET][TEST]` schema/root-shape/invalid-fence/partial-render/fallback/repair test files 存在；未运行，完整分支未穷举。 | 单个坏节点影响面局部、用户仍能复制原文；代价是呈现部分内容可能藏掉重要数据，需可见诊断。 | 定义 fatal vs drop-node、原文 fallback 和用户可诊断的错误 summary。 | 不能据测试文件存在声称所有异常/过深输入/资源错误都覆盖。 | 过度丢弃使关键数据静默消失；整块白屏则用户无可恢复原文。 |
| JSON UI 控件可以触发 agent action | 将无 receiver 的控件渲染为 disabled；本地筛选/排序不需要回模型则留本地。业务层另实现权限/确认/幂等。 | `[DOC][TEST]` README/API 描述 action/debounce/local interactions，测试集有 action/debounce/fence feedback；没证据证明 CSRF、idempotency、confirmation 或 auth gate。 | 避免 dead-click 和不必要模型往返；代价是分清 view event 与带副作用业务命令。 | 为 action 设权限 owner、confirmation policy、request id/dedup、rate/size limits、error feedback。 | action payload 是模型事件，不是权限已确认；本轮无 runtime dispatch。 | 将 UI action 直接当授权命令会导致重复/越权副作用。 |
| UI 资源按需加载以减小首屏 | 懒加载重渲染引擎时，为 route/network/init failure 提供局部占位/重试；与 JSON fallback 分开。 | `[SRC-TARGET]` README/source 存在 ECharts/Mermaid/3D asset loading paths/tests；未验证加载失败后是否回 markdown。 | 缩短首屏；代价是引入 chunk/route/cache 生命周期与失败态。 | 测试网络失败、缓存失效、组件卸载中断、重试以及版本不匹配。 | 流式/invalid-fence fallback 不覆盖 engine chunk failure。 | 加载失败留下空白块却没有重试，用户误认为模型没回答。 |
| 内容 UI 需要接入宿主皮肤 | 只暴露 scoped plugin tokens，并把不同 surface（card/table）单独建模，避免写宿主全局 token。 | `[SRC-TARGET]` README/token chain 与 pinned CSS/source；其 owner/selector scope 未逐声明穷尽。 | 降低主题冲突并保留不同 surface 层次；代价是建立稳定 alias contract。 | 给 tokens 做 namespace、fallback、disable/reset test 与 host theme matrix。 | 不能声称“一变量控制所有表面”或所有 theme lifecycle 已清理。 | 全局 token 覆盖会污染宿主/兄弟插件，卸载后残留样式。 |
| 内容协议被宣传为“安全 UI” | 将白名单/无 eval 称为约束层而非沙箱；需要执行不可信 HTML/JS 或强同源隔离时，改用不透明来源 iframe + CSP 架构。 | `[SRC-TARGET]` `0.16.0` `dom-fence.tsx:1310-1333` 直接 `createRoot` 挂宿主同源 DOM、无 iframe 沙箱；对照 [`22_沙箱生成界面`](./22_沙箱生成界面-dsh-visualize.md)。 | 诚实披露信任范围；同源渲染换来完整主题/可访问性/类型校验，代价是 mermaid/ECharts 绕过即同源失守。 | 绘制模型输入→renderer→外链/host action 的信任边界；高敏环境切换到 `<iframe sandbox="allow-scripts">` 路线。 | 当前 `0.16.0` 图片/音视频 URL 可外链打点，`password` 配独立 action 仍可回传模型。 | 用户将“zero eval”误读为 sandbox，暴露 host/session 数据。 |
| 60 组件的 schema 会把每轮系统提示撑爆 | 常驻系统提示只留 ≤1.6 KB 的协议规则与 MUST 约束，完整 64 KB 组件字典通过 `skills.registerProvider` 作为 bundled skill 按需加载。 | `[SRC-TARGET]` `0.16.0` `src/plugin/index.ts:131-161,252-281` + `SKILL.md`（429 行 / 64 KB）+ `tests/plugin-genui.spec.ts:141-170`。 | 普通纯文本对话不背 64 KB 上下文税；代价是复杂 UI 需多一次 skill 加载与 `validate_dsh_ui` 工具步。 | 把协议短规则与完整组件词典拆分，并为“无 skill 工具宿主”保留压缩回退段。 | 若同名用户 skill 遮蔽 bundled skill，需由 `system-prompt/assemble` 钩子检测补齐。 | 把 60 组件 schema 全塞进 system prompt → 每轮对话固定燃烧上万 token。 |

---

## 6. 已知失效边界与下一步验证

- `[OPEN]` 历史 npm artifact 对应 source 未 pin；需取得发布 provenance/tarball 内容映射后再把 `0.15.0` 实现推广到卡片原目标版本。
- `[OPEN]` 浏览器 observer 在 plugin disable/unmount/profile navigation 后是否完整 disconnect，需真实 host lifecycle test；DOM patch 不由 DSH slot registry 自动兜底。
- `[OPEN]` ECharts/Mermaid/3D static route / chunk load fail、service worker cache mismatch 的用户状态和 retry path。
- `[OPEN]` app action 重复点击、模型自动回馈、用户取消、host authorization、CSRF/URL validation 与 action dedupe/idempotency。
- `[OPEN]` LRU interaction state 的 fingerprint key 是否隔离 user/profile/session、storage corruption/eviction 语义与跨刷新恢复。
- `[OPEN]` `30+ Component Ecosystem` 与 schema preset 数量口径差异；须定义 component/preset/template 的计数单位。
- `[OPEN]` Node 22/24 CI success covers which lanes; independent host/compat scripts是否属于same commit checks需看实际run details。

## 7. 下一步验证

- [ ] 若获取准确 npm tarball provenance，在 scratch DSH rc.3 profile 对比实际 mounted module rows、profile overrides 和 hard refresh。
- [ ] 在 disposable browser profile 对 theme/composer/sidebar 分别 probe timeout、disable、effect dispose、navigation/unmount，检查 DOM/token/style/fiber/RAF 清理。
- [ ] 执行 real slot + DOM observer integration，测试 malformed/partial fence、chunk failure、重复 action、无action控件和 host gate。
- [ ] 如宣称 peer range 兼容，按 rc.1/rc.2/rc.3/0.2.2 alpha 分别核验 slot/theme APIs，不从 dev pin 外推。
