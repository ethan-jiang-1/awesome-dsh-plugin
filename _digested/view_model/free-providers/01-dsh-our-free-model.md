---
kind: card
domain: model
subcategory: free-providers
repo: Ebony-Vinyl/dsh-our-free-model
commit: e1df8af96f1738c6ab17a2eba50657ea9c9fe55c
evidence: 3
status: active
asof: 2026-12-19
npm: @ebony-vinyl/dsh-our-free-model
---

# dsh-our-free-model — 全库 #1 原生仓：五车道免费/聚合模型网关与 Star 门禁生态底座

> 证据等级：★★★（源码级；`Ebony-Vinyl/dsh-our-free-model@e1df8af96f1738c6ab17a2eba50657ea9c9fe55c`，2026-12-19，v3.1.5）。
> 数据截止 `edb224dca`（2026-12-19）。星标 **99,881★ / 2,900 forks**（2026-12-19 全量星标快照实测，建仓于 `2026-09-24`，`2026-08-19` 历史边车未覆盖记 `—`）；官方发布 npm 包为带 scope 的 `@ebony-vinyl/dsh-our-free-model`（实时下载待 `live_probe.py` 补采，根 `package.json` 标 `private: true`）。

![dsh-our-free-model 一图总览](01-dsh-our-free-model.svg)

## 它替谁解决什么问题

刚装上 DeepSeek Harness、还没有付费 API Key 或不想为日常试错、多模型对照和轻量脚本消耗官方额度的个人开发者，以及手里同时有多个 AI 工具账号（TRAE、Qoder、Cline、Gemini 等）却不想反复切换客户端的重度玩家。笨办法是逐个去不同中转站注册领试用、手动把 `baseURL` 和 Key 贴进 DSH、遇 429 或额度耗尽再人工改模型，或为本机其他客户端另搭一套本地代理。

`dsh-our-free-model`（OFM）把五类算力车道（OpenCode 免密免费车道、Kilo 免费池、维护者部署的 EAC 协付网关、吸收自上游的 10 个商业账号渠道包、78 家自带 Key 聚合商）收进同一个本地插件，补齐了 `combo:<name>` 静默降级链、请求前工具输出压缩、`127.0.0.1:18899` 本地多协议转发网关与 14 页数据看板，并额外发行独立 HTTP 服务与 Tauri 桌面端。

## 适用面：谁该用、谁别用

**适合**：个人开发、学习实验与非涉密代码辅助；能接受免费渠道随时限流/停服、愿意在本地装 Bun（跑 OpenCode 免费车道）或接受用 GitHub 给仓库点 Star 换取维护者 EAC 网关访问权；想把多种免费/自有 Key 通道收成统一 `baseURL` 供本机多工具复用的用户。

**不适合**：处理商业机密、客户数据、密钥或任何隐私敏感正文的团队与生产业务——Kilo 免费池明示上游可能记录 prompt 改进服务（`src/kilo.js:8-11`），EAC 网关会把整形后的完整请求体与附件发往维护者自建服务器；不适合禁止客户端伪装/逆向接入、禁止运行插件自带 Ed25519 自更新器或外部子进程（Bun worker、Magpie 二进制）的企业安全与合规环境。

**前置条件**：Node `^22.19.0 || >=24.0.0`（`package.json:162`）；OpenCode 免费车道 POST 推理**必须本机安装 Bun**（否则启动打告警且免费车道无法推理，`index.js:227-230`）；装 npm 包**务必用带 scope 的 `@ebony-vinyl/dsh-our-free-model`**（README 明确警告 npm 上裸名 `dsh-our-free-model` 系第三方篡改打包）；使用 EAC 渠道需完成 GitHub OAuth 登录并保持对本仓库点 Star（`worker/auth-github.mjs:54,591-601,742-748`）。

## 业务价值

**能算清的**：免 Key 免费车道把“找渠道 → 注册 → 填 Key”降为装插件即见模型目录；本地转发监听 `127.0.0.1:18899`（`src/store.js:241`）把单份配置以 OpenAI Chat / Responses / Anthropic Messages 三种线协议复用到本机其他工具；`combo:` 链在 25 秒首包静默窗口内（`src/adapter.js:55`）自动切到下一候选，省去遇 429 后人工重选；仓库已长出 **8 条第三方伴生插件**直接消费其网关、余额或 `combos`。

**只是预期**（推断，无实测统计）：工具输出压缩（`src/token-saver.js`）带来的长期成本节省幅度、各免费车道与账号渠道的长期可用率与首字延迟表现、跨池接力的实际任务完成率提升——本卡未做长期在线压测，无法给出承诺数字。

## 一屏事实

| 项 | 值 |
|---|---|
| 条目 | `Ebony-Vinyl/dsh-our-free-model`（[registry](../../../data/plugins/Ebony-Vinyl__dsh-our-free-model.yml)），`model` 类 |
| 自述 | 「为 dsh 接入免费模型车道（含 DeepSeek V4.1 Flash、Kimi K3 等），无需登录、注册或填写 API Key，并提供本地 OpenAI 兼容网关、降级路由与用量看板」 |
| 星标 | **99,881★ / 2,900 forks**（2026-12-19 全量星标快照实测，星叉比 `34.4:1`；建仓 `2026-09-24`；⚠ 2026-08-19 边车未覆盖记 `—`） |
| 发布与包形态 | 根 `package.json` `private: true`（`dsh.bundle.patch` + `dsh.client` web 半身）；正式 npm 包 `@ebony-vinyl/dsh-our-free-model`，另发 Windows x64 安装包、macOS ARM64 社区 `.dmg`（Tauri）与独立服务 `packages/standalone/cli.mjs`（默认端口 `18900`） |
| 版本与许可 | `v3.1.5`；自有代码 MIT，根 `LICENSE` 同时附 GPL-3.0 与 AGPL-3.0-only 文本（历史借鉴 `opencode2api`/`free-claude-code`，另含 MIT `vendor/channel-pack` 与 `vendor/magpie`） |
| 代码规模 | 全仓 JS/TS 约 **29.7 万行**（`index.js` + `adapter/kernel.js` 3,545 + `src/` 89,567 + `vendor/channel-pack/src/` 77,243 + `packages/standalone/` 83,814 + `packages/local-hub/` 25,177 + `client/` 15,575 + `worker/` 2,593），外加 Tauri 壳与 `vendor/magpie/bin/magpie-win32-x64.exe` |
| 宿主兼容 | `engines.node: ^22.19.0 || >=24.0.0`；`peerDependencies` 覆盖 `@deepseek-ai/dsh-{commands,credentials,llm}` `0.1.2-rc.1` 至 `0.3.0-rc.1` |
| 仓库 commit | `e1df8af96f1738c6ab17a2eba50657ea9c9fe55c`（2026-12-19，`Merge pull request #1361`） |

## 它到底是什么

**源码证实，OFM 早已不是“一只免费模型插件”，而是一套以 DSH 插件为入口、包含五条异构算力车道、自有子插件市场、自更新器、本地多协议网关与独立桌面发行版的 30 万行模型网关平台。**

它的五条模型供给在源码里采取截然不同的协议与信任边界：

1. **OpenCode 免密免费车道**（`src/upstream.js`）：直连 `https://opencode.ai`（`:45`），并非官方公开开放 API，而是完整的客户端指纹模拟层——铸造符合时间相位窗口的 `ses_<反码时间戳><base62>` 会话 ID（`:102-109,190-198`）、携带 `Bearer public` 与伪装头（`:242-259`），并在每轮请求中向正文注入官方系统提示词与 13 个官方工具声明（`applyFingerprint`，`:424-462`），同时追加一句 `Do not call ...` 提示阻止模型误调诱饵工具（`:319-322`），推理出网则通过本机 Bun 子进程执行（`src/bun-fetch.js:16-38,55-71`）。
2. **Kilo 公共免费池**（`src/kilo.js`）：直连 `https://ai-gateway.kilo.ai/api/v1`（`:36`），无密钥筛选 `isFree: true` 切片，最简单但上游声明可记录 prompt。
3. **EAC 维护者协付网关**（`src/eac.js` + `src/vault.js` + `src/eac-login.js` + `worker/auth-github.mjs`）：**仓库星标暴涨至 99,881★ 的核心代码机关所在**——维护者自建反代网关隐藏真实中转密钥，客户端把网关 IP 与 HMAC 共享签名密钥切分三片经 HKDF+AES-256-GCM 密封在 `vault-data.js`/`vault-anchor.js` 中（`src/vault.js:5-18,136-168`），内嵌私有 Caddy Root CA 并钉死 SHA-256 指纹（`src/eac.js:86-135`），而服务端强制要求用户走 GitHub OAuth 登录并校验 `GET /user/starred/Ebony-Vinyl/dsh-our-free-model` 返回 `204`（`worker/auth-github.mjs:54,591-601,729-749`），每 12 小时用服务端加密保存的用户 GitHub token 复检一次，取消 Star 即拒绝推理。
4. **吸收的 10 账号渠道包**（`vendor/channel-pack/`）：基于 `iJetLi/dsh-providers-hub`（MIT）打包成单文件 `pack.js`（另附 `qoder-auth-wasm.wasm`），在独立 fiber 挂载 LobsterAI、Qoder/Qoder CN、TRAE、Cline、Loomy、Raccoon、MiniMax Code、ZCode、Gemini 十个账号渠道（`index.js:1363-1386`，刻意关闭上游自带 OpenCode 模块，并在 `src/magpie-policy.js:24-30` 硬编码排除 WorkBuddy 与华为云）。
5. **BYOK 聚合商 + 虚拟降级链**：内置 78 家提供商静态注册表（`src/providers/registry.json` + `src/providers/index.js:60-73`，过滤已暂停的 `eac_models`）及 `combo:<name>` 虚拟目录项（`src/combos.js:39-108`），把上述车道统一编排进降级/轮转策略。

## 怎么接进 DSH

- **单行 bundle patch + 裸包名绑定前端半身**：`cordis.patch.yml:5-13` 仅插一条 `id: our-free-model`、`name: 'dsh-our-free-model'`、`config.nativeCandidate: 'auto'`；`package.json:168-172` 声明 `dsh.client`（`platform: web, immediately: true, inject: []`）挂载 1.14 MB 打包前端 `client.js`。
- **极简静态 `inject` 防 headless 挂死**：`index.js:158` 只硬声明 `inject = ['llm']`——刻意不把 `webServer`/`connection`/`credentials`/`commands` 放进顶层 `inject`，全部改用嵌套 `ctx.inject(...)` 懒挂载（`index.js:1337,1363,1817`），保证无 Web 界面的 TUI/headless composition 仍能正常出模型。
- **零 `@deepseek-ai/*` 侵入（单缝隔离）**：核心适配器靠结构鸭子类型满足 `ctx.llm.registerAdapter([ROUTE_MAIN, ROUTE_REGION], adapter)`（`index.js:711`，按出口可用与地区受限分两条路由组，另有 `registerConfigurableProviders` 与 `registerModelDiscovery`，`:712-733`）；整个主包只有 `adapter/kernel.js:40-51` 一处懒导入 `@deepseek-ai/dsh-llm` 取 User-Agent。
- **Web API 与自建监听器的双层安全围栏**：设置页挂载在 `webServer` 的 `/api/our-free-model`（prefix）与 `/api/our-free-model/events`（exact SSE），均声明 `auth: 'required'`（`index.js:1817-1825`），并用 `src/trust.js:88-137` 的 `rejectionFor` 优先复用宿主 `peer`/`connection.admit`/`requestRejection`，缺失时退回回环 Host + Origin/Referer 结构围栏（放行桌面 `dsh-app://app` 中继 Referer）。独立本地转发器默认绑 `127.0.0.1:18899`（`src/store.js:241`，拒绝改绑非回环地址，`src/trust.js:31-39`），每请求常量时间校验 `ofm-...` 密钥（`src/forward.js:104-127`）；局域网中继默认关闭，开启后要求独立 `lanKey`、防自环头 `x-ofm-relay-hop` 且只放行 `RELAY_PATHS` 12 条模型路径（`src/forward.js:671-678,712-765`）。

## 关键实现

- **Star-for-Inference 网关鉴权全链路**（`worker/auth-github.mjs:54,250-253,374-393,591-601,679-683,729-749` 与 `src/eac-login.js:11-28,129-208`）：客户端生成带 `s256_` 前缀的登录 link 与内存 verifier，先通过钉住私有 CA 的 HTTPS 预注册 `x-ofm-login-challenge`（`eac-login.js:182-201`），再唤起系统浏览器走 **明文 HTTP 首跳**（因系统浏览器不信任私有 Caddy CA，`:26-27`）跳转 GitHub OAuth；网关回调换码后把用户 GitHub OAuth 令牌以 AES-256-GCM 密文存入 `users.json`（`auth-github.mjs:376-393`），调 `/user/starred/Ebony-Vinyl/dsh-our-free-model` 验 `204` 后签发 `x-ofm-user` 令牌；之后客户端携 `x-ofm-login-verifier` 轮询取回并 ACK，每轮推理同时携带 HMAC-SHA256 请求签名与 `x-ofm-user`（`src/eac.js:482-511`），服务端每 12 小时后台复检 Star，取消 Star 后次次拒答。
- **绕开 `globalThis.fetch` 篡改与私有 CA 钉扎**（`src/eac.js:86-135,362-471`）：因为其他代理类插件会劫持 `globalThis.fetch` 重序列化请求体从而破坏 `sha256(body)` 的 HMAC 签名，EAC 通道直接走原生 `node:https`（`laneFetch`），并把硬编码的 `Caddy Local Authority - 2026 ECC Root` PEM 与其 SHA-256 指纹校验（`:98,126`）拼入单请求 `ca` 选项（不污染全局 `NODE_EXTRA_CA_CERTS`）。
- **OpenCode 指纹注入与诱饵抑制**（`src/upstream.js:58,319-322,394-462` 与 `src/forward.js:18-27`）：`applyFingerprint` 对非标题请求注入官方系统提示与工具定义，遇同名客户端工具做映射重命名并在流式返回时还原（`restoreToolName`，`:465-470`）；转发器同时将 `tool_calls[].index` 从 0 重排并过滤掉指向 `read`/`shell` 诱饵的工具调用，避免下游 OpenAI 客户端出现稀疏数组或幻觉调用。
- **本机 Bun Worker 桥接**（`src/bun-fetch.js:16-38,55-71`）：把 23 行 Bun fetch 脚本内联在源码里以避开旧自更新器的文件数上限，运行时写到 `$DSH_HOME/our-free-model/run/worker.mjs`（0600，被清掉时自愈重建），经 stdin 传 JSON 请求、stdout 流式回传元数据头 + 原始响应体。
- **Combos 静默降级与 25 秒首包看门狗**（`src/combos.js:39-108,132-160` 与 `src/adapter.js:55,80-93`）：支持 `fallback` / `round-robin` / `smart` / `usage` / `pace` 五种策略与环路检测；在首条有效内容到达前设 25 秒静默看门狗（`nextOrSilence`），遇上游只发 keepalive 不出字自动推进下一候选，一旦吐出正文后放开超时避免误杀长思考模型。
- **Ed25519 签名自更新 + 子插件 Worker 沙箱**：`src/updater.js:58-96,122-133` 内置 `PINNED_MANIFEST_PUBLIC_KEY`，经 GitHub Releases / jsDelivr / `gh-proxy.com` 拉清单验签后执行“暂存→校验→备份→原子替换→热重载”（包管理器托管模式 `distribution: 'managed'` 下自动静默让权，`index.js:181-184`）；`src/extensions.js:1-39` 面向签名索引 `Ebony-Vinyl/ofm-extensions`，在 `worker_threads` + `vm.SourceTextModule` 中只注入合成模块 `ofm:sdk` 并校验声明域名白名单。
- **工具输出压缩（Token Saver）**：`src/token-saver.js:1-40` 在出网前重写超 500 字节的 `tool_result`（借鉴 RTK 过滤器裁剪 `git diff`/目录树噪音），并可选转发给本机 `http://localhost:8787` 的 `headroom` 代理（默认关闭）。

## 为什么它突出

- **全库原生星标断层第一（含机制归因）**：`99,881★ / 2,900 forks`（2026-12-19 全量实测），在全库 15,652 个已采样唯一仓库中位列原生第 1、总榜第 2；但源码证实其 **34.4:1 的极高星叉比与 EAC 网关的 GitHub OAuth + 12 小时 Star 复检门禁直接相关**（`worker/auth-github.mjs:54,591-601,742-748`），这是全库首次经源码确证的“Star-for-Inference”增长飞轮，读数时不可与自然口碑星标直接混算。
- **真实伴生生态已形成**：在 `edb224dca`（16,390 条）中，已有 **8 个第三方插件**围绕 OFM 构建——侧栏/输入框余额栏（`Shen-18/dsh-ofm-balance`、`zengxiangpeng123/dsh-our-free-model-balance-zxp`、`zhang-astronaut/dsh-ofm-credit-dock`）、写回 OFM `combos` 的额度接力链（`puppy-bai/dsh-quota-takeover`）、桥接与目录分组器（`tasuma-qwq/baifanyu-ofm-bridge`、`youyaemmm-pixel/dsh-custom-lists`、`DeepseekDays/dsh-ofm-model-manager`）及直接把商品分析默认接到 OFM 免费网关的业务插件（`Fouxiuan/dsh-free-xianyu`）。
- **工程细节密度罕见**：单缝隔离 `@deepseek-ai/*`、私有 CA 钉扎 + 原生 `node:https` 抗 `globalThis.fetch` 劫持、25 秒首包静默看门狗、Ed25519 验签自更新与双层回环信任围栏均具备源码级复用价值；同类横向脉络见 [free-providers/README.md](README.md)。

## 代价与边界

- **ToS 与稳定性高度脆弱**：OpenCode 免费车道本质是客户端指纹模拟（注入官方 prompt、13 工具 schema 与伪造 `ses_` 会话号），任何上游风控升级都会引发大面积 403/429，需要跟进重写 `o2a` 资产；吸收的 10 个商业账号渠道（含 `qoder-auth-wasm.wasm` 与 ZCode 4.0 客户端协议）同样承担上游封号与接口漂移风险。
- **隐私与信任面极宽**：EAC 协付通道将完整对话正文、上下文与附件发往维护者掌控的 IP 网关，且服务端在 `users.json` 中持有用户可长期续期的 GitHub OAuth 令牌密文（用于每 12 小时复检 Star）；Kilo 免费池上游声明可能留存训练/改进；README 自身也披露 #947 中 EAC 运营方的留存与删除政策尚未闭合。
- **自更新与多进程供给链风险**：内置 Ed25519 验签挡住了 CDN/镜像投毒，但持有发布私钥的维护者可绕开 npm/DSH 市场直接向自管安装推送任意代码热重载（`src/updater.js:83-94`）；同时运行时还会自动在数据目录释放 `worker.mjs` 并拉起本机 Bun，或在启用工作台时拉起 `vendor/magpie/bin/magpie-win32-x64.exe`。
- **npm 撞名/篡改陷阱**：官方作用域包为 `@ebony-vinyl/dsh-our-free-model`，npm 上裸名 `dsh-our-free-model` 被仓库明确点名为遭改动的第三方打包（`README.md:146`），装错即丢失签名清单且存在未知代码注入风险。
- **混合许可证合规成本**：根包虽标 MIT，但根 `LICENSE` 与 `LICENSES/README.md` 记载其历史与组件横跨 GPL-3.0（`opencode2api`）、AGPL-3.0-only（`free-claude-code`）及 Apache-2.0 / BUSL-1.1（`rtk`），二次商用再分发需逐项核对对应版本源码边界。
- **体积与复杂度**：全仓近 30 万行、前端单包 `client.js` 1.14 MB，兼顾 DSH 插件/独立服务/Tauri 桌面三套形态，定位故障涉及跨多层代理（DSH → OFM adapter → Bun/egress/channel-pack → 上游）。

## 可信度与复现

**读了**：`package.json`、`cordis.patch.yml`、`README.md`、`LICENSES/README.md`、`adapter/kernel.js`、`index.js`（入口、inject、registerAdapter、channel-pack 挂载、webServer 路由）、`worker/auth-github.mjs`（前 800 行全套 OAuth + Star 复检门禁）、`src/eac-login.js` 全文、`src/eac.js` 全文、`src/vault.js` 全文、`src/upstream.js` 全文、`src/kilo.js` 全文、`src/trust.js` 全文、`src/bun-fetch.js`（前 160 行）、`src/updater.js`（前 180 行）、`src/forward.js`（头部 + `RELAY_PATHS` + `startLanRelay`）、`src/combos.js`（前 160 行）、`src/adapter.js`（前 120 行）、`src/providers/index.js`（前 120 行）与 `registry.json` 计数、`src/eac-compat.js`（前 80 行）、`src/magpie-policy.js`（前 40 行）、`src/extensions.js`（前 40 行）、`src/token-saver.js`（前 40 行）、`vendor/channel-pack/NOTICE.md` 及 `src/index.ts`（前 120 行）。
**没读**：1.14 MB 打包后的 `client.js` 与 `client/` 源码、`packages/desktop/` Tauri Rust 源码、`packages/standalone/` 与 `packages/local-hub/` 全文、`vendor/channel-pack/src/` 160 个 TS 实现与 `qoder-auth-wasm.wasm` 逆向、`src/o2a.js` 完整提示词载荷、`worker/gateway-node.mjs` 全文。

```bash
git clone --depth 1 https://github.com/Ebony-Vinyl/dsh-our-free-model.git && cd dsh-our-free-model
git rev-parse HEAD                                        # e1df8af96f1738c6ab17a2eba50657ea9c9fe55c
grep -n "DEFAULT_STAR_REPO\|user/starred" worker/auth-github.mjs
grep -n "UPSTREAM_BASE\|applyFingerprint" src/upstream.js
grep -n "registerAdapter\|PINNED_MANIFEST_PUBLIC_KEY" index.js src/updater.js
```

## 待验证

- `@ebony-vinyl/dsh-our-free-model` 的 npm 月下载量与最新版本号（待 `live_probe.py` 实采，确认是否与 GitHub 3.1.5 同步）。
- 维护者托管的 EAC 网关实机可达性、配额策略、请求正文留存周期与删除机制（仓库 README 称 #947 仍待运营方闭合）。
- `vendor/channel-pack/qoder-auth-wasm.wasm` 的编译可复现性与真实网络/加密行为。
- 8 条第三方 OFM 伴生插件具体依赖 OFM 的哪些内部文件/HTTP 端点（如 `/api/our-free-model/*` 或 `combos` 存储格式），以及 OFM 升级时的兼容契约稳定性。
- `src/extensions.js` 在 `Ebony-Vinyl/ofm-extensions` 市场上的实际在架扩展数与静态扫描拦截规则完整度。
