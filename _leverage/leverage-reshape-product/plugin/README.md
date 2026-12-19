---
title: "plugin · 通用插件"
domain: reshape-product
kind: charter
positioning: "插件侧宪章：什么算「装进任何 profile 都成立的客人」，以及 12 张卡各抄哪一行。"
takeaway: "12 个插件样本的七层坐标 + 一张可照抄的接缝表。"
read_when: "要给现有 profile 加一块能力；或判断某插件算不算产品化、该不该分家。"
status: observed
updated: 2026-12-19
budget: 250
---
# plugin · 通用插件：不改上游，能装出什么产品

> **标语**:*What can a plugin add without forking?* —— 宿主是别人的，它只在接缝上加东西。
> **分工**:本 lever 只收**客人**（`dsh plugin --profile <任意> add` 装得上）；**成套装进一个 profile、浏览器里交付完整体验**的在 [`profile` 侧](../profile/README.md)，换表层/自带宿主的在 [`shell` 侧](../shell/README.md)。**先分 lever，再看编号。**
> **状态**:`observed`(机制已核) · **基线**:DSH `0.3.0-rc.4`（388 包） · 名单 @ `edb224dca`（Sync 0009，16,390 条，2026-12-19） · **指标**:2026-12-19 实时刷新（未覆盖项沿用 2026-10-31 快照）
> **范围**:只收兼容 **DSH `0.2.x`/`0.3.x`** 的样本；0.1.x 时代的东西只作对照与反例。
> **视角**:**用户体验**，并且**只做借鉴用途**:一卡一插件，每张卡要交代"它好在哪、为什么好、**别人具体抄哪一行**"。
> **借阅入口**:想抄 → [25 条](../BORROW.md) · 想研究样本 → [RESEARCH](../RESEARCH.md) · 想选型 → [卡表](#4-卡表) · 想回源 → [样本坐标](#41-样本坐标总表要精确复现再深挖从这里开始)
> **规则源**:产品线准入/分级看 [`horizon`](../horizon.md)，样本研究按 [`RESEARCH`](../RESEARCH.md) 执行。
> **全量卡片**:本表是精选;全部文件(kind/定位/能拿走什么/何时读)见 [`catalog`](../catalog.md)。

---

## 1. 这份研究是干什么用的

**它不是插件导购。** 它回答的是:

> **别人凭什么能借鉴它?到底借鉴哪一行?**

所以每一张卡都必须交出四样东西,缺一样这张卡就不算写完:

| 要件 | 具体要求 | 写不出来意味着 |
|---|---|---|
| **⓪ 意图与用户价值** | 它想干什么、为什么值得做、装前 vs 装后、第一屏与关键交互（界面/文案/默认值），以及它**故意不做什么** | 读者不知道为什么该看这张卡——机制再细也没人借 |
| **① 机制到可照抄的粒度** | 不是"它做了上下文面板",而是"它读上游哪个投影字段、按什么公式算、在哪分叉、默认展开到第几层、数字对不上时怎么办" | 你只是转述了营销文案 |
| **② 为什么这么做** | 每个设计后面挂一个**可证伪的取舍**:它放弃了什么、换来了什么、代价由谁承担 | 这是"好"与"说不清为什么好"的分界 |
| **③ 怎么抄 / 别抄** | 每张卡结尾给一张**食谱表**:`要解决的问题 → 照它的做法 → 要改的地方 → 抄错的后果`。抄的人能直接照着做 | 读者看完只会说"哦,挺好" |
| **④ 失效条件** | 什么输入、什么宿主版本、什么规模下它会坏;坏了退化成什么 | 没有失效条件的方案不是工程,是信仰 |

**判据**:把一张卡给一个**没读过这个插件**的工程师,他能不能在半天内做出一个"形状对、细节抄对、知道哪里会塌"的实现。做不到就是深度不够,得重挖。

三条跨卡成立的规律(详细论证见各卡):

1. **主导权在下游,不在上游。** 谁定义格式谁定边界,谁做产品谁拿用户。
2. **"装坏了怎么回"比"一键装"更能定义一个分发产品。**
3. **体验的护城河是降级路径,不是功能数量。**

### 1.1 这个 lever 收什么（与 profile / shell 的分界）

**先过三步判定**（唯一协议见 [`00-map` §8](../00-map.md)）：**Q1 浏览器 → Q2「一块能力」**，才是本桶。

- **主问**：装进现有 profile 后，它只加一块能力，而默认体验 / 首启 / 分发仍由宿主或用户决定？
- **门槛**：★ ≥ 200 或 npm 近 30 天 ≥ 2,000；机制例外每 lever ≤ 2 张（见 [`00-map` §7](../00-map.md)）。
- **别拿"能不能 add"当判据**：终端 TUI 也能 add，但归 [`shell` 侧](../shell/README.md)。

**三张看着像宿主、其实不是**（都留在本 lever）：

- **`12_厚工作台`**：它"自己就是第一个插件"、把整套 IDE 塞进侧栏，但**没有换表层**——装的还是 `web` profile，首启/分发/降级仍由宿主回答。**厚客人，不是宿主。**
- **`51_分发与救生页`**：救生页由进程外 helper 提供，看着像"越过宿主"；但插件本体仍是宿主里的客人，救生页是它替宿主做的兜底。
- **`61_多端与远程`**：另起 3443 的 HTTPS 网关、还有 Android App；但宿主仍是 `dsh web`（被当回环上游），插件照样 `dsh plugin add` 进 profile。

反过来：**只要它开始要求"先卸宿主 / 换启动命令 / 自己发安装包"，就挪去 shell。**

---

## 2. 公共产出：25 条

**25 条已上移到产品线根目录**：[`BORROW.md`](../BORROW.md)。它跨三个 lever，不再挂在 plugin 侧。

---

> **怎么加卡**：过 00-map §11.1 的 10 分钟快筛 → 深挖 → 按 00-map §5 建卡 → catalog 与本表各补一行 → `node _leverage/verify.mjs`。

## 3. 怎么读这个目录

文件名是 `NN_关键短语-插件名.md`。

**十位数字就是类别**——不用记对照表，看见 `3` 打头就知道是驾驶舱：

| 打头 | 类别 | 这一类的卡问的问题 |
|---|---|---|
| `0` | **本线的门**（口径、七层、命名法） | 什么算样本？七层怎么分？证据怎么标？ |
| `1` | **壳与工作台** | 人坐在哪张桌子前？桌子是薄基座还是厚工作台？ |
| `2` | **内容形态** | 答案本身长什么样？还是纯文本吗？ |
| `3` | **驾驶舱** | 看不见的东西（上下文、成本、编队）怎么被看见？ |
| `4` | **上手** | 第一次打开看到什么？该装什么？ |
| `5` | **分发** | 从哪装、能不能装、**装坏了怎么回**？ |
| `6` | **多端** | 同一份 DSH 怎么上另一块屏幕？ |
| `7` | **感官与模型** | 模型能感知什么？粘贴图片算不算？ |
| `8` | **协作** | 一个会话怎么变成一支团队？ |
| `9` | **反例与退役** | 什么路走不通？为什么？ |

一个插件只出一张卡；跨类能力写在卡内，不另开卡。新增卡不改老卡文件名（外链稳定）。

`_证据/` 是**挖掘期的原始记录**（逐条原文 + `上游 文件:行号`），只作引用溯源用，不是正文；卡里每个 `[DSH]` / `[CAT]` 标注都能在这里找到出处。

---

## 4. 卡表

| 卡 | 插件 | ★ / npm 月下载（标注时点） | 一句话 | **能借鉴什么** |
|---|---|---|---|---|
| [`领域模型`](../horizon.md) | — | — | **三个 lever 共用**的门：四条口径、七层、编号法、证据级别 | **13 行上游接缝索引**：每层「改得动 / 改不动」以及该挂哪个服务 |
| **`1` 壳与工作台** | | | |
| [`薄基座`](./11_薄基座-dock.md) | `AKS1st/dock@0.2.4` | 10 / 1,673（2026-10-31，机制例外） | Workbench shell/provider + sibling UI packages | typed registry/disposer; stores are browser-global localStorage with memory fallback; optional React runtime absence unverified; filesystem security belongs to sibling routes |
| [`厚工作台`](./12_厚工作台-better-sidebar.md) | `omdsh-dev/DSH-better-sidebar@0.32.1` | **5,526 / 331,403**（2026-12-19） | 一个插件把自己做成 IDE，6 tabs + 5 viewers dogfooding + 74 扩散候选 | `registerBuiltins()` dogfooding 实证；`cordis.patch.yml` `!!js` 双挂载去重守卫；显式 disposer；按会话布局隔离；fs 路由不做 workspace 沙箱 |
| **`2` 内容形态** | | | |
| [`生成式界面`](./21_生成式界面-dsh-genui.md) | `omdsh-dev/dsh-genui@0.16.0` (`@changfenhuang`) | **1,172 / 60,443**（2026-12-19） | 60 组件声明式 JSON + ≤1.6 KB 系统提示 + 64 KB `SKILL.md` + DOM 围栏/`render_ui` 第二通道 | 按需 skill 控每轮提示预算；`partialRepairGenuiSpec` 容错；无 iframe 沙箱（对照 22 号卡）；action 是用户消息非授权 |
| [`沙箱生成界面`](./22_沙箱生成界面-dsh-visualize.md) | `Nagi-ovo/dsh-visualize@0.1.10` | **360 / —**（2026-12-19） | 模型把任意 HTML 当 `visualize` 工具参数输出，关进不透明来源 iframe + 严苛 CSP | `<iframe sandbox="allow-scripts">`（禁 `allow-same-origin`）+ `connect-src blob: data:` CSP；流式预览早于 lint；新标签页外壳零脚本；回传只写草稿永不代发 |
| **`3` 驾驶舱** | | | |
| [`驾驶舱`](./31_驾驶舱-dsh-context.md) | `bowenliang123/dsh-context@0.78.2` | **5,659**（12-19）/ npm 264,177（10-31） | 五块面回答"它吃了什么、为什么变笨、钱花在哪"（CLI 装完须重启宿主） | 读宿主投影而非服务；同源但精度/回退不同；分类锚定实测；成本本地估算、价格书第三方；`docs/compatibility.md` 可直接抄 |
| **`4` 上手** | | | |
| [`环境搬家`](./42_环境搬家-dsh-config-manager.md) | `xiajiajun516/dsh-config-manager@0.2.3` | **453**（12-19）/ npm 19,723（10-31） | 装完第一件事：把整套环境从旧机器/旧 agent 搬过来，先出计划再写 | 计划零配置写；确认后快照+journal；自动回滚不含卸载插件；未决冲突仅 UI 门；外部包兼容分被目标机版本拉满 |
| [`会话搬家`](./43_会话搬家-dsh-chat-import.md) | `Nwflower/dsh-chat-import@0.26.7` | **348 / 18,806**（2026-12-19） | 把 37 源 / 38 格式 / 42 纯函数转换器的外部转录合成**原生 DSH 事件流**；预览零写入 | `toolCallsLast` 防续聊 400；预览 failures 仅预览面且 path-hint 短路；撤回分删记录/删会话两条；cwd `auto` 改写；密钥只报告不脱敏 |
| **`5` 分发** | | | |
| [`分发与救生页`](./51_分发与救生页-dsh-market.md) | `dsh-market/dsh-market@1.73.6` | **15,091**（12-19）/ npm 813,066（10-31） | 把发现/安装与致命启动失败的恢复面一起做（`omnimux-market` 已打破应用内市场垄断） | 启动是分级的（`[RUN]` E8），救生页解决 8 个必需行或畸形 patch 致命失败；独立 recovery 进程在原回环端口；supervisor 只认 systemd；外部目录无快照 |
| [`装坏自愈`](./52_装坏自愈-dsh-plugin-health.md) | `EasonMWS/dsh-plugin-health@1.1.0` | 4 / 4,377（2026-10-31） | 一次性 home + base-only profile 真启动，再写一条可撤销官方豁免 | 预演非沙箱且非用户真实 profile；runs 默认保留；顺序即安全；体外 CLI safe 只加 disabled overlay |
| **`6` 多端** | | | |
| [`多端与远程`](./61_多端与远程-dsh-mobile.md) | `saya-ch/dsh-mobile@0.8.0` | **1,126**（12-19）/ npm 21,057（10-31） | 配对码 + 自有 TLS 网关 + 共享 upstream cookie；手机获完整 DSH 权限 | 配对是 bearer + 一次性摘要码；无设备级分区；APK 只比大小；health 恒 200；purge 只删自身目录 |
| **`7` 感官与模型** | | | |
| [`感官接入`](./71_感官接入-modlens.md) | `liustack/modlens@3.27.2` | **5,201**（12-19）/ npm 176,983（10-31） | 四条图像入口：tool/provider wrapper/paste/autoRead | “absent=unknown”仅 verdict 严格；dsh 面丢弃 attempts/warnings，回退静默；零配置仍需引擎 |
| **`8` 协作** | | | |
| [`81_协作`](./81_协作-dsh-agent-teams.md) | `NanmiCoder/dsh-agent-teams@0.1.30` | **3,388 / 72,237**（2026-12-19） | 计划审批 + 任务 DAG + 文件态团队状态（14 工具：队长 10 / 成员 4） | 审批三入口（create 默认 automatic，仅 staged 时禁派发）；三层否定仅归档 durable；任务互斥≠文件互斥；跨进程会互相覆盖 |

**shell 侧的 8 张卡**（含终端、桌面、教育垂直发行版、口袋真宿主与冻结 fork）见 [`shell`](../shell/README.md)。

---

## 4.1 样本坐标总表(要精确复现/再深挖,从这里开始)

**每个样本都必须能被一句话定位**:repo 在哪、npm 叫什么、目录条目是哪个文件、装法是什么、本 lever 已经挖到哪、还有哪里没挖。缺任何一列,这张卡就不算可复现。

| 卡 | repo | npm 包名 | 目录条目(`data/plugins/…`) | 装法(0.2.x/0.3.x) | 已挖 | 开放验证项 |
|---|---|---|---|---|---|---|
| [`厚工作台`](./12_厚工作台-better-sidebar.md) | `omdsh-dev/DSH-better-sidebar` | `dsh-better-sidebar@0.32.1` | `omdsh-dev__DSH-better-sidebar.yml` (`ui`) | `dsh plugin --profile web add dsh-better-sidebar@latest` → 重启并硬刷新 | `_证据/06_厚工作台-better-sidebar-源码复核.md` + `v0.32.1`（`2811573`）同步 | 74 扩散候选真接入全量比例；`0.3.0-rc.4` `[RUN]` 挂载 |
| [`薄基座`](./11_薄基座-dock.md) | `AKS1st/dock` | `dock-base@0.2.4` + siblings | `AKS1st__dock.yml` + `AKS1st__dock-*.yml` (`ui`) | README: base then optional siblings（未实测） | `_证据/07_薄基座-dock-源码复核.md` | tarball bytes；React missing-peer runtime；dock-files sandbox/auth |
| [`生成式界面`](./21_生成式界面-dsh-genui.md) | `omdsh-dev/dsh-genui` | `@changfenhuang/dsh-genui@0.16.0` | `omdsh-dev__dsh-genui.yml` (`ui`) | `dsh plugin --profile web add @changfenhuang/dsh-genui` → 重启 | `_证据/08_生成式界面-dsh-genui-源码复核.md` + `0.16.0`（`382a4a6`）同步 | `render_ui` 卡片实机动作；mermaid 正则绕过实测；`0.3.0-rc.4` `[RUN]` |
| [`沙箱生成界面`](./22_沙箱生成界面-dsh-visualize.md) | `Nagi-ovo/dsh-visualize` | `@nagi-ovo/dsh-visualize@0.1.10` | `Nagi-ovo__dsh-visualize.yml` (`ui`) | `dsh plugin --profile web add @nagi-ovo/dsh-visualize` → 重启 | `_证据/18_沙箱生成界面-dsh-visualize-源码复核.md`（`6a713a7`） | 真 Chromium 恶意 fragment 攻击矩阵；桌面端新窗失效根因；`0.3.0-rc.4` `[RUN]` |
| [`驾驶舱`](./31_驾驶舱-dsh-context.md) | `bowenliang123/dsh-context` | `dsh-context@0.78.2` | `bowenliang123__dsh-context.yml` (`usage`) | GUI Add plugin，或 `dsh plugin --profile web add dsh-context` → **重启** | `_证据/09_驾驶舱-dsh-context-源码复核.md` + E13 重启校准 | 价格书运行期离线策略；真账单对账；`0.3.0-rc.4` 投影拟合 |
| [`分发与救生页`](./51_分发与救生页-dsh-market.md) | `dsh-market/dsh-market` | `dshmarket@1.73.6` | `dsh-market__dsh-market.yml` (`market`) | Desktop:Settings→Plugins;web:`dsh plugin --profile web add dshmarket` → 重启 | `_证据/13_分发与救生页-dsh-market-源码复核.md` + E8 启动分级校准 | 真实致命崩溃恢复实测；与 `omnimux-market` 共存边界 |
| [`多端与远程`](./61_多端与远程-dsh-mobile.md) | `saya-ch/dsh-mobile` | `dsh-mobile@0.8.0`(+ Android App) | `saya-ch__dsh-mobile.yml` (`remote`) | 见卡 §3.1（Android App / 浏览器两条路） | `_证据/15_多端与远程-dsh-mobile-源码复核.md` | `compat.js` 语法下限实测；APK 完整性校验补强 |
| [`感官接入`](./71_感官接入-modlens.md) | `liustack/modlens` | `@liustack/modlens@3.27.2` | `liustack__modlens.yml` (`vision`) | `npx -y @deepseek-ai/dsh plugin --profile web add @liustack/modlens@3.27.2` → 重启 | `_证据/16_感官接入-modlens-源码复核.md` | 六引擎真实质量差异；dsh 面静默回退改善 |
| [`协作`](./81_协作-dsh-agent-teams.md) | `NanmiCoder/dsh-agent-teams` | `@nanmicoder/dsh-agent-teams@0.1.30` | `NanmiCoder__dsh-agent-teams.yml` (`workflow`) | Plugins→Add plugin 或 npm 精确版本 → 重启 | `_证据/17_协作-dsh-agent-teams-源码复核.md` + `0.1.30`（`4354b0f`）同步 | 跨进程并发覆写实测；headless 下 staged 审批体验 |
| [`环境搬家`](./42_环境搬家-dsh-config-manager.md) | `xiajiajun516/dsh-config-manager` | `dsh-config-manager@0.2.3` | `xiajiajun516__dsh-config-manager.yml` (`tools`) | `dsh plugin --profile web add dsh-config-manager@latest` → 重启 | `_证据/10_环境搬家-dsh-config-manager-源码复核.md` | 真实导入/回滚盘面；tarball 字节一致性 |
| [`会话搬家`](./43_会话搬家-dsh-chat-import.md) | `Nwflower/dsh-chat-import` | `dsh-chat-import@0.26.7` | `Nwflower__dsh-chat-import.yml` (`session`) | `dsh plugin --profile web add dsh-chat-import` → 重启 | `_证据/12_会话搬家-dsh-chat-import-源码复核.md` + `0.26.7`（`ba59918`）同步 | 真实宿主导入→续聊闭环；Claude 导出 `--resume` 实测 |
| [`装坏自愈`](./52_装坏自愈-dsh-plugin-health.md) | `EasonMWS/dsh-plugin-health` | `dsh-plugin-health@1.1.0` | `EasonMWS__dsh-plugin-health.yml` (`dev`) | CLI `npm i -g dsh-plugin-health`；或 `dsh plugin --profile web add dsh-plugin-health` | `_证据/14_装坏自愈-dsh-plugin-health-源码复核.md` | 真实 profile 复现；Windows 孤儿检测；npm 字节一致性 |

**三条读这张表的规矩**:

1. **repo 与 npm 包名经常不同**(`omdsh-dev/dsh-genui` ↔ `@changfenhuang/dsh-genui`;`dsh-market/dsh-market` ↔ `dshmarket`)。只写一个,别人就装不上或 clone 不到。
2. **目录条目文件名是 `owner__repo.yml`**,可直接 `cat data/plugins/<该文件>` 取到官方 `url` / `name` / `category` / 双语描述 —— 这是**最省事的二次核实入口**。
3. **"已挖"那一列只写文件与节号**,不写人头结论;要复核任何 `[DSH]` / `[CAT]` 标注,先到这里找到原文,再去 `_证据/` 对行号。

**shell 侧 2 张的坐标**（repo / npm / 装法 / 已挖）在 [`../shell/README.md`](../shell/README.md) §3，不在这张表里。

---

## 5. 边界

**收**：兼容 `0.2.x`、能 `dsh plugin --profile <任意> add` 装进现有 profile、且改变了**人怎么用它**（入口 / 首屏 / 默认值 / 身份 / 界面 / 分发 / 上手路径）、有可复核的影响力证据。

**不收**：纯能力增强（多一个工具、多一个 provider）、只支持 `0.1.x` 的样本、目录里查不到也拿不到任何计量的条目（除非机制独特且写明理由）。

**不碰**：换表层 / 自带宿主的样本 → [`shell`](../shell/README.md)；上游代码本身的建议 → 协作册 / `lever-draw-limit` / `lever-prove-output` 三个方向。本 lever 只写"下游把插件装进别人的产品里，装出了什么"。

**共享文件只读**：`00-map.md`、`horizon.md`、`leverage/README.md`、`data/` 由别的会话维护，本线只调用、不写。

---

## 6. 计量口径

- ★ / npm 下载：2026-12-19 按 `_digested/_data/health.md` 与 `live-2026-12-19.json` 刷新重叠及新增样本，未覆盖项沿用 **2026-10-31 统一重采**（快照存 `../_证据/指标快照-2026-10-31.json`）；仓库自带 `data/*.json` 的 2026-08-19 快照只作历史对照。
- **两种口径不可互证**：★/下载按 GitHub URL 映射；GitHub API 是另一套时点。引用时写明用的是哪一种，并带日期。
- **不做全库计数**：名单在涨，`N / 总数` 没有稳定真值；「少见 / 唯一」只写人工回读判断，标 `[OBS]`。
- **已知偏差**：① 插件目录**只收能 `dsh plugin add` 的东西**，桌面壳 / 手机 App 不在其中 → 按目录看会系统性低估 2/7 层；② 短名召回差（`TUI`、`dock`）；③ 下载量含 CI 与镜像，不等于用户数。

---

## 7. 每张卡的固定骨架

```
它想干什么 / 为什么值得借鉴 ← 意图 · 意义 · 用户价值 · 表达(界面与交互)；在 0 之前
0 一页速览        ← 想抄的人先读这 20 行
1 它在产品里的位置  ← 七层坐标 + 它到底改了什么
2 机制(可照抄)    ← 数据从哪来 / 关键属性的形状 / 算法 / 阈值
3 体验
4 证据与边界      ← 数字口径、明星引用、已知偏差
5 借鉴食谱表      ← 问题 → 照它做 → 要改的地方 → 抄错的后果
6 失效条件与降级
7 开放问题
```

**`5` 是这张卡的产出物**,其余各节都是为它服务的举证；**开头的「它想干什么」回答「凭什么让人想看下去」**。若某卡没有 `5`,按本 README §1 的判据视为未完成。

---

## 8. 待办

- [ ] 第二梯队的 `6`/`7` 类候选：`shaobeichen/dsh-pocket`（10,411 下载）、`THEWOLFWALKER/dsh-notifier`（6,677）、`ysr666/dsh-vision-router`（21,679）、`Anionex/dsh-vision-toolkit`（17,248）——先判断它们是否**改变了交互契约**，只加能力的不成卡
- [ ] `3` 类第二张候选：`feibi-mochi/deepseek-harness-control-center`（2,066 下载）
- [ ] `4` 类已补两张（`42_环境搬家` / `43_会话搬家`）；**仍未成卡的两条支线**：①「就地索引」（`vshulcz/deja-vu`，★1,342 / DSH 包 `dsh-deja` 月 6,089，先判它算 4 类还是 7 类）；②「引导推荐」（`dsh-bootstrap` 仍是观察样本，★1/763 不过门槛）
- [ ] `5` 类已补第二张（`52_装坏自愈`）；后续候选 `omnimux-ai/omnimux-client#omnimux-market`（打破 `dsh-market` 单一市场垄断）与 `sjh9714/dsh-win32`（★151 / 月 4,721，Windows-only）

**搬到 shell 侧的待办**（口径外产品、证伪样本）见 [`../shell/README.md`](../shell/README.md) §5。
