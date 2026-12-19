---
title: "源码复核：ccch1mneyyy/dsh-Go（口袋真宿主）"
domain: reshape-product
kind: evidence
positioning: "固定复核 ccch1mneyyy/dsh-Go@3b9fbbbb：Android 单 APK 捆绑真 DSH（266 补丁）、Kotlin SafetyGate、Noise_IK 双远控与不可关 DAU 遥测。"
read_when: "核对 shell/17_口袋真宿主-dsh-go.md 的本地运行时打包、原生安全门、双远控加密、补丁债与隐私遥测断言。"
status: observed
updated: 2026-12-19
---
# ccch1mneyyy/dsh-Go 源码复核

> **固定快照**：本复核交叉核验自 `_digested/view_personal_agent/cross-device-agents/02-dsh-go.md` 对固定提交 [`3b9fbbbb5953ad1afc383ddec16bd63bc02c3442`](https://github.com/ccch1mneyyy/dsh-Go/commit/3b9fbbbb5953ad1afc383ddec16bd63bc02c3442)（2026-11-27 +0800，`v1.4.1`）的逐文件源码审计记录，并结合 `2026-12-19` 实时星标快照（**64,939★**，`live-2026-12-19.json`）。**未在真机运行或编译 266 份补丁**（无 `[RUN]`）。
>
> **注册表状态**：**`off-registry`（注册表外）**——未收录于 `awesome-dsh-plugin` `data/plugins/`（Sync 0009 `edb224dca` 16,390 条），系独立移动端真宿主应用（同作者 `dsh-TUI` 在册内）。
>
> **标记**：`[DOC]` README / SECURITY / ASSETS / FAQ；`[SRC-TARGET]` 固定提交 `3b9fbbbb` 源码；`[TEST]` 仓库 2,638 套件 / 35.8 万行测试声明（未本轮执行）。

## 0. 坐标与体量

| 项 | 值 | 来源 |
|---|---|---|
| 仓库 / 注册状态 | `ccch1mneyyy/dsh-Go`（**`off-registry`**，独立三端移动宿主） | `[CAT]` Sync 0009 核对 |
| 固定提交 / 版本 | `3b9fbbbb5953ad1afc383ddec16bd63bc02c3442`（2026-11-27，`v1.4.1`） | `[SRC-TARGET]` 审计锚点 |
| 影响力（2026-12-19 实时） | **64,939★**（pushed `2026-12-19`；2026-11-27 为 33,066★ / 1,599 forks）；GitHub Releases 实测 APK 下载 `v1.1.0` 93,334、`v1.2.0` 77,115、`v1.3.0` 98,436；`v1.4.1` 含 25.5 MB `.dshdelta` 差分更新 | `_digested/_data/health.md` / `02-dsh-go.md` |
| 交付产物与许可 | Android 签名 APK（233.4 MB，解压 ~1 GB）+ 未签名 iOS IPA（129.7 MB）/ 鸿蒙 HAP（125.3 MB）；主体 **`AGPL-3.0`**，`sdk/`/`dsh-go-bridge`/`dsh_remote` 为 MIT，品牌与吉祥物资产全权保留（`ASSETS.md:1-25`） | `[DOC][SRC-TARGET]` |
| 代码与补丁规模 | `app/lib` 50.8 万行 Dart、`app/test` 2,638 套件 35.8 万行、`android` 7.37 万行 Kotlin、`dsh_client` 8.9 万、`dsh_tavern` 25 万 + **266 份 `.diff` 补丁（23,488 行）** | `[SRC-TARGET]` `3b9fbbbb` |
| 宿主钉版 | 精确 SHA-256 锁定 `@deepseek-ai/dsh@0.2.2-rc.1` + Ubuntu 24.04.5 + Node 24.22.1 + pnpm 11.28.5 + Python 3.12.15 | `[SRC-TARGET]` `runtime/build-runtime.sh:12-91`、`runtime/patches/pins.json` |

## 1. 口袋真宿主装配：单 APK 捆绑完整 DSH + 266 份上游补丁

- **运行时构建与精确补丁锁（`runtime/build-runtime.sh:12-91`、`runtime/patches/{series,pins.json}`）**：将 Ubuntu 24.04.5 rootfs + Node 24.22.1 + pnpm 11.28.5 + Python 3.12.15 + `@deepseek-ai/dsh@0.2.2-rc.1` 打入单 APK，对 266 份 `.diff`（23,488 行）逐文件核验 `before`/`after` SHA-256。
- **全局回环路由守卫补丁（`runtime/patches/route-guard.diff:42-67`、`dsh-go-bridge/lib/index.js:180-239`）**：强制除精确 `/connect` 与 `/oauth/callback` 外的所有命名 HTTP/WS 路由过 `connection.requestRejection`，鉴权服务未就绪直接 503 fail-closed；对未打补丁远端主机提供 monkey-patch 兜底。
- **Android 三模本地启动与救援（`app/android/.../runtime/DshProcess.kt:21-288`）**：
  - 支持 PRoot（默认兼 Safe Mode）、Direct glibc（含 `L2sMigration` 伪硬链迁移）、`tawcroot`（实验性提速约 3 倍）；
  - 注入自定义 `NODE_OPTIONS` DNS 解析器修补 PRoot glibc AAAA 拒答缺陷；
  - **2 次连续启动失败自动切入 Safe Mode**（不加载第三方插件）；
  - 内置真 `pnpm 11.28.5` 可在手机本地安装标准 DSH npm 插件（带 `approvedBuilds` 构建脚本确认），并由 `dsh-go-bridge` 叠加 `/etc/dsh-app/dsh-web.patch.yml` 与 `/opt/dsh-app/phone/phone.patch.yml`；未适配插件走内嵌 Web 视图，实现 `ctx.inject(['dshGo'])` + MIT `sdk/plugin-kit` 的插件可渲染原生 Flutter 卡片（如 `dsh-genui`）。
- **边界澄清（`README.md:174,219`）**：本地运行的是 DSH 引擎、Shell、工具、技能、记忆与插件，模型推理仍调远程 API。

## 2. 外置原生 Kotlin `SafetyGate`（LLM 与 PRoot 之外的硬围栏）

- **架构隔离（`app/android/.../phone/{SafetyGate,PhoneGuest,McpServer}.kt`）**：Phone MCP 经 `relay.cjs` → 抽象 Unix Socket → 原生 Kotlin `McpServer`（`0600` `bridge.json` 凭据），安全裁决完全位于 LLM 与 Linux 容器之外，防止屏幕提示注入操控代理自点授权键。
- **硬拒表与不可放宽约束（`SafetyGate.kt:8-350`，关键 `:44-70,140-173`）**：
  1. 即便用户开启免确认（`ALWAYS`），仍**硬拒绝自身包（`OWN_PACKAGE`）**防自点确认；
  2. 硬拒绝 **29 款银行/支付/券商 App（`DEFAULT_DENY`）**（支付宝、云闪付、数字人民币、工农中建招、富途等，读写全禁）；
  3. 系统设置/权限页禁写、密码/OTP/支付输入框禁写；
  4. 微信每次写操作逐次人工确认；
  5. **任务执行期间禁止放宽任何规则**（`lifts() && busy()` 拒绝）；
  6. `android_shell` 独立逐条确认，不继承免确认策略。

## 3. 免装本地包的双模 E2EE 远控与分享加密

- **DSH Remote（`packages/dsh_remote/lib/src/{crypto/noise_ik.dart,channel/secure_channel.dart}`）**：实现 `Noise_IK_25519_ChaChaPoly_SHA256`（WebRTC DataChannel / Relay）+ 12 位十六进制主机指纹固定（`RelayTrust.keyChanged` fail-closed）+ 严格单调递增 nonce 校验（乱序或重放立即断连）。代价：该模式下仅支持图片附件，不支持远程装插件或 DS Bot。
- **SSH 隧道（`app/lib/remote/ssh/ssh_link.dart`）**：vendored `dartssh2` + TOFU 主机指纹锁死 → 本地转发并伪装 `Host: 127.0.0.1:<port>` 过远端 DSH 围栏。
- **客户端 E2EE 分享与凭据库（`app/lib/share_hosted/hosted_crypto.dart:1-54`、`app/lib/secrets/secure_storage.dart:25-33`）**：分享链接采用客户端 `AES-256-GCM(gzip)`（20 MB 原文上限、64 MB gzip 炸弹限），32 字节密钥仅放 URL `#k=` 片段服务端不可见；本地凭据存 `FlutterSecureStorage`。

## 4. 源码实锤的隐私、补丁债与跨平台边界

1. **默认遥测 + 安卓不可完全关闭 DAU 心跳（`app/lib/usage/usage_stats.dart:1-7,34,129-154`、`usage_net.dart:21`、`docs/guide/zh/11-faq.md:115,122-124`）**：`UsageStatsState.enabled` 默认 `true` 发往 `https://go.dshtui.com/api/usage/v1`；**即便安卓端关闭“发送匿名使用统计”，`observesDaily` 仍为 `true`，v4 日账本继续发送不含内容的匿名日活 ping**；另默认启用的 Google ML Kit 中文 OCR 独立带 Google SDK 遥测。
2. **极重的上游补丁债**：266 份 `.diff`（23,488 行）按 SHA-256 精确钉死 `@deepseek-ai/dsh@0.2.2-rc.1`，向 `0.3.0-rc.4` 等上游线跟进需要大规模 rebase。
3. **三端能力严重不对称**：仅 Android 提供签名全功能 APK；iOS（无真 Linux）与鸿蒙（不可 exec 二进制、无控屏）均仅未签名 `.ipa`/`.hap`。
4. **复合许可约束**：主体 `AGPL-3.0` + 品牌吉祥物全权保留（`ASSETS.md`），商业/闭源二次分发门槛高。

## 5. 核验缺口（OPEN）

1. 未读其余 265 份 `.diff` 补丁及 `DirectLaunch`/`TawcrootLaunch` 源码，未做主流国产 ROM 实机兼容性与 `L2sMigration` 回退测试。
2. 未审计 `services/share-worker/` 的服务端日志留存策略与 `dshfind` 索引完整性校验。
3. 未验证 iOS `PhoneRunner` 与鸿蒙 TinyEMU 的实机可用度。
