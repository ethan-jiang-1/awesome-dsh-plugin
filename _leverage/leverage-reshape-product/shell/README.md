---
title: "shell · 自带宿主"
domain: reshape-product
kind: charter
positioning: "宿主侧宪章：换掉表层之后，首启/分发/降级为什么必须自己补，以及八条样本的五条路线。"
takeaway: "规律 A 的代价清单 + 宿主侧必抄 11 条（终端/桌面/垂直发行版/移动宿主/反例）。"
read_when: "要换表层做独立应用；或判断一个插件该不该分家。"
status: observed
updated: 2026-12-19
budget: 190
---
# shell · 自带宿主：它自己就是那个产品

> **标语**:*If you replace the surface, you own the product.* —— 换掉表层，首启、分发、降级就没人替你回答。
> **分工**:本 lever 收**换表层/自带宿主**的样本；能 `dsh plugin --profile <任意> add` 装进别人 profile 的客人在 [`plugin` 侧](../plugin/README.md)，**装进 web profile 在浏览器里成套出产品**的在 [`profile` 侧](../profile/README.md)。**先分 lever，再看编号。**
> **状态**:`observed`(机制已核) · **基线**:DSH `0.3.0-rc.4`（388 包） · 名单 @ `edb224dca`（Sync 0009，16,390 条，2026-12-19） · **指标**:2026-12-19 实时刷新（未覆盖项沿用 2026-10-31 快照）
> **范围**:兼容 **DSH `0.2.x`/`0.3.x`**；`0.1.x` 的冻结 fork 只作反例。
> **借阅入口**:想判归属 → [§2 判据](#2-入桶判据) · 想抄 → [§4 必抄 11 条](#4-宿主侧必抄-11-条) · 想回源 → [§3 坐标](#3-八张卡)

---

## 1. 为什么要单开一个 lever

**因为改第 2 层，5/6/7 层就归你。** 这是本线的门（[`horizon`](../horizon.md)）里那条**规律 A**：

| 层 | 名字 | 插件侧 | 宿主侧 |
|---|---|---|---|
| 1 | 运行时 | 上游 | 上游 |
| 2 | **表层** | 在别人的界面上加东西 | **换掉它**（终端壳 / 桌面框 / 另一块屏） |
| 3 | 槽位 | 可加 | 自己定 |
| 4 | 身份 | 可加 | 自己定 |
| 5 | 默认值 | 宿主给 | **自己给**（规律 A） |
| 6 | 首启 | 宿主给 | **自己给**：第一次打开看到什么 |
| 7 | 分发 | 宿主给 | **自己给**：从哪装、怎么更新、坏了怎么回 |

**一句话**：插件侧抄的是**接缝**，宿主侧抄的是**整机**。混在一起读，最容易把 `14_终端即产品` 当成"又一个工作台"——它不是，它把 DSH 变成了另一个应用。

## 1.1 先看那条接缝:`desktop` 是被独占的名字

**这是本 lever 一切路线选择的前提。** 上游把 `desktop` 这个 profile 判给了官方 Electron 应用:

- `lib/bin-W6I3O0EG.js:35`（`0.3.0-rc.4`；旧版 `lib/bin.js:35-37`）：`error: profile "desktop" is managed exclusively by the Electron application`
- `lib/plugin-Faq1Np55.js:12`（旧版 `lib/plugin-BiveYA7h.js:10-12`）：必须先打开官方桌面应用初始化，并**完全退出**才能 `dsh plugin --profile desktop`
- `lib/profile-boot-CNviJeja.js:149-154`（旧版 `lib/profile-boot-C14i-8IN.js:154`）：`--from-default-profile` 只接受**出厂模板名**，自定义 profile 不能冒用

于是第三方宿主演化出五条路，本 lever 的八张卡分布在这五条路上（另加 1 张冻结分叉反例）：

| 路线 | 做法 | 样本 |
|---|---|---|
| **复用 `web`** | 只补壳，profile 仍走 `web`（与用户自跑 `dsh web` 共数据） | `windowos` |
| **自有 DSH_HOME + `web` / 隔离 profile** | 自带数据根，正常开 `web` 或自有 `desktop-017` profile + 隐私/发行策略覆写 | `DSH Desktop`（通用）、`EduWork`（教育垂直发行版） |
| **换一块屏（终端）** | 用终端，profile 取自己的名字（`tui` / `dsh-tui`，不碰 `desktop`） | `SeekTTY`、`dsh-TUI` |
| **自带运行时 + 借 `desktop` 名** | 内置 Node + dsh；**绕开 CLI** 用内部 API 建 `desktop` profile——与官方应用同名同目录 | `tauriapp`（已实测） |
| **口袋真宿主（移动单 APK）** | Android 单 APK 捆绑 Ubuntu + Node + pnpm + 打补丁的真 DSH，外置原生 `SafetyGate` + E2EE 双远控 | `dsh-Go`（`64,939★`，`off-registry`） |

**抄之前先回答**:你打算用哪个 profile 名?这个名字会不会和官方桌面应用、或用户自己跑的 `dsh web` 撞车?

## 2. 入桶判据

**与 [`00-map` §8](../00-map.md) 是同一套三步判定。** 本桶 = 三步判定的 **Q1「非浏览器表层 / 自带运行时 / 安装包」** 分支。

- **主问**：用户必须启动终端、桌面应用或安装包，才能用到它？
- **门槛**：★ ≥ 100 或 npm 近 30 天 ≥ 1,000；机制例外每 lever ≤ 2 张（见 [`00-map` §7](../00-map.md)）。
- **边界**：能不能 `dsh plugin add` **不作数**（`14_终端即产品` / `15_终端工作区` 都能 add）；**插件半区不改变归属**（`12_单文件桌面壳` 的插件只是安装器）。

> **三张边界样本为什么不在这一桶**：`12_厚工作台` 没换表层（还是 `web` profile）、`51_分发与救生页` 的救生页是替宿主兜底、`61_多端与远程` 把 `dsh web` 当回环上游——它们都是**厚客人**。逐条理由见 [plugin 侧 §1.1](../plugin/README.md)。

> **怎么加卡**：过 00-map §11.1 快筛且门槛达标 → 确认它怎么补 5/6/7 层 → 按 00-map §5 建卡 → catalog 与本表各补一行 → `node _leverage/verify.mjs`。

> **每张卡开头都是「它想干什么 · 为什么值得借鉴」**：意图 / 意义 / 用户价值 / 表达（界面与交互）——先回答“为什么要看它”，再进机制。

## 3. 八张卡

按"接管了什么"排：**终端**（2）→ **通用桌面**（3）→ **垂直与移动真宿主**（2）→ **反例**（1）。

| 路线 | 卡 | 一句话 | 抄什么 | ★ / npm 月下载（标注时点） |
|---|---|---|---|---|
| 终端 | [`终端即产品`](./14_终端即产品-dsh-TUI.md) | `0.20.1`（`2d6c9a1`）：换表层 + 自建 `react-reconciler`/纯 TS Yoga + 零 `dsh.plugin.json` + `dsh-tui-safe` 救援 | 每档能力一条"退化为 Y"；`tui.dsh/v1alpha1` 8 权限 `GrantStore`；40 peer 回归闸门 | **9,213 / 72,412**（2026-12-19） |
| 终端 | [`终端工作区`](./15_终端工作区-seektty.md) | 进程内终端表层（无自建端口）；patch 禁用 25 行并自建 3 preset；63 精确 peer 锁 0.2.0-rc.2 | 默认 update=auto；在 0.2.1-rc.3 上被上游预检拒（需 allow-version）；原生 tail 需 opt-in；无回滚 | 194 / 1,296（2026-10-31） |
| 通用桌面 | [`桌面应用`](./11_桌面应用-dsh-desktop.md) | 万级 ★ 发行版（**`off-registry`**）：自建 DSH_HOME + `web` profile，Safe Mode/更新/恢复面归壳 | Safe Mode（隔离 profile）；更新先问再装；tag↔manifest 对不上、发行版 CLI 打了 36 个 patch | 16,975 / —（2026-10-31） |
| 通用桌面 | [`单文件桌面壳`](./12_单文件桌面壳-windowos.md) | 约 4.8 MiB 裸壳：iframe 外部 dsh web；端点梯子就绪；无 CI | 重启会杀任意 :3080 监听者；熔断=存活<30s 连续3次；通知在隐藏/最小化/失焦都弹；更新资产命名有断裂 | 26 / 1,168（2026-10-31） |
| 通用桌面 | [`内置运行时`](./13_内置运行时-tauriapp.md) | 安装包带 Node sidecar 与 dsh 0.2.0-rc.2 依赖树；运行时可在应用内换（机制例外） | 依赖树无 lock 不可复现；sidecar 缺失回退 PATH node；单次 TCP 失败即重启、3 次封顶；无回滚/无自动更新 | 1 / —（2026-10-31，机制例外） |
| 垂直发行版 | [`垂直发行版`](./16_垂直发行版-eduwork.md) | `ECNU/EduWork@2b66dc7`：高校教育发行版，12 子包跨 9 类 + 16 项后置隐私禁行层 + OIDC 网关 | 三层配置夹心（生成式默认 3-way rebase < 用户设置 < 后置 `patchFiles` 隐私禁行）+ Ed25519 签名内容更新 | **502 / —**（2026-12-19） |
| 移动真宿主 | [`口袋真宿主`](./17_口袋真宿主-dsh-go.md) | `ccch1mneyyy/dsh-Go@3b9fbbbb`（**`off-registry`**）：Android 单 APK 捆绑真 DSH（266 补丁）+ Kotlin `SafetyGate` + `Noise_IK` | 外置原生 `SafetyGate` 硬拒自身与 29 金融 App 且忙时禁放宽；2 次失败 Safe Mode；警惕 266 补丁债与不可关 DAU 心跳 | **64,939 / —**（2026-12-19） |
| 反例 | [`冻结 fork`](./91_冻结分叉-better-sidebar-N23.md) | 上游 v0.12.3 复制树：npm 0.1.0=tag 树，HEAD 另有 8 个未发布提交 | **反食谱**：冻结在 0.1.x 才致命（上界继承自上游）；身份全沿用会撞路由/服务名；上游只补 diff/暂存，未补活动栏 | 0 / 1,350（2026-10-31） |

**五条路线，一句话**：`dsh-TUI` 把插件做成终端应用；`SeekTTY` 只做表层、把状态留给宿主；`DSH Desktop` / `windowos` / `tauriapp` 解决通用桌面壳与运行时归属；`EduWork` 把 DSH 做成机构可验收、可再衍生的垂直发行版；`dsh-Go` 则用单 APK 把完整真 DSH 装进口袋并把手机控屏安全门外置到原生层。**反例**说明失败形态：换了表层却把 peer 上界钉死。

**对着读**：`dsh-TUI` 与 `SeekTTY` 是同屏两种所有权；`DSH Desktop` 与 `EduWork` 是通用桌面壳 vs 受控垂直发行版；`dsh-Go` 与 plugin 侧 `dsh-mobile` 是手机真宿主 vs 手机远程屏。

### 坐标（复现入口）

| 卡 | repo | npm 包名 / 产物 | 目录条目 | 装法(0.2.x/0.3.x) | 已挖 | 开放验证项 |
|---|---|---|---|---|---|---|
| `终端即产品` | `ccch1mneyyy/dsh-TUI` | `@deepseek-harness-tui/dsh-tui@0.20.1`（全局 CLI） | `ccch1mneyyy__dsh-TUI.yml` (`ui`) | Windows 安装器；或 `npm i -g @deepseek-ai/dsh @deepseek-harness-tui/dsh-tui` 后 `dsh-tui`；**别用 git URL 装** | `_证据/02_dsh-TUI-源码复核.md` + `2d6c9a1` 同步 | `vendor/dsh-std` 子模块源码；第三方免补丁接入边界 |
| `终端工作区` | `Hilbert-beinghappy/seektty` | `seektty@1.3.0`（+ launcher） | `Hilbert-beinghappy__seektty.yml` (`ui`) | README: 全局 pnpm 安装 0.2.0-rc.2 → `dsh plugin --profile tui add …` | `_证据/07_终端工作区-seektty-源码复核.md` | 0.2.1+/0.3.0 兼容升级；teardown 性能 |
| `桌面应用` | `dataelement/dsh-desktop` | 无（桌面发行版） | **`off-registry`**（注册表外） | 官网 / Releases 下载 dmg·msi；**不走 `dsh plugin add`** | `_证据/04_桌面应用-dsh-desktop-源码复核.md` | 安装包签名/公证实态；tag↔manifest 版本注入流水线 |
| `单文件桌面壳` | `RAFOLIE/dsh-desktop-windowos` | `dsh-desktop-plugin@1.5.12`（插件半区） | `RAFOLIE__dsh-desktop-windowos.yml` (`ui`) | 插件装或直接下裸 exe；HEAD v1.6.72 为预发布 | `_证据/06_单文件桌面壳-windowos-源码复核.md` | 无 token 附加后端时通知静默；v1.6.72 资产改名断更新 |
| `内置运行时` | `hyperion2144/dsh-desktop-tauriapp` | `dsh-desktop-tauriapp`（插件半区） | `hyperion2144__dsh-desktop-tauriapp.yml` (`ui`) | 插件装；**应用本体**从 Releases 下 dmg/msi | `_证据/05_内置运行时-tauriapp-源码复核.md` | `0.3.0-rc.4` 下内嵌运行时升级与 lock 复现 |
| `垂直发行版` | `ECNU/EduWork` | 桌面安装包 + 12 子包（`@eduwork/*` 等） | `ECNU__EduWork--packages-dsh-*.yml`（12 条跨 9 类） | GitHub Releases 下载 Win/macOS 安装包；12 子包可独立复用 | `_证据/08_垂直发行版-eduwork-源码复核.md`（`2b66dc7`） | 迁往 `0.3.0-rc.4` 的 12 锚点成本；`dsh-remote-access`/`dsh-auto-approval` 细读 |
| `口袋真宿主` | `ccch1mneyyy/dsh-Go` | Android APK（233 MB）+ `.dshdelta` | **`off-registry`**（注册表外） | Android 从 GitHub Releases 侧载 APK；iOS/鸿蒙未签名 | `_证据/09_口袋真宿主-dsh-go-源码复核.md`（`3b9fbbbb`） | 266 补丁迁往 `0.3.0-rc.4` 成本；国产 ROM `Direct glibc`/`tawcroot` 实测 |
| `冻结 fork` | `All3nCN/dsh-better-sidebar-N23` | `@all3cn/dsh-better-sidebar-n23@0.1.0` | `All3nCN__dsh-better-sidebar-N23.yml` (`ui`) | **0.2.x+ 上装不上**（安装期 `incompatible-version`） | `_证据/03_冻结分叉-better-sidebar-N23-源码复核.md` | 强行 `allow-version` 豁免后的冲突实测 |

> **口径**：2026-12-19 实时数取自 `_digested/_data/health.md` / `live-2026-12-19.json`；其余未覆盖条目沿用 **2026-10-31** 快照。★ 与 npm 下载**不同源、不可互证**；`—` 表示该口径无值（不是 0）。

## 4. 宿主侧必抄 11 条

**1–5 来自终端表层，6–8 来自通用桌面壳，9 来自垂直发行版，10 来自移动真宿主，11 是反例的唯一正确用法。** 这十一条只在"你换了表层/自带宿主"时成立——插件侧抄它们会抄成过度设计。

**终端表层**

1. **每档能力一条"退化为 Y"**：终端不支持通知 → 响铃；没有图片协议 → 纯文本；最差档必须**不静默**。
2. **输入解析的 hold 窗口不被延长，超界原样重放**：别为了等一个可能的组合键，吞掉用户已经敲下的字符。
3. **恢复不确定就报错退出**，不要猜着往下恢复。
4. **更新只看退出码**，不看输出文本；首启向导要能在**没有网络**时走完。
5. **自带更新器要 self-first，一次一个组件**：先检查自己，再检查宿主；绝不跨未验证区间；失败不阻塞启动（`SeekTTY`）。

**桌面壳**

6. **总要有一条"进不去界面也能起来"的路**：`--safe-mode` / 命令行 flag / 只挂官方 bundle 的隔离 profile（`DSH Desktop`）。
7. **进程所有权显式建模**：附加 / 拉起 / 隐藏三态；退出只杀自己拉起的树；自愈要**封顶 + 冷却**（`windowos` / `tauriapp`）。
8. **健康判据贴近用户感知**：连接级探测（连不上才算异常），不是"进程还在"；依赖不一致**只提示、不自动重建**（`tauriapp`）。

**垂直发行版与移动真宿主**

9. **合规策略叠在用户层之上，发行默认落在用户层之下**：16 项遥测/账号禁行经 `runProfile.patchFiles` 后置强制；部署默认写成生成式 bundle 并做 3-way rebase；软件更新与 Ed25519 签名内容更新拆开（`EduWork`）。
10. **操控设备的安全门必须外置在 LLM 与容器之外**：原生 Kotlin `SafetyGate` 硬拒自身与 29 款金融 App 且忙时禁放宽；同时诚实披露全部遥测与补丁债（`dsh-Go`）。

**反例**

11. **冻结才是死亡日期，不是上界本身**：fork 的 peer 上界常继承自上游；真正致命的是停止跟进并沿用上游身份（行 id/服务名会重复注册）。要分家就改身份并承认兼容范围，别假装还能装回上游（`91_冻结分叉`）。

## 5. 已补与待补

**2026-12-19 这一轮补齐 2 张后 11 月新产品层**（教育垂直发行版 `EduWork` + 口袋移动真宿主 `dsh-Go`），桶从 6 张增至 8 张：

- [x] **通用桌面壳**：`dataelement/dsh-desktop`（16,975★，`off-registry`）、`RAFOLIE/dsh-desktop-windowos`（npm 月 1,168）、`hyperion2144/dsh-desktop-tauriapp`（1★，机制例外）
- [x] **终端表层**：`ccch1mneyyy/dsh-TUI`（9,213★ / npm 72,412）、`Hilbert-beinghappy/seektty`（194★ / npm 1,296）
- [x] **垂直发行版与口袋移动真宿主**：`ECNU/EduWork`（502★，12 子包跨 9 类 + OIDC + 隐私加固）、`ccch1mneyyy/dsh-Go`（64,939★，`off-registry`，Android 单 APK 真 DSH + Kotlin `SafetyGate`）
- [ ] **商业垂直发行版第二例**：`omnimux-ai/omnimux-client`（★183，本地 AI 视频工作室，AGPL-3.0/Commercial + `omnimux-market`），已入 [`BACKLOG`](../BACKLOG.md) 待深挖
- [ ] **其他高星 `off-registry` 桌面壳与官方客户端**：`anywhere-labs/dsh-desktop`（★34,231，`off-registry`）与官方 `DeepSeek Harness Desktop`（独占 `desktop` profile）
- [ ] **Linux 桌面壳**：现有桌面样本仍主要覆盖 macOS/Windows（`EduWork` 已开始出现 AppImage 测试，尚无正式 Linux 安装包）
- [x] **`dsh-pocket`** **已判：不是宿主**，属“另一块屏的传输”，归 [`plugin` 侧](../plugin/README.md) `61_多端与远程` 邻域

**搜索口径**：`category` 是 `ui`/`remote`，且描述里出现 **desktop / shell / Tauri / Electron / installer / standalone / launcher / 免安装**；再按 §2 的 H1–H3 过一遍。只加能力的不成卡（见 [`horizon`](../horizon.md)）。

**搜索口径**：`category` 是 `ui`/`remote` 但**需要全局安装、独立启动命令、或声明 fork** 的条目；再按 §2 的 H1–H3 过一遍。只加能力的不成卡（见 [`horizon`](../horizon.md)）。

## 6. 与 plugin 侧的取舍

| | [`plugin` 侧](../plugin/README.md) | 本 lever |
|---|---|---|
| 你得到 | 装进任何产品的**零件**，宿主替你兜首启/分发/降级 | **整个产品**，包括第一次打开、装坏了怎么回 |
| 你付出 | 受上游接缝约束，能改的只有槽位与内容 | 首启、分发、降级、救生页**全归你**（规律 A） |
| 抄错的样子 | 硬依赖一个不存在的服务 → 白屏 | 换了表层没补 5/6/7 → 首启即崩，用户归因给整个产品 |

## 7. 边界

**收**：换表层 / 自带宿主 / 自带装-坏-回链路，且有可复核的影响力证据。

**不收**：能 `dsh plugin add` 装进别人 profile 的插件（去 [`plugin` 侧](../plugin/README.md)）；只加能力的工具类插件。

**共享文件只读**：`00-map.md`、`horizon.md`、`leverage/README.md`、`data/` 由别的会话维护，本 lever 只调用、不写。
