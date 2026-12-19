---
title: "口袋真宿主 · dsh-Go"
domain: reshape-product
kind: sample
positioning: "`ccch1mneyyy/dsh-Go@3b9fbbbb`（off-registry）：Android 单 APK 捆绑真 DSH（266 补丁）+ 外置 Kotlin SafetyGate + Noise_IK 双远控。"
takeaway: "手机控屏安全门必须放在 LLM 与容器之外（Kotlin SafetyGate 硬拒自身与 29 金融 App 且忙时禁放宽）；但 266 份上游补丁债极重，且安卓端存在关不掉的匿名 DAU 心跳。"
read_when: "要做移动端本地真宿主或跨端加密远控产品；或要设计防提示注入的手机操作硬安全门。"
status: observed
updated: 2026-12-19
---
# 口袋真宿主 · dsh-Go:把完整 DSH 运行时与原生安全门塞进单 APK

> **研究范围**：固定提交 `ccch1mneyyy/dsh-Go@3b9fbbbb`（`v1.4.1`，2026-11-27），交叉核验自 `_digested/view_personal_agent/cross-device-agents/02-dsh-go.md`；详见[`09 源码复核`](./_证据/09_口袋真宿主-dsh-go-源码复核.md)。核心运行时打包、Kotlin `SafetyGate`、`Noise_IK`/SSH 远控、桥接路由与遥测源码已核，未在真机运行或编译 266 份补丁（无 `[RUN]`）。
> **类**:`1` 壳与工作台 · **层**:1（打 266 补丁的运行时打包）+ 2（Flutter 三端移动表层）+ 5（外置原生安全门与默认值）+ 6（本地/纯远控双路径首启）+ 7（233 MB APK + 25.5 MB `.dshdelta` 差分更新 + 2 次失败 Safe Mode） · **★ 64,939**（2026-12-19 实时，全生态现象级体量；**满足 shell 门槛 ★ ≥ 100**） · **注册状态：`off-registry`**（未收录于 `data/plugins/` Sync 0009 16,390 条）
> **一句话**：它突破了“移动端只能做远程遥控器”的默认假设——在一部免 Root 免 Termux 的 Android 手机上用单 APK 装进 Ubuntu 24.04 + Node 24 + pnpm + 266 份补丁适配的真 DSH，同时允许免装 1 GB 本地运行时直接经 `Noise_IK` / SSH 端到端加密遥控电脑。
> **借鉴价值**：**① 手机操控安全门必须放在 LLM 与 Linux 容器之外——Kotlin `SafetyGate` 硬拒自身包（防自点确认）与 29 款金融 App，且在任务执行期间禁止放宽任何规则；② 移动端重运行时交付必须配套 2 次失败自动 Safe Mode 与 `.dshdelta` 增量差分更新；③ 远控面同时提供零本地包入口，并实现 `Noise_IK_25519_ChaChaPoly_SHA256` + 指纹锁死 + 单调 nonce；④ 它的反面边界同样硬核：266 份 SHA-256 精确钉死 `@deepseek-ai/dsh@0.2.2-rc.1` 的补丁债极重，且源码证实安卓端关闭统计开关后仍持续向 `go.dshtui.com` 发送 v4 匿名 DAU 心跳。**

> **样本档案**
> **repo**:[`ccch1mneyyy/dsh-Go`](https://github.com/ccch1mneyyy/dsh-Go)（同作者另一卡为 [`14_终端即产品-dsh-TUI`](./14_终端即产品-dsh-TUI.md)） · **许可**:主体 **`AGPL-3.0`**（`sdk/`/`dsh-go-bridge`/`dsh_remote` 为 MIT；品牌与吉祥物资产全权保留，`ASSETS.md`）
> **目录条目**:**`off-registry`（注册表外）**——Sync 0009 `data/plugins/` 16,390 条中未收录，再次印证“按插件目录普查会系统性漏掉最高声量的宿主级产品”
> **装法**:Android 从 GitHub Releases 侧载 233.4 MB 签名 APK（`v1.3.0` 单版实测 98,436 下载，非 Google Play）；iOS `.ipa` / 鸿蒙 `.hap` 仅未签名包需自签且能力残缺
> **证据链**：固定提交 `3b9fbbbb` 的运行时打包、266 补丁、`SafetyGate`、`Noise_IK` 与不可关 DAU 源码核验见[`09 源码复核`](./_证据/09_口袋真宿主-dsh-go-源码复核.md)。纯插件远程通道对照见 [`61_多端与远程-dsh-mobile`](../plugin/61_多端与远程-dsh-mobile.md)。

---

## 它想干什么 · 为什么值得借鉴

**意图。** 让 Android 手机不再只是“家里电脑的远程浏览器”，而是一台**自带完整 DSH 插件生态、能装真 npm 插件、能跑 Python/Node 脚本、能控手机 App，又能随时加密遥控家里电脑**的随身个人 Agent 主机。同时通过 MIT 协议的 `sdk/plugin-kit` 与 `dsh-go-bridge` 给插件作者留出原生 Flutter 卡片接口（如 `21_生成式界面-dsh-genui` 已接入其原生桥）。它也明确区分边界：“手机本地跑”指的是引擎、工具、技能与插件，模型推理仍走远程 API。

**意义。** 它把 `shell/` 的边界推到了桌面之外的**移动端真宿主**，也是全生态最高星标（`64,939★`）却完全处于 `data/plugins/` 注册表之外（`off-registry`）的样本。更核心的机制突破在于**外置安全门**：以往讨论 Agent 安全常停留在提示词或同进程钩子，但手机控屏面临屏幕文本提示注入——一旦审批在 LLM 或同一 Linux 容器里，恶意网页就能诱导 Agent 自点“允许”或刷银行 App。`dsh-Go` 把 `SafetyGate` 写进原生的 Kotlin 层，硬拒绝自身 App、29 款金融/支付/券商 App、密码/OTP 框与系统权限页，且任务忙时锁死放宽。

**用户价值。** 装之前，移动端方案要么断网/关电脑就废（纯远控），要么丢失全部 DSH 插件与本地工具生态（纯聊天套壳）；装之后，侧载单个 APK 即可在本地免 Root 跑完整 DSH 与 `pnpm`，也能跳过 1 GB 本地运行时直接用 `Noise_IK`/SSH 遥控电脑，2 次启动失败自动退回无三方插件的 Safe Mode。代价同样具体且必须摆在明处：① 仅 Android 具备完整体验（需 ~1 GB 解压空间与电池白名单），iOS/鸿蒙未签名且缺真 Linux 或控屏；② 源码实锤安卓端**即便关闭匿名统计开关，仍会向 `go.dshtui.com` 发送 v4 匿名 DAU 心跳**，外加默认 ML Kit OCR 带 Google SDK 遥测；③ 266 份补丁重度绑定 `0.2.2-rc.1`，且 `AGPL-3.0` + 闭源品牌资产限制商业二次分发。

**表达（界面与交互）。** Flutter 统一承载本地引擎与远程主机两类连接（共享 `DshClient`），首次使用可先选“纯远控”免去 1 GB 本地解压；未适配移动端原生卡片的普通 DSH 插件自动回退内嵌 Web 视图；语音侧内置 ONNX + Silero VAD；分享链接默认客户端 `AES-256-GCM(gzip)` 加密且密钥仅挂 URL `#k=` 片段；增量更新通过 25.5 MB `.dshdelta` 避开每次重下 233 MB 全量包。

## 0. 一页速览(想抄的人只看这 20 行)

| 问题 | 它的答案 | 支撑 |
|---|---|---|
| 本地跑的是真 DSH 吗 | **是**：Android 单 APK 捆绑 Ubuntu 24.04.5 + Node 24.22.1 + pnpm 11.28.5 + Python 3.12.15 + 经 **266 份 `.diff`（23,488 行）** 适配的 `@deepseek-ai/dsh@0.2.2-rc.1`，逐文件锁 `before`/`after` SHA-256 | `[SRC-TARGET]` `runtime/build-runtime.sh:12-91`、`runtime/patches/{series,pins.json}` |
| 本地启动怎么兼顾性能与救援 | `DshProcess.kt` 支持 PRoot（默认兼 Safe Mode）/ Direct glibc（含 `L2sMigration`）/ `tawcroot`（实验提速约 3 倍）；注自定义 `NODE_OPTIONS` DNS 修 PRoot AAAA 缺陷；**2 次失败自动进无三方插件 Safe Mode** | `[SRC-TARGET]` `app/android/.../runtime/DshProcess.kt:21-288` |
| 怎么防止手机控屏被提示注入刷钱 | 原生 Kotlin `SafetyGate` 跑在 LLM 与 PRoot 之外：硬拒自身包（`OWN_PACKAGE`）+ **29 款银行/支付/券商 App** + 系统设置/密码/OTP 框；微信每写必问；**任务运行期禁放宽任何规则**（`lifts() && busy()`）；`android_shell` 独立逐条确认 | `[SRC-TARGET]` `app/android/.../phone/SafetyGate.kt:8-350`（`:44-70,140-173`） |
| 本地路由安全怎么做 | `route-guard.diff` 强制除精确 `/connect` 与 `/oauth/callback` 外全部命名 HTTP/WS 路由过 `connection.requestRejection`，未就绪 503 fail-closed；对未打补丁远端另做 monkey-patch 兜底 | `[SRC-TARGET]` `runtime/patches/route-guard.diff:42-67`、`dsh-go-bridge/lib/index.js:180-239` |
| 不装 1 GB 本地包能用吗 | **能**：双模远控免本地运行时——SSH（vendored `dartssh2` + TOFU 指纹 + 伪装 `Host: 127.0.0.1:<port>`）与 `ds-harness-remote`（**`Noise_IK_25519_ChaChaPoly_SHA256`** + 12 位指纹 `RelayTrust.keyChanged` fail-closed + 严格递增 nonce） | `[SRC-TARGET]` `packages/dsh_remote/lib/src/{crypto/noise_ik.dart,channel/secure_channel.dart}`、`ssh_link.dart` |
| 分享链接安全怎么做 | 客户端 `AES-256-GCM(gzip)`（20 MB 上限、64 MB gzip 炸弹限），32 字节密钥仅放 URL `#k=` 片段服务端不可见 | `[SRC-TARGET]` `app/lib/share_hosted/hosted_crypto.dart:1-54` |
| 插件怎么适配手机原生 UI | 手机自带真 `pnpm` 装标准包（带 `approvedBuilds` 确认）；未适配走内嵌 Web 视图，实现 `ctx.inject(['dshGo'])` + MIT `sdk/plugin-kit` 渲染原生 Flutter 卡片 | `[SRC-TARGET]` `dsh-go-bridge`、`sdk/plugin-kit` |
| 源码实锤的隐私边界 | **`UsageStatsState.enabled` 默认 `true`**；即便在安卓端关掉“发送匿名使用统计”，`observesDaily` 仍为 `true`，v4 日账本继续向 `go.dshtui.com/api/usage/v1` 发匿名日活 ping；另默认 ML Kit OCR 带 Google SDK 遥测 | `[SRC-TARGET]` `app/lib/usage/usage_stats.dart:4-6,129-154`、`usage_net.dart:21`；`[DOC]` `11-faq.md:115` |
| 许可与跨平台边界 | 主体 `AGPL-3.0` + 品牌吉祥物全权保留；仅 Android 完整可用，iOS/鸿蒙未签名且缺真 Linux 或控屏；DSH Remote 不支持远程装插件或 DS Bot | `[DOC]` `ASSETS.md:1-25`、`README.md` |

---

## 1. 它在产品里的位置

在 [`61_多端与远程-dsh-mobile`](../plugin/61_多端与远程-dsh-mobile.md)（插件侧：把手机当配对远程屏，宿主仍在电脑）与 [`11_桌面应用-dsh-desktop`](./11_桌面应用-dsh-desktop.md)（桌面端自带运行时）之后，`dsh-Go` 占领了**移动端本地真宿主 + 加密双模远控**这一空白层：

```text
Flutter 三端外壳（50.8 万行 Dart / 语音 VAD / 原生插件卡片）
  ├─ 本地真宿主（Android）：PRoot / Direct glibc / tawcroot → Ubuntu 24.04 + Node 24 + pnpm + 真 DSH 0.2.2-rc.1（266 补丁）
  │    ├─ dsh-go-bridge（/dsh-go/v1/* + 路由守卫）+ 2 次失败进 Safe Mode
  │    └─ phone MCP → relay.cjs → 抽象 Unix Socket → Kotlin McpServer + 外置 SafetyGate
  └─ 加密远控电脑（免装 1 GB 本地包）：
       ├─ SSH（TOFU 指纹锁死 → 隧道连 127.0.0.1 dsh web）
       └─ DSH Remote（Noise_IK_25519_ChaChaPoly_SHA256 E2EE over WebRTC / Relay）
```

---

## 2. 机制(可照抄的部分)

### 2.1 外置原生 `SafetyGate`：防屏幕提示注入的六条硬规矩

如果把安全判断放进 LLM 系统提示或与 Agent 同进程，恶意界面文本就能注入指令。`SafetyGate.kt` 把裁决迁出 PRoot，落在原生 Kotlin 层，直接给出六条可照抄的移动 Agent 安全基线：
1. **禁点自身（`OWN_PACKAGE`）**：防止 Agent 点击自己弹出的权限批准按钮；
2. **高敏行业硬黑名单（`DEFAULT_DENY`）**：29 款银行/支付/券商 App 读写全禁，即便用户把模式调成 `ALWAYS`（免确认）亦不可绕过；
3. **高敏界面元素禁写**：系统设置/权限页、密码/OTP/支付输入框一律禁写；
4. **高频社交写操作逐次确认**：微信每次写入操作强制人工确认；
5. **忙时锁死规则放宽（`lifts() && busy()`）**：任何手机任务执行期间禁止放宽安全策略，防诱导中途提权；
6. **Shell 独立授权**：`android_shell` 逐条确认，不继承通用免确认开关。

### 2.2 把重运行时做成“可自救、可增量更新”的移动产品

- **2 次启动失败自动进 Safe Mode**：手机端无法让用户敲 CLI 排错，本地运行时连续两次启动失败即切回 PRoot + 零三方插件救援态；
- **`.dshdelta` 增量差分更新**：将 233 MB 全量 APK 更新压到 25.5 MB 差分包，否则移动网络下高频迭代不可持续；
- **双通道降级体验**：不强迫只想远控电脑的用户解压 1 GB Linux rootfs，本地与远控共享同一 `DshClient` 抽象。

### 2.3 真端到端加密远控与分享

- 远控不只靠 HTTPS/中继信任：`Noise_IK_25519_ChaChaPoly_SHA256` + 12 位主机指纹固定（密钥变更即 `RelayTrust.keyChanged` fail-closed）+ 严格递增 nonce 防重放；
- 云端分享采用客户端 `AES-256-GCM(gzip)` + gzip 炸弹 64 MB 限额，密钥仅留 URL `#k=` 片段（浏览器不发往服务端）。

---

## 3. 体验

- **安装与启动**：Android 侧载 APK，本地模式首次解压约 1 GB 运行时并需配 OEM 后台电池白名单；纯远控模式跳过解压直接扫码/配对电脑。
- **插件生态衔接**：手机本地直接跑 `pnpm` 装常规 DSH 插件（经 `approvedBuilds` 确认构建脚本）；老插件开内嵌 WebView，适配了 `sdk/plugin-kit` 的插件原生渲染。
- **诚实代价**：安卓不可关闭的 v4 DAU 心跳虽然写进了 FAQ，但在 UI 上“关闭发送匿名使用统计”仍会继续发 ping，对隐私敏感用户属于高摩擦项。

---

## 4. 证据与边界

| 口径 | 值 / 说明 |
|---|---|
| ★ / 下载（2026-12-19 实时） | **64,939★**（pushed `2026-12-19`；2026-11-27 33,066★ / 1,599 forks）；APK 下载 `v1.1.0` 93,334、`v1.2.0` 77,115、`v1.3.0` 98,436 |
| 注册表状态 | **`off-registry`**（Sync 0009 `edb224dca` 16,390 条中未收录） |
| 固定版本与体量 | `3b9fbbbb`（`v1.4.1`）；50.8 万行 Dart + 2,638 测试套件 + 7.37 万 Kotlin + 266 份 `.diff`（23,488 行），无真机 `[RUN]` |
| **已知边界** | ① 266 补丁精确钉死 `@deepseek-ai/dsh@0.2.2-rc.1`，向 `0.3.0-rc.4` 跟进成本极高；② 安卓关闭统计开关仍发 v4 匿名 DAU ping + Google ML Kit 遥测；③ iOS/鸿蒙未签名且缺失真 Linux/控屏；④ `AGPL-3.0` + 品牌资产闭源 |

---

## 5. 可迁移洞察

| 触发问题 | 可迁移洞察 | 机制依据 | 为什么有效 / 代价 | 移植时改什么 | 成立边界 | 抄错后果 |
|---|---|---|---|---|---|---|
| 手机/桌面操控 Agent 面临屏幕提示注入 | 把安全裁决放到 LLM 与执行容器之外的原生宿主层，硬拒绝自身 App 与金融/权限页，并在任务运行期禁止放宽规则。 | `[SRC-TARGET]` `3b9fbbbb` `SafetyGate.kt:8-350`（`OWN_PACKAGE`、29 金融 App `DEFAULT_DENY`、`lifts() && busy()` 拒放宽）。 | 即使模型完全被屏幕文本劫持也无法自点授权或操作网银；代价是维护各平台包名/控件识别表。 | 按目标 OS（Android/iOS/桌面）列出自身包名、高敏 App 与系统权限窗口黑名单，并将 shell 独立出免确认策略。 | 仅防已知高敏应用与自身界面；新型未收录支付 App 仍依赖通用密码框/逐次确认；未真机 `[RUN]`。 | 把安全门写在 LLM prompt 或容器内 → 恶意页面一句话诱导代理自点“允许”。 |
| 移动端内嵌完整运行时体积大且易装坏 | 为重运行时配“2 次启动失败自动进零三方插件 Safe Mode”与增量差分包，同时让纯远控模式免下载本地运行时。 | `[SRC-TARGET]` `DshProcess.kt:21-288`、`v1.4.1` 25.5 MB `.dshdelta`、共享 `DshClient` 双模入口。 | 降低首次体验门槛与手机端变砖概率；代价是维护双套连接与差分构建流水线。 | 设定连续失败计数阈值、救援模式清理范围与差分包完整性校验。 | 实验性 `Direct glibc`/`tawcroot` 跨国产 ROM 兼容性未实测。 | 无自动救援 → 手机装坏一个插件就彻底起不来，用户只能清数据重装。 |
| 跨网遥控本地 DSH 易遭中继窃听或重放 | 远控链路实现端到端加密（如 `Noise_IK`）+ 固定主机指纹（变更 fail-closed）+ 严格递增 nonce；分享链接用客户端 `AES-256-GCM` 且密钥只放 URL `#k=`。 | `[SRC-TARGET]` `noise_ik.dart`、`secure_channel.dart`、`hosted_crypto.dart:1-54`。 | 中继与分享服务端均看不到明文与密钥，挡住中间人与重放；代价是密码学状态机与配对交互复杂。 | 接入已审计密码学库，为压缩解压设置严格字节上限（如 64 MB 防 gzip 炸弹）。 | DSH Remote 模式下仅支持图片附件、不支持远程装插件；`share-worker` 服务端日志策略未审计。 | 只用中继 TLS + 裸 token → 中继服务器被攻破或日志泄露即暴露全部会话。 |
| 对上游运行时打海量源码补丁跟进困难 | 用 `before`/`after` SHA-256 精确锁定补丁清单，但将补丁数量视为硬债务指标——一旦破百即面临大版本 rebase 锁死风险。 | `[SRC-TARGET]` `runtime/build-runtime.sh:12-91`、`runtime/patches/{series,pins.json}`（266 份 `.diff` / 23,488 行锁 `0.2.2-rc.1`）。 | 构建确定可复现、避免静默打歪；代价是每升一次上游 RC 都是重度 rebase 工程。 | 优先通过上游公开接缝或外置 bridge 解决，而非直接改上游包内部实现。 | 宿主从 `0.2.2-rc.1` 演进至 `0.3.0-rc.4` 时，266 份补丁几乎必然大面积冲突。 | 无 SHA-256 锁直接模糊 patch → 静默引入运行时错乱；补丁无节制膨胀 → 被永久锁死在旧宿主版本。 |
| 移动端遥测开关与实际发包不一致伤害信任 | 隐私开关必须做到“关即零发包”或在开关旁显式披露不可关闭的必要心跳，避免“关了统计却仍向服务器发 DAU ping”。 | `[SRC-TARGET]` `usage_stats.dart:4-6,129-154`（关闭后安卓 `observesDaily` 仍为 `true` 发往 `go.dshtui.com`）；`11-faq.md:115`。 | 透明一致换取高敏用户信任；代价是关闭统计后失去精确 DAU 计数。 | 审计全部遥测与第三方 SDK（如 OCR）的网络出站，在单一隐私中心诚实列明。 | 适用于所有面向个人数据/企业合规的宿主产品。 | 开关文案说“关闭统计”但代码仍持续上报 → 被源码审计曝光后引发严重信任危机。 |

## 6. 失效条件与降级

| 触发 | 行为 |
|---|---|
| 本地 DSH 运行时连续 2 次启动失败 | 自动回退 PRoot + 无三方插件 Safe Mode |
| PRoot glibc AAAA DNS 拒答 | 通过自定义 `NODE_OPTIONS` DNS 解析修补 |
| 远控主机密钥指纹变化 | `Noise_IK` 触发 `RelayTrust.keyChanged` fail-closed 断连；SSH 触发 TOFU 拒连 |
| 非适配插件安装在手机端 | 自动回落内嵌 Web 视图渲染 |
| 分享链接解压超 64 MB / 原文超 20 MB | 客户端解密前/中直接拒绝，防 gzip 炸弹 |
| iOS / 鸿蒙端运行 | 退化为未签名自签安装，缺失真 Linux 本地引擎或系统级控屏 |

## 7. 开放问题

- [ ] `[OPEN]` 266 份补丁从 `@deepseek-ai/dsh@0.2.2-rc.1` 迁移至 `0.3.0-rc.4` 的实际冲突面与可上游化比例尚未评估。
- [ ] `[OPEN]` `Direct glibc` 与 `tawcroot` 在主流国产 Android 14/15 ROM 上的稳定性与 `L2sMigration` 失败回退尚未实机验证。
- [ ] `[OPEN]` `services/share-worker/` 的服务端日志保留与 `dshfind` 索引签名校验机制尚未审计。
- [ ] `[OPEN]` 在插件注册表（16,390 条）外诞生 64,939★ 的移动端真宿主，生态是否需要官方统一的“移动/桌面宿主清单”而非继续只统计插件目录？
