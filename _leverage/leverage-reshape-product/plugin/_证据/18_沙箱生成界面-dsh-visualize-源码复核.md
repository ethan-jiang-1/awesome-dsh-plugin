---
title: "源码复核：Nagi-ovo/dsh-visualize"
domain: reshape-product
kind: evidence
positioning: "固定复核 Nagi-ovo/dsh-visualize@6a713a7（v0.1.10）：不透明 iframe 沙箱、CSP、1817 行 lint、流式预览与三通道桥边界。"
read_when: "核对 plugin/22_沙箱生成界面-dsh-visualize.md 的沙箱隔离、CSP、流式预览风险与 postMessage 桥断言。"
status: observed
updated: 2026-12-19
---
# dsh-visualize 源码复核

> **固定快照**：本复核交叉核验自 `_digested/view_ui/inline-genui/02-dsh-visualize.md` 对固定提交 [`6a713a74795fc3043eaad86acf49ac23211ac238`](https://github.com/Nagi-ovo/dsh-visualize/commit/6a713a74795fc3043eaad86acf49ac23211ac238)（2026-11-15，`chore: release 0.1.10`，npm `@nagi-ovo/dsh-visualize@0.1.10`）的逐文件源码阅读记录。**未在本机运行 `vitest`、构建或真浏览器恶意 fragment 矩阵**，凡运行时安全表现均标明以源码与测试断言为据、无 `[RUN]`。
>
> **标记**：`[DOC]` README / manifest / 随包技能；`[SRC-TARGET]` 固定提交 `6a713a7` 源码；`[SRC-DSH]` DSH 宿主接缝；`[TEST]` 仓库 27 份 spec / 329 用例声明（存在≠本轮执行）。

## 0. 坐标与规模

| 项 | 值 | 来源 |
|---|---|---|
| 仓库 / 注册条目 | `Nagi-ovo/dsh-visualize`（`data/plugins/Nagi-ovo__dsh-visualize.yml`，`ui` 类） | `[CAT]` Sync 0009 `edb224dca` |
| 固定提交 / 版本 | `6a713a74795fc3043eaad86acf49ac23211ac238` / `@nagi-ovo/dsh-visualize@0.1.10` | `[SRC-TARGET]` `git log -1`（2026-11-15） |
| 影响力（2026-12-19 实时） | **360★**（pushed `2026-12-11`；2026-11-18 为 347★，2026-08-19 边车 180★）；npm 月下载未进实时快照（标注 `—`，非 0）；扩散 0 | `_digested/_data/health.md` / `live-2026-12-19.json` |
| 包形态与依赖 | Cordis bundle（`dsh.bundle.patch: ./cordis.patch.yml` 4 行 1 条 `insert`）+ `dsh.client.platform: "web"`；**零 runtime 依赖**，9 个 peer 全为 `@deepseek-ai/*` 与 `react` | `[DOC][SRC-TARGET]` `package.json:46-52`、`cordis.patch.yml:1-4` |
| 规模与构建体量 | `src/` 32 文件 9,521 行（`src/lint.ts` 占 1,817 行）；`tests/` 27 spec / 5,307 行 / 329 `it`；产物 `lib/client.js` 162,033 B（gzip 49,068 B）、`lib/index.js` 170,924 B（gzip 56,185 B） | `[SRC-TARGET]` `6a713a7` |

## 1. DSH 接缝与端到端链路

- **Node 半（`src/index.ts:34,75-95`）**：硬依赖仅 `inject = ['tools', 'skills', 'fs']`；`connection`/`settings`/`uiConversation`/`sessions` 一律 feature-detect 后可选降级（缺失时不注册路由、不出设置页、卡片隐藏 prompt 按钮，不拖垮启动，`src/index.ts:142-151`、`src/client/prompt-bridge.ts:146-155`）。注册 6 项：`ctx.tools.register('visualize')`、`ctx.skills.registerProvider`（`assets/visualize-skill.md` + 风格文件）、`webserver/index-inject`（注入当前 `{ style }`）、`connection.fetch.register` 风格文件路由与图片字节路由 `/api/dsh-visualize/image`、`agent/turn-stopping` + `session/event` 自修复 steer。
- **Browser 半（`src/client/index.tsx:75-111`）**：通过 `window.__ModuleLoader__.load({ id, factory })` 打包（`tsdown.config.ts:56-61`），占 4 个公开槽位：
  1. `tool.call.toolview` keyed 条目（key `visualize`，替换通用工具行）；
  2. `conversation.input.dock`（`id: visualize-stream`，order 30，流式预览）；
  3. `conversation.chat.turnTail`（order 100，回合折叠时贴卡，若 toolview 可见则去重跳过，`src/client/TurnCards.tsx:135-138`）；
  4. 设置分区（风格选择器与编辑）。
- **三态生命周期（`src/fragment.ts` / `src/storage.ts` / `src/tool.ts`）**：
  1. **参数态**：流式解析未闭合 JSON 的 `"fragment":"…` 前缀，每 150ms 节流推送常驻空壳帧（`src/client/StreamingPreview.tsx:219,313-317`）；
  2. **文件态**：落盘至 `$DSH_HOME/visualize/sessions/<会话>/<slug>-<8hex>.<style>[.page].html`（内容寻址，在工作区外，`src/storage.ts:1-9`、`src/tool.ts:251-258`），`update` 用唯一命中的 `old_str`/`new_str` 在文件态打补丁（不唯一即拒并回引原文，`src/fragment.ts:132-171`）；
  3. **meta 态**：同步投影进 `tool/result` 的持久化 meta（`kind: 'visualize'`），历史重放只读 meta 不读文件（`src/tool.ts:195-207`）。

## 2. 安全边界与残余风险（核心核验）

| 防线 | 实现位置与事实 | 边界与残余风险 |
|---|---|---|
| **不透明来源 iframe** | `<iframe sandbox="allow-scripts">`（**明确不含** `allow-same-origin`、`allow-popups`、`allow-forms`、`allow-modals`、`allow-downloads`、`allow-top-navigation`），`src/window-doc.ts:20`、`src/client/VisualizeCard.tsx:365` | 帧无法读宿主 DOM/cookie/`localStorage`；帧内 `localStorage` 抛 `SecurityError`（由父页代理存宿主 `localStorage`） |
| **帧内 CSP** | `src/shell.ts:35-48,133`：`default-src 'none'`、`connect-src blob: data:`（禁用 fetch/XHR/WS）、`frame-src/object-src/base-uri/form-action 'none'`、`script-src`/`style/img/font/media` 允许 `blob: data:` + 7 个 CDN | **CDN 允许列表构成单向外带通道**：`<img src="https://cdn…/...">` 可外带模型已写入卡片的内容与烤进文档的状态（不含宿主凭据），`connect-src` 挡不住图片打点 |
| **新标签页零脚本外壳** | `src/window-doc.ts:1-15,63,75-82`：Blob URL 带宿主同源，故外壳页零 `<script>`、零模型文本，只包一个转义后的全视口 `srcdoc` iframe | `tests/window-doc.spec.ts:24-38` 断言外壳零 `script`/`img`；但若后续维护者往外壳加脚本即同源失守 |
| **流式预览先于 lint** | `src/shell.ts:210-271`（关键 `:241,266`）在流式参数阶段即增量同步 DOM 并克隆执行已闭合 `<script>`；lint 仅在 `execute` 时跑（`src/tool.ts:246`） | **CSP + 沙箱是唯一安全边界，1,817 行 `lint.ts` 只是质量闸门**，绝不可把 lint 当安全防线 |
| **三通道 `postMessage` 桥** | `src/client/VisualizeCard.tsx:289-329,341-372`、`src/client/prompt-bridge.ts:26-32,62-109`、`src/client/card-state.ts:37,44,112`：`prompt` 需 `event.source` + token + 帧焦点 + `navigator.userActivation` + 300ms 限频 + ≤2000 字符 + **只写草稿永不代发**；`state` 限 16 KB/卡、256 KB 总量 | ① 帧发 `postMessage` 目标源为 `'*'`（`src/viz-helper.ts:250,264`），同页其他脚本可窃听；② **高度通道漏校验 `event.source`**（仅校 type+token，`VisualizeCard.tsx:346-357`），属一致性缺陷 |
| **服务端 SSRF 与路径防护** | `src/images.ts:502-514,529` 逐 DNS 解析地址判公网 + 字面量 IP + 逐跳重定向复检；`src/storage.ts:108-146,380` 拒 `..`/`~`/符号链接逃逸 | 工作区 `.dsh/visualize-style.md`（≤4096 B）拼入技能正文（`src/style-guide.ts:28-35`），构成持久化提示注入面 |

## 3. 质量闸门、熔断与测试声明

- **`src/lint.ts`（1,817 行）**：手写线性扫描器，11 条 error（VZ001–VZ011，拒绝落盘与渲染）+ 9 条 warn（VZ101+，随结果回模型）；读不准时自动降级 warn 以减少误杀（`src/lint.ts:6-12,1464-1543`）。
- **三层循环熔断**：同一 error code 连续 3 次拒载追加 STOP 指令（`src/lint-gate.ts:32,88-95`）；`update` 对旧卡既有问题降级 warn（`:127-162`）；`self-repair.ts:89,402-418` 在 `agent/turn-stopping` 上每回合最多 2 次 steer、按指纹去重且跳过 subagent。
- **`[TEST]` 声明（未本轮运行）**：`lint-adversarial.spec.ts`（~1 MB 敌意输入 ≤200ms 预算）、`shell.spec.ts:15-19`（CSP 断言）、`window-doc.spec.ts`（外壳零脚本）、`storage.spec.ts`（路径穿越/符号链接）、`images.spec.ts`（SSRF 逐跳重定向）、`prompt-bridge.spec.tsx`、`frame-state.spec.tsx`。
- **兼容债**：代码内置 6 代 DSH（0.1.1 → 0.2.2-rc.3）分支判断（`folding.ts`、`index.tsx`、`StreamingPreview.tsx`、`self-repair.ts`）；卡片文件在 `$DSH_HOME/visualize` 只增不减，不自动清理。

## 4. 核验缺口（OPEN）

1. 未在真实 Chromium 中运行恶意 fragment 矩阵实测 `fetch`/`window.open`/CDN 图片外带与 `worker-src blob:` 边界。
2. 未验证 README 提及的“桌面端新标签页打开无反应”的底层 Electron 原因。
3. 未在 `@deepseek-ai/dsh@0.3.0-rc.4` 上做隔离 `[RUN]` 挂载测试。
