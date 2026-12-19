---
title: "安装面：装前看形状、装后审权限与真回滚"
domain: draw-limit
kind: card
positioning: "安装面：事前看「组合形状」，事后核查高权限自救工具的原地改写、窄回滚与 safeMode 代价。"
takeaway: "组合形状四规则 + 判据选择法 + 自救工具边界审计（警惕原地补丁与无锁改写）。"
read_when: "要做装前审计/升级回滚；或评估安装面自救工具的权限面与真回滚边界。"
status: observed
updated: 2026-12-19
---
# 08 · 安装面:事前审计「组合特征」,事后审清「可逆性工具自身的权限面」

> **状态**:`observed`(双样本源码均已核) · **基线**:DSH `0.3.0-rc.4` · 名单 @ `edb224dca` · **样本**:`BotonJ/dsh-plugin-sentinel@3dcff7a125d7151f2b75a8962c65425d0d9aa0b8`(源码 `src/*` 已核)+ `Noob-stupid/dsh-plugin-gating-hub@23167976a4f806ffc74dfbe2a1784365eb1880b3`(源码 `lib/server/*` 已核，另对照 `_digested/view_tools/toolchain-meta/01-gating-hub.md` @ `3d25799572058813cb0c9eaceb992e231e142b98`)
> **坐标**:`BotonJ/dsh-plugin-sentinel@3dcff7a125d7151f2b75a8962c65425d0d9aa0b8`(仓库 **0.1.0** · ⚠️ npm 同名包属于 `dushaobindoudou`,勿混)+ `Noob-stupid/dsh-plugin-gating-hub@23167976a4f806ffc74dfbe2a1784365eb1880b3`(npm `@noob-stupid/dsh-plugin-console` **0.5.98**; `3d257995` 为 0.5.110)
> **一句话**:安装面没有运行期沙箱可用，只有两个动作：**装之前看「组合形状」**，和**装坏之后退回去**。但源码复核 `gating-hub` 给出了本域最锋利的反照：**在宿主未提供受控运维 API 时，“做可逆性的工具”自己往往会膨胀成直接原地改写宿主与第三方源码的高权限控制面——README 里的“自动回滚 / 只禁确证行”在源码里窄得多，且带全量 `safeMode` 杀伤面。**

## 1. 命题

> 在安装面,「防灾难」等价于**降低不可逆性**,而不是**提高预测准确率**。因为插件的真实行为在安装前不可判定(生命周期脚本、原生模块、patch 层改写),所以任何「我会判断它安不安全」的声称都必然有假阴性;而「我能退回上一版」在失败时仍然成立。**生态里做得最好的那个,把这两件事分开做了。**

可证伪点:若存在一个安装前扫描器,能在不执行代码的前提下判定任意插件的安全性(而非风险特征),命题不成立。

## 2. 杠杆点

| 样本 | 位置 | 阶梯级 | 它在这一层做什么 |
|---|---|---|---|
| sentinel | 安装**前**:读 tarball | 7(市场/协议) | 静态审计源码与 manifest,给 `pass / review / block` |
| gating-hub | 安装**后**:原地改宿主/他仓源码 + 升级/回滚 + 隔离 | 7(市场/协议) | **源码实核**：无宿主 API 写入 `cordis.patch.yml`/`dsh-app-boot`/他仓源码；窄树损自动回滚；无肇事者退入 `safeMode` 关全部第三方行 |
| 两者共同依赖 | `plugin_manager` 的安装流程 | 7 | 官方只强制**版本兼容**与**构建脚本批准**(且批准不核实对话)；`0.3.0-rc.4` 的 `dsh-atomic-write` 提供 `withFileLock`，但 `gating-hub` 未用跨进程锁 |

**强制点可命名**:sentinel 是**装前静态审计**（人可不看，不拦截运行态）;gating-hub 对宿主的写入是**无 API 中介的直接文件改写**（`cordis.patch.yml`、profile `package.json`、`.agent-presets`、已装第三方插件源码与 `@deepseek-ai/dsh-app-boot/lib/index.js`），它本身就是进程内权限最高的控制面。

## 3. 机制

### 3.1 组合特征:单看每一项都合理,合起来才是形状 `[CAT]`

sentinel 的规则分四组,其中第三组是全部价值所在:

```js
COMBO_RULES = [
  { id: 'COMBO-EXFIL-SECRETS',  requires: ['JS-READ-ENV|STR-SENSITIVE-PATH', 'JS-IMPORT-NET|JS-NET-CALL'] },
  { id: 'COMBO-DECODE-EXEC',    requires: ['STR-LONG-OPAQUE', 'JS-EXEC-EVAL|JS-IMPORT-VM'] },
  { id: 'COMBO-SHELL-EXFIL',    requires: ['JS-EXEC-CHILD-PROCESS|JS-IMPORT-CHILD-PROCESS', 'JS-IMPORT-NET|JS-NET-CALL'] },
]
```

它自己的解释写得比规则更值钱:

> 单独可解释的能力,**组合起来才是形状**。读凭据 + 能外发 = 凭据窃取的标准形状,**与意图无关**。

**这条是安装面唯一可用的判据**:意图不可判定,形状可以。「Web 搜索插件需要联网」是合理的;「Web 搜索插件需要读 `process.env` 并联网」就是另一种东西。

配套的还有两类「配置层」规则:

| 规则 | 严重度 | 为什么 |
|---|---|---|
| `PKG-LIFECYCLE-SCRIPTS`(`preinstall` / `install` / `postinstall` / `prepare` / `prepack` / `prepublish`) | critical | 安装即执行,扫描器读的是**装前**的包,脚本还没跑 |
| `PKG-NO-DSH-BUNDLE`(声明是插件却没有 `dsh.bundle`) | medium | 「装上了但不会作为插件加载」是常见误解,也是伪装空间 |
| patch 行关键字受保护(`sandbox` / `approval` / `permission` / `guard` / `policy` / …) | — | `!!js`、`disabled: true` 能让一整行沙箱/审批**静默失效** |

### 3.2 评分与阈值:把「严重度」折成一个可解释的数 `[CAT]`

| 级别 | 权重 | 判定 |
|---|---|---|
| critical | 10 | 任一 critical,或总分 ≥ 10 → **block** |
| high | 5 | 任一 high,或总分 ≥ 5 → **review** |
| medium | 2 | — |
| low | 1 | — |

阈值是**绝对值**(10 / 5),不是百分比。好处是**可预测**:加一条 critical 规则,所有命中它的包立即 block,不需要重算基线。代价是规则权重需要人工维护——但这是**安装面唯一能保持可解释的算法**。

### 3.3 零自攻击面:它自己不能成为新的风险 `[CAT]`

README 自述的四条,逐条都是「用它要防的那类能力」的反面:

- 无依赖、无构建脚本;
- **纯 JS 在内存里解 tar,不落盘**(恶意 tarball 的路径穿越没有落点);
- 不起子进程(`child_process` 一次都没用);
- 词法处理会剥离注释与字符串,**但保留 `${}` 插值**——因为插值里的代码是真会跑的。

**最后一行的取舍值得单独记**:剥离字符串会漏掉模板插值里的动态执行;保留插值会引入误报。它选了**保留**,即「宁可误报」。这与 04 卡(危险守卫)的「判不了就拒绝」是同一条原则的不同表达:**在安装面,假阴性比假阳性贵得多。**

它自己声明的边界也诚实:**不是完整 AST,不具对抗完备性**——退化的写法(动态 `import(变量)`、拼接的 `require`)能绕过。

### 3.4 可逆性的真相：`gating-hub` 源码与 README 的四处关键落差 `[SRC-TARGET]`

上一版仅读 README 把 `gating-hub` 概括为“先建退路、失败自动全树回滚、只禁确证证据行、绝不杀进程”。按锁定提交 `23167976a4f806ffc74dfbe2a1784365eb1880b3`（并与 `_digested/view_tools/toolchain-meta/01-gating-hub.md` 的 `3d257995` 核对一致）逐文件复核源码后，真实机制包含四处必须点明的**高权限与窄触发边界**：

| 维度 | 源码实核行为（`23167976` / `3d257995`） | 源码坐标 | 为什么必须写清 |
|---|---|---|---|
| **① 原地补丁宿主核心文件** | `applyFrameworkTolerancePatchOnce()` 直接定位并**原地修改 `@deepseek-ai/dsh-app-boot/lib/index.js`**，往 `parsePatchList` 注入 `tryDropEmptyArrayPlaceholder` 容错补丁（留 `.bak-issue5`）；另无 DSH API 直接拼写 `cordis.patch.yml`、profile `package.json` 与 `.agent-presets`，**无跨进程文件锁** | `lib/server/domain/framework.js:59-115` | 它不是在“沙箱/API 之内做保护”，而是直接改写宿主引导代码；与官方 `dsh plugin add` 并发写 `cordis.patch.yml` 存在竞态 |
| **② 原地重写其他已装插件源码** | 契约预检的 `applyFormatPatch()` 对上报的已装第三方插件与 `.agent-presets` **原地改写 JS 源码**（把 V3 `kind: 'plugin'` 改写成 `'plugin:<name>'`，留 `.bak-preflight-*`）；手写 `maskComments()` 不认正则字面量（如 `/'/u` 后的注释里写 `kind: 'plugin'` 会被误判为 blocker 并改写），且重写**不看目标版本** | `lib/server/domain/format-scan.js:112-136,172-221,358-415` | “预检适配器”实际持有修改其他第三方插件源码的写权限；`rules.json` 只是人读登记册，非执行引擎 |
| **③ 自动回滚仅限窄“框架树损坏”标记** | 升级拉起失败时先跑最多 3 轮隔离；**只有失败输出命中 7 条窄框架树损坏字符串**（`Cannot find package`、`ERR_MODULE_NOT_FOUND`、`MODULE_NOT_FOUND`、`Cannot find module`、`ERR_PACKAGE_PATH_NOT_EXPORTED`、`找不到 dsh 的 bin.js`、`package.json 不存在`）才触发自动回滚，其余一律保留升级后框架并降级为手动命令 + 人工点回滚 | `lib/server/domain/framework-relaunch.js:56-64,137-156,421` | README 易被读成“拉起失败即自动全树回滚”；实为极窄白名单（端口占、秒退无日志等一律不自动回滚）；且一键升级/回滚生成 PowerShell + `schtasks`，**非 win32 返回 501、Electron 桌面端返回 409**，扁平安装树跳过 `.pnpm` store 镜像会导致一键回滚不可用 |
| **④ 找不到肇事者即 `safeMode` 停掉全部第三方行** | 常驻证据禁用（`auto-disable.js`）确实只认三种确证证据并先落 `safe-boot` 快照；但在**升级拉起失败隔离链**中，当 `planQuarantine()` 未匹配到明确肇事者（`presets.length === 0 && rows.length === 0`）时返回 `safeMode: true`，PowerShell 会**把当时所有第三方行一次性追加 `disabled: true` 写进 `cordis.patch.yml`**，并把故障预设原地改名为 `.broken-<ts>` | `lib/server/domain/quarantine.js:94-128` · `lib/server/routes/framework-upgrade.js:580-635` | 救得回服务，但直接推翻了“无确证证据绝不动任何行”的宣传句；用户重启后会看到全部第三方插件突然消失 |

**附加安全面边界（同样经源码复核）**：
- 其 `/plugin-console` HTTP 路由仅用自写 `isLoopback` + `Host`/`Origin`/`Sec-Fetch-Site` 校验（`lib/index.js:107-122`），**未接入 DSH `0.2.3+` 宿主 `connection.requestRejection` / `auth: "required"`**；
- 市场索引指向自己仓库可变指针 `marketplace/index.json@main`（无摘要/签名校验），搜索富化并行竞速调用 `gh` CLI（可能消耗用户本机 GitHub 凭据）。

**但这不否定它可借鉴的工程资产**：先验 `lib/bin.js` 存在才建回滚点（`framework-upgrade.js:173-189`）、先写 `compat-pending.json` 读回核实才删原隔离记录（`quarantine.js:137-190`）、禁用前落 `safe-boot` 快照并给离线恢复脚本 `scripts/safe-boot.mjs`（`safe-boot.js:207-280`），以及 §3.5 的闭包判据——**正确的读法是拆走它的状态机与离线自救原语，拒绝它的“原地改宿主与他仓源码”权限膨胀。**

### 3.5 判据要选对:「目录空不空」vs「依赖闭包能不能解析」 `[CAT]`

真机事故(2026-10-14):框架包被掏空 + 三个包成了空目录 ⇒ 54 个插件 import 失败 ⇒ 进程退出 1。它的诊断工具用的是**闭包判据**:

- 按「目录空不空」粗扫:误报 **237** 个;
- 按「依赖闭包能不能解析」:精准通过 **287** 个包。

`--repair` 从**本地 npm 缓存**按 lock 的 integrity 装回,**不联网、不猜版本**,lock 里没有的包如实报 `no-lock-entry`。修完**不重启服务**——让人自己重启。

**这一节是本卡最好的方法论样本**:同一个故障,换一个判据,误报从 237 降到 0。「安全工具的质量,一半在判据选择上」,而判据选择不是靠更努力,是靠**先问「这个判据对哪种失效形态免疫」**。

## 4. 样本(对照)

| 样本 | 时点 | 能防 | 不能防 |
|---|---|---|---|
| sentinel | 装前 | 生命周期脚本、动态执行、凭据外传组合、patch 越权 | 退化写法、运行时下载的二次载荷 |
| gating-hub | 装后 | Windows 升级前备份/窄树损回滚、常驻证据禁用、离线闭包诊断 | 恶意“正常工作”插件；非 win32 / Desktop 升级通道；**自身原地改宿主 `dsh-app-boot` 与他仓源码构成新的最高信任面** |
| 官方 `plugin_manager` `[DSH]` | 装时 | 版本兼容;**构建脚本批准**(自述「不核实对话」) | 内容审计 |
| `dsh-permission-rules` `[CAT]` | 运行期 | 运行期动作 | 安装面 |

**四者拼起来才是一条链**:官方管「版本对不对」,sentinel 管「像不像坏东西」,gating-hub 管「坏了退得回去」,运行期插件管「跑起来之后碰什么」。**没有任何一环能单独称为「安装面安全」。**

## 5. 标杆

主样本 **sentinel**（装前零自攻击面 + 组合形状），对照与反照样本 **gating-hub**（装后可逆性资产 + 无宿主 API 下的高权限反例）。

| 必答项 | 内容 |
|---|---|
| **代表什么典型** | 安装面的两极：`sentinel` 代表**零自攻击面的装前形状判定**；`gating-hub` 代表**装后可逆性状态机及其权限膨胀代价** |
| **为什么选它** | `sentinel` 过 **C + G**（源码实核组合规则与零依赖内存解 tar）；`gating-hub` 过 **B 替代 + C + D + E**（自述接管插件与升级面，源码揭露其原地改写 `dsh-app-boot` 与第三方源码、窄回滚与 `safeMode` 停全行，构成“安全工具自破边界”的真实对照） |
| **影响力多大** | gating-hub:npm `@noob-stupid/dsh-plugin-console` 月下载 15,638(2026-10 锚点) / **21,968**(2026-12-19 实时),星标 139(2026-12-19),扩散 0。sentinel:⚠️ npm 同名包属于 **`dushaobindoudou`**（423 归那个包）；`BotonJ/dsh-plugin-sentinel`（0.1.0）未发布 |
| **主要特点** | `sentinel`：①四条组合形状 + 绝对阈值 ②纯 JS 内存解 tar、无依赖、无 `child_process` ③保留 `${}` 插值宁可误报。`gating-hub`：①升级前全树 checkpoint 校验 `lib/bin.js` ②常驻证据禁用前写 `safe-boot` 快照并配离线脚本 ③依赖闭包判据（误报 237→0）④**同时原地补丁 `dsh-app-boot`、改写第三方插件源码、升级拉起失败无肇事者进 `safeMode` 停全量第三方行** |
| **代价与失效条件** | `sentinel`：①非完整 AST，动态 `import(变量)` 可绕。`gating-hub`：①**无 API 中介直改宿主引导代码与他仓源码**，无跨进程锁 ②`format-scan.js` 注释掩码遇含引号正则会误改且不看目标版本 ③自动回滚仅限 7 条树损坏字符串，且一键升级/回滚仅支持 Windows PowerShell（非 win32 501 / Desktop 409）④无肇事者时 `safeMode` 一次性禁用全部第三方行 ⑤控制台跑在 dsh 内，起不来时依赖离线脚本 ⑥`/plugin-console` 未接宿主 `0.2.3+` 路由准入 |
| **证据级别** | `[SRC-TARGET]`(`sentinel@3dcff7a1`、`gating-hub@23167976` 另对照 `3d257995`)+ `[SRC-DSH]`(`0.3.0-rc.4`);状态 `observed` |

## 6. 体验

**人看到的**:sentinel 给一份分级报告(`建议拒绝安装` / `安装前需人工审查` / `存在低风险特征`),每条带文件与行号;gating-hub 给一张卡片(检测更新 / 升级 / 回滚)、一个实时进度窗、以及每次自动禁用后的一条**可读恢复命令**。

**模型看到的**:基本什么都看不到——这两者都**不向模型上下文注入内容**。它们的消费者是**人**,不是 agent。

**这条不对称值得注意**:运行期的插件(02–07)都在给模型写拒绝理由,安装面的插件在给人写报告。**同一句「安全」,对模型是「别重试」,对人是「你可以决定」。**

## 7. 失败模式(具名)

| 失效条件 | 后果 | 方向 |
|---|---|---|
| sentinel 遇到退化写法(动态 import、拼接 require) | 漏报 | fail-open(自陈) |
| 扫描超限文件(`maxFileKb`) | 标记为「不可审查」并计入 review | fail-safe |
| tarball 里没有可审文本 | `review`(而不是 pass) | **fail-safe** |
| gating-hub:控制台未加载(dsh 起不来) | 面板门控全部失效，只能靠离线脚本 `scripts/safe-boot.mjs` / `fw-preflight.mjs` | 结构性缺口 |
| gating-hub:原地补丁 `dsh-app-boot` 或改写第三方插件源码 | 污染安装树；含单引号正则触发注释掩码误改写；升级后宿主补丁被覆盖 | **高权限自改面** |
| gating-hub:拉起失败但未命中 7 条树损坏字符串 | **不自动回滚**，停在“保留新树 + 手动命令” | 窄回滚边界 |
| gating-hub:升级隔离未匹配明确肇事者 | 触发 `safeMode`，**一次性禁用全部第三方行**，预设改名 `.broken-<ts>` | 可恢复但强冲击 |
| gating-hub:非 Windows / Electron 桌面端 / 扁平安装树 | 一键升级返回 501/409；扁平树跳过 `.pnpm` store 镜像导致一键回滚不可用 | 平台/布局边界 |
| gating-hub:与官方 `dsh plugin add` 并发改 `cordis.patch.yml` | 无跨进程锁（未用 `dsh-atomic-write` `withFileLock`），可能产生重复装配或写覆盖 | 并发竞态 |

## 8. 评估清单

1. 它的判据是「有没有危险 API」还是「**危险 API 的组合形状**」?
2. 它自己用了它要防的那些能力吗(子进程、网络、落盘、构建脚本)?
3. 阈值是绝对分还是百分比?加规则时会发生什么?
4. 「不可审查」的输入(超限、加密、无可读文本)会得到什么裁决?
5. 失败时它**动了什么**?动之前有没有回滚点?
6. 自动修复有没有「证据门槛」?没有证据时是修还是不动?
7. 判断「包坏了」用的是哪个判据?这个判据对哪种失效形态免疫?
8. 它自己坏了的时候,还有哪条路能救?

## 9. 能搬走的东西:装前审计与装后可逆的模板

> 这一节是**设计借法**。左边是一份可以照抄的规则清单,右边是一套可以照抄的自救流程。

### 9.1 组合特征:直接可用的四条形状

不必从零设计规则,**先抄这四条**(它们覆盖了绝大多数真实恶意插件的行为形状):

| 形状 | 组成 | 为什么它是形状而不是意图 |
|---|---|---|
| **凭据外传** | (读环境变量 **或** 触碰敏感路径) **且** (能联网) | 读凭据合法,联网合法,**两个一起**就只能是为了外传 |
| **解码执行** | (长的不可读字面量) **且** (`eval` / `vm`) | 混淆文本合法,`eval` 合法,一起出现就是载荷 |
| **Shell 外传** | (起子进程) **且** (能联网) | 同上 |
| **安装即执行** | manifest 里有 `preinstall` / `install` / `postinstall` / `prepare` | **扫描器读的是装前的包,脚本还没跑** |

**设计规则**:每条组合规则的 `requires` 里用 `|` 表达**或**,用数组表达**且**。这样一条组合规则就能覆盖若干种单规则的排列,不需要把每种组合都写一遍——**这就是「用少量组合规则替代规则爆炸」的具体做法。**

再加三条 manifest / 配置层规则,成本极低但命中率很高:

| 规则 | 严重度 | 检查什么 |
|---|---|---|
| `PKG-NO-DSH-BUNDLE` | medium | 声明是插件却没有 `dsh.bundle`——「装上了但不会加载」,也是伪装空间 |
| patch 行受保护关键字 | 高 | `cordis.patch.yml` 里出现 `sandbox` / `approval` / `permission` / `guard` / `policy` 行时,标为受保护 |
| `!!js` / `disabled: true` | 高 | 这两者能让**一整行沙箱或审批静默失效** |

**最后一行是两个具体的越权语法**:`!!js` 让你在配置里执行代码;`disabled: true` 让一行安全策略直接不生效。**审配置比审源码便宜得多,而收益往往更大**——因为配置能直接关掉防线。

### 9.2 绝对阈值 > 百分比(可解释性优先)

```
critical=10  high=5  medium=2  low=1
任一 critical  → block
总分 ≥ 10      → block
任一 high      → review
总分 ≥ 5       → review
```

**为什么用绝对值**:加一条 critical 规则后,所有命中它的包**立即 block**,不需要重算全生态的分布。百分比阈值在插件生态里几乎不可维护——**「分布」本身每时每刻在变。**

**可搬的口径**:安全评分用**绝对阈值 + 人工维护权重**,不要用「相对排名」。排名会随别人变好而变坏,而你的安全性不该取决于邻居。

### 9.3 「不可审查」必须落到 review,而不是 pass

| 输入 | 裁决 |
|---|---|
| 超出 `maxFileKb` 的文件 | `AUDIT-FILE-SKIPPED`(**info**,但计入 review) |
| tarball 里没有可审文本(纯二进制/加密) | **review** |
| 词法剥离后仍是动态拼接的 `import(变量)` | 已知不可判(自陈边界) |

> **原则**:「我没看到问题」和「问题不存在」是两件事。前者只能给 `review`,给 `pass` 就是把「没看」伪装成「安全」。

### 9.4 装后自救:五步顺序 + 自救工具的三条红线(照抄)

```
1. 只读预检    ← 先只读报告不兼容项；需要改写第三方源码时必须显式展示 diff，绝不默默原地改宿主
2. 建退路      ← 备份配置 + 全树回滚点，并**强制校验关键入口（如 lib/bin.js）有效**，校验不过取消升级
3. 加锁写入    ← 对共享的 cordis.patch.yml / package.json 走 `dsh-atomic-write` 的 `withFileLock` + 原子替换
4. 明确回滚面  ← 写清哪些失败自动回滚、哪些只停留在手动恢复（不要把“窄树损坏回滚”宣传成“任意失败回滚”）
5. 进程外逃生  ← 自救脚本必须零依赖、不联网、不依赖能启动的 DSH，且 `safeMode` 动作须留可一键恢复的快照
```

**顺序与红线同等重要**：先建退路再动手；更关键的是——**不要为了补宿主缺口而让一个插件直接原地改写宿主核心文件（`dsh-app-boot`）与其他插件源码**。一旦“安全运维工具”自己成了最高权限的无锁改写者，它就违背了本域 README 的第一条红线。

### 9.5 自动修复的三条铁律（对照源码修正后）

| 铁律 | 值得抄的源码原语 | 必须避开的坑（`gating-hub` 实核教训） |
|---|---|---|
| **区分「常驻证据禁用」与「紧急安全模式」** | 常驻门控只认三类可核证据（包全基准不可解析 / `file://` 缺失 / 启动日志点名），并先写 `safe-boot` 快照 | 升级拉起失败的 `safeMode` 会停掉**全部第三方行**——两套模式必须在 UI 与 README 里明确分开说，不能用前者的话术覆盖后者 |
| **永不碰宿主核心文件** | `@deepseek-ai/*` 与核心行永不禁用 | **绝不原地 patch `dsh-app-boot/lib/index.js`**，也不要用无 AST 的手写正则原地改其他插件源码 |
| **先写清账单并读回校验，再归档原记录** | `mergeQuarantineRecord` 先写 `compat-pending.json` 读回校验成功才删 `fw-quarantine.json`，每次留可读恢复命令 | 写 `cordis.patch.yml` 若不加跨进程锁（`withFileLock`），会与官方 `dsh plugin add` 发生竞态 |

### 9.6 判据选择的通用方法:问「它对哪种失效形态免疫」

样本的真机数据(2026-10-14 框架被掏空):

| 判据 | 结果 |
|---|---|
| 目录空不空 | 误报 **237** 个 |
| **依赖闭包能不能解析** | 精准通过 **287** 个包,**0 误报** |

**可搬的方法**:设计任何「检测坏了/没坏」的工具之前,先填这张表:

| 你担心它出问题的方式 | 哪个判据能看出来 | 这个判据会不会误报 |
|---|---|---|
| 文件缺失 | 存在性 | 会(可选依赖、平台差异) |
| 文件被清空但保留目录 | 目录为空 | 会(合法空目录) |
| **依赖链断裂** | **闭包可解析性** | 低 |
| 版本漂移 | lock 与 package.json 对照 | 会(可接受的漂移) |

**结论**:选判据不是选「最严格的」,是选「对你想防的那种失效形态免疫的」。**严格但误报高的判据会被用户学会忽略**,那比没有判据更糟。

### 9.7 零自攻击面:清单式自检

样本自述的四条,可以直接当你的上线检查表:

- [ ] 无依赖(或者依赖数量被刻意压到最低);
- [ ] 无构建脚本(别人装你时不执行任何东西);
- [ ] **在内存里解析归档,不落盘**(恶意归档的路径穿越没有落点);
- [ ] 不 import `child_process`;
- [ ] 词法处理**保留 `${}` 插值**(插值里的代码是真会跑的)。

**最后一条是一个真实的取舍**:剥离字符串会漏掉模板插值里的动态执行,保留插值会引入误报。它**选了保留**——即「宁可误报」。这与 04 卡「判不了就拒绝」是同一条原则。

> **一条可搬的判据**:在安装面,**假阴性比假阳性贵得多**。误报让人多看一眼,漏报让人装进木马。

## 10. 开放问题

- [ ] 组合特征的**假阴性**没有被公开测量。要评估它,需要一批恶意包做基准——生态里目前没有。
- [ ] gating-hub 的自动禁用是「修复」还是「治疗症状」?它禁掉的是不兼容的插件,不是坏插件。
- [ ] 安装面的两道门都依赖「人看报告」或「有确证证据」;有没有可能做成**默认拒绝 + 白名单**?那样会不会把生态变成封闭市场?这条与 `lever-reshape-product` 相邻,但失效数据归本域。
- [ ] 组合特征的四条形状已经足够稳定,能否做成**跨插件共享的规则集**?目前每家都各自维护一份。

---

## 证据与边界

> 核对时点 2026-12-19；宿主固定 `@deepseek-ai/dsh@0.3.0-rc.4`；样本固定 `BotonJ/dsh-plugin-sentinel@3dcff7a125d7151f2b75a8962c65425d0d9aa0b8`（v0.1.0）与 `Noob-stupid/dsh-plugin-gating-hub@23167976a4f806ffc74dfbe2a1784365eb1880b3`（v0.5.98，并对照 `_digested/view_tools/toolchain-meta/01-gating-hub.md` 锁定 `3d25799572058813cb0c9eaceb992e231e142b98` v0.5.110）。

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| `0.3.0-rc.4` `dsh-app-boot` 启动时校验 `engines`/`peer` 兼容与必需插件激活；`dsh-atomic-write` 提供 `withFileLock` 跨进程锁，但 `dsh-plugin-manager` 仍不做代码内容审计 | `[SRC-DSH]` | `dsh-app-boot/lib/index.js:1482,5584,5785`；`dsh-atomic-write/README.md:43-85`；`dsh/lib/plugin-Faq1Np55.js:91` | 版本豁免不授权构建脚本；git/tarball 仍需拉取后判定 |
| `sentinel@3dcff7a1` 定义 4 条组合规则（`COMBO-EXFIL-SECRETS` 等）、`PKG-LIFECYCLE-SCRIPTS` / `PKG-NO-DSH-BUNDLE`、`maxFileKb: 256`、零依赖内存解 tar | `[SRC-TARGET]` | `src/rules.js:40-59,157-205`、`src/audit.js:12-21`、`src/index.js:37,61-65`、`src/tarball.js` | 非完整 AST，动态 `import(变量)` 可绕过 |
| `gating-hub@23167976` 原地补丁 `dsh-app-boot/lib/index.js`（留 `.bak-issue5`），原地改写已装第三方插件源码（`format-scan.js`），拉起失败仅命中 7 条 `TREE_DAMAGE_MARKERS` 才自动回滚，无肇事者进 `safeMode` 禁用全部第三方行 | `[SRC-TARGET]` | `lib/server/domain/framework.js:59-115`；`lib/server/domain/format-scan.js:112-136,172-221,358-415`；`lib/server/domain/framework-relaunch.js:56-64,137-156,421`；`lib/server/domain/quarantine.js:94-128`；`lib/server/routes/framework-upgrade.js:580-635` | 另在 `3d257995`（v0.5.110）复核同结构仍成立；未在 Windows 真机运行生成的 PowerShell 升级/回滚脚本 |
| “在安装面，可逆性优于预测，但自救工具自身权限面必须受约束” | `[OBS]` | 本章源码反照归纳 | 经验判断；若上游补齐受控运维与回滚 API，插件侧直接改树将彻底失去正当性 |

**未验证**：`gating-hub` 生成的 Windows PowerShell `robocopy`/`schtasks` 实机回滚成功率、以及 `sentinel` 在真实恶意样本集上的假阴性率，均 `[OPEN]`。
