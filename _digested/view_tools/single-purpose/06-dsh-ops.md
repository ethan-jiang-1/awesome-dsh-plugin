---
kind: card
domain: tools
subcategory: single-purpose
repo: T-Auto/dsh-ops
commit: 1b6c50d1fd06891150279f28fad0c62922aaa9d5
evidence: 3
status: active
asof: 2026-12-19
npm: dsh-ops
---

# dsh-ops — Rust 能力沙箱文件工具链 + Windows 受限 Bash IPC 运行时

> 证据等级:★★★(源码级;`T-Auto/dsh-ops@1b6c50d1fd06891150279f28fad0c62922aaa9d5`,v0.5.10,2026-12-18)。
> 数据截止 `edb224dca`(2026-12-19)。⚠ 2026-08-19 历史边车无记录(`—`,建仓于 `2026-10-08`);2026-12-19 实时全量快照为 **6,456★ / 259 forks**(原生仓,pushed `2026-12-19T04:33:04Z`,为全注册表 `tools` 类原生第 1 名、全库原生第 10 名);npm 包名 `dsh-ops`,2026-12-19 live 快照暂未录入其月下载(`—`,待 `live_probe.py` 补采)。

![dsh-ops 一图总览](06-dsh-ops.svg)

## 它替谁解决什么问题

**给在 Windows(以及 Linux/macOS)上用 DSH 做代码仓高强度读写检索、受够了原生文件/搜索工具来回多轮烧 token、又在 Windows 受限沙箱下跑不通 Git Bash 的个人与工程团队开发者。** 现在的笨办法有两种:要么忍受默认单文件读取/多次工具调用与 Windows 下 `pwsh` 语法错配,要么为了跑通 Bash 直接把会话切到 `danger-full-access` 放弃沙箱隔离(因为 MSYS2 在 DSH Windows 受限令牌下重开信号管道会直接报 Win32 error 5 / `0xC0000142`)。

`dsh-ops` 在不绕过 DSH 权限体系的前提下提供了两套本地执行面:一是跨平台零 `unsafe` Rust 原生工作进程 `dsh-ops-worker`(打包 16 个带 CAS `revision` 校验的有界文件/搜索/DOCX/PDF/CSV/批处理工具与溢出分页结果仓),把高频多文件读、批量字面替换、文档读取与 PTC 批处理压进单次受限调用;二是 Windows 专用受限 Bash 兼容层(对私有 MSYS2 副本做只改导入表名称的 PE 重定向 + C++ IPC 代理 DLL,或使用原生 Niubash),同时默认隐藏重复的官方文件/pwsh 工具并把 PowerShell 保留给宿主管理。

## 适用面:谁该用、谁别用

- **适合**:在 Windows x64、Linux x64 或 macOS (arm64/x64) 上高频读写中大型代码仓、希望用带 CAS 版本校验与凭据围栏的 Rust 工具集降低工具往返与输出膨胀的开发者;在 Windows 受限模式(`read-only`/`workspace-write`)下仍需要运行 Bash 工具链、但不想切到 `danger-full-access` 的个人与小团队。
- **不适合**:运行在旧版 DSH(`0.2.2` 及以下)或旧版 Node(`<= 24.22.2` 如 Node 20/22 LTS)的环境——`package.json:282-285` 严格要求 `node: ^24.22.3 || >=26.13.1` 与 `dsh: >=0.2.3-0 <0.3.0-0 || >=0.3.0-0 <0.3.1-0`,启动期还会主动做版本地板校验(`src/adapter/dsh/host-floor.ts:33-40`);处于非 x64/arm64 架构(如 Windows arm64 或 Linux arm64,`src/execution/runtime.ts:10`)的机器;合规策略禁止任何预编译二进制或本地 PE 导入表重定向机制的封闭终端;或者期待“自带完整 PowerShell 7 发行版”的人(v0.5.10 已将 PowerShell 交由宿主管理,仅通过可选伴侣包或宿主 `pwsh` 集成)。
- **前置条件**:支持平台(`win32-x64`/`linux-x64`/`darwin-arm64`/`darwin-x64`) + Node `^24.22.3 || >=26.13.1` + DSH `0.2.3` 或 `0.3.0` 系列;安装带预构建 `runtime/` 的 npm 包 `dsh-ops`(源码检出须本地 Rust `1.88+` 执行 `npm run build:ptc` 编译 worker,绝不会自动联网下载可执行文件);Windows 受限模式运行 `ops_bash` 须先通过 `dsh-ops provision-shells --bash` 准备钉版 MSYS2 或 Niubash `v1.5.0` 载荷。

## 业务价值

- **能算清的**:
  - **工具面与安全契约可核对**:20 个 `ops_*` 工具(16 个 Rust 文件/文档/结果工具 + `ops_bash` + `ops_batch`/`ops_load_sdk` + `ops_discover_tools`)全部经由 `ctx.subprocess` 与 DSH `sandboxPolicy` 驱动,内置 `denyCredentialReads` 路径围栏(默认连 `danger-full-access` 下也拦截 `~/.ssh` / `~/.aws` / `.env` / `.dsh/.credentials.yml` 等 13 类凭据路径与 4 类私钥/凭据文件名模式,`src/credential-policy.ts:34-65`);Rust 核心 10 个 crate 强制 `#![forbid(unsafe_code)]` 并基于 `cap-std` 能力目录句柄打开工作区(`native/Cargo.toml:23`、`native/src/lib.rs:1,28`)。
  - **高增长原生声量与高测试密度**:2026-10-08 建仓仅两个多月,2026-12-19 实测达 **6,456★ / 259 forks**,位列全注册表 `tools` 类原生仓第 1 名、全库原生第 10 名;仓库含 `test/` 363 文件 **61,911 行**测试(对应 TS 源码 36,944 行 + Rust/C++ 原生源码 51,251 行)。
  - **明确的双向联动信号**:全注册表 `data/plugins/` 文本检索命中 `xinspark/dsh-win-pwsh7`(在其自述与 `dsh-ops` 自身的 `src/settings/companion.ts:7` 中双向适配),另见同脉络工具 `IsaacHuo/dsh-ops-pro`(OPS-PTC 扩展运行时)与 `Willmylife/dsh-ops-lite`(轻量预设)。
- **只是预期**(推断,本卡未实跑 `bench:ab`):仓库虽自带 `bench/` 对比框架并宣称减少 token 消耗,但实际单任务 token 节省比例、Rust 索引缓存命中率及多仓延迟改善幅度因代码仓与模型而异,本卡未做端到端基准实测。

## 一屏事实

| 项 | 值 |
|----|-----|
| 条目 | `T-Auto/dsh-ops`([registry](../../../data/plugins/T-Auto__dsh-ops.yml)),`tools` 类 |
| 自述与源码差异 | 注册表自述仍写「为 Windows 的 DSH 提供 bash、PowerShell 7 及 Rust 高性能工具」;源码 `v0.5.10` (`package.json:24`、`dsh-plugin.json:44`) 已扩展至 **Windows x64 / Linux x64 / macOS arm64 & x64**,且 PowerShell 改为由宿主管理(可选 `hidePwsh` 与 `dsh-win-pwsh7` 伴侣) |
| 星标与派生 | ⚠ 2026-08-19 边车无记录(`—`,建仓于 `2026-10-08`);2026-12-19 实时 **6,456★ / 259 forks**(pushed `2026-12-19`,全表 `tools` 类原生第 1) |
| npm 包与下载 | `dsh-ops@0.5.10`,MIT;2026-12-19 live 快照月下载 `—`(待 `live_probe.py` 按 frontmatter `npm:` 补采) |
| 扩散信号 | 未纳入 0009 `delta.py` ③b 固定跟踪词;全库检索 `dsh-ops` 命中 11 同名 + 1 描述(扣除 9 条无关 SSH/K8s 运维同名仓后,明确相关为 `xinspark/dsh-win-pwsh7` 双向伴侣、`IsaacHuo/dsh-ops-pro` 与 `Willmylife/dsh-ops-lite`) |
| 包形态 | 单行 `dsh.bundle.patch`(`cordis.patch.yml` 插入 `id: dsh-ops`, `name: dsh-ops`,带 5 个模式与功能开关段) + `dsh.client`(`platform: web`, `immediately: true`, 注入 5 个 client 包) + `dsh-plugin.json`(0.15 manifest) + CLI `bin/dsh-ops.mjs`;运行时仅 1 个 JS 依赖 `semver@7.8.6` |
| 代码规模 | `src/` 348 文件 **36,944 行** TS + `native/` 204 文件 **51,251 行** Rust/C++ + `test/` 363 文件 **61,911 行** + `docs/` 212 文件 44,746 行 + `scripts/` 27 文件 4,994 行 + `bin/` 8 文件 713 行 |
| 仓库 commit | `1b6c50d1fd06891150279f28fad0c62922aaa9d5`(2026-12-18,`Merge pull request #1271 from Thatgfsj-little/chore/release-0.5.10`) |

## 它到底是什么

**它不是一个薄壳工具集合,而是把“代码仓文件/文档操作 + 渐进式能力发现 + PTC 批处理 + Windows 受限 Bash 兼容层 + 宿主工具替换控制面”打包成单行组合根的本地执行运行时。** 整体分为四层:

1. **单行多模式装配根**(`src/index.ts:33-100`、`cordis.patch.yml:9-83`):一条 `dsh-ops` loader row 统一托管 `global` 总开关(`bash`、`hidePwsh`、`hideOfficialTools`、`dynamicTools`)、五个内建模式消费者(`minimal`/`standard`/`ptc`/`ops-ptc`/`cordis`)、按需注册的 `ops-ptc` 运行时 Agent Preset(`src/presets/ops-ptc/register.ts:33,50-54`,剔除 11 条重复官方工具行)、以及默认关闭的可选组件(`download-guard`、`panel`、`tui`)。
2. **Rust 能力沙箱工作进程**(`native/Cargo.toml`、`native/src/main.rs`、`native/src/lib.rs`):编译为单二进制 `dsh-ops-worker(.exe)`,采用 stdin/stdout JSON 协议(请求上限 2 MiB、进程内超时看门狗退出码 124),下挂 `ops-files`/`ops-search`/`ops-documents`/`ops-results`/`ops-batch`/`ops-index`(含 Win/Linux/mac 平台索引)等 10 个 crate。工作区以 `cap_std::fs::Dir` 能力句柄打开,读操作不写审计仓,写操作要求 `expectedRevision` CAS 校验并向 DSH 回发 `fs/observed` 事件与宿主 read-before-edit 表对齐(`src/execution/files.ts:63-81,238-244`)。
3. **Windows 受限 Bash 兼容层**(`src/bash-ipc.ts`、`src/bash-pe.ts`、`native/bash-ipc/`、`src/niubash/runtime.ts`):解决 DSH 受限令牌下 MSYS2 IPC 失败的底层痛点,支持「钉版 MSYS2 私有副本 PE 导入表重定向 + C++ 代理 DLL」与「钉版原生 Niubash `v1.5.0`」两条受限执行路径,且完整走宿主 `subprocess` 与 `approval` 单次提权链(`src/shells/approval.ts:27-41`)。
4. **插件设置与诊断客户端**(`src/client/index.tsx:41-158`):通过 `remote.$mount(RUNTIME_REMOTE)` 挂载 `opsSettings` 远程命名空间,在 `plugins.row.config`、`plugins.detail.section` 与 `conversation.hero.options` 渲染配置表单、运行时诊断卡片、向导与伴侣安装检测(受 `remoteAccess.whenAccess('pluginManager/listPlugins')` 门禁保护)。

## 怎么接进 DSH

- **Bundle 与版本地板**:`package.json:149-164` 声明 `dsh.bundle.patch: "./cordis.patch.yml"` 与 `dsh.client`(`immediately: true`, 注入 `dsh-api-gateway`、`dsh-client-ui-renderer`、`dsh-client-locale`、`dsh-client-ui-plugin-manager`、`dsh-client-ui-primitives`)。Host `apply()` 第一步即执行 `assertHostFloor(root)`(`src/index.ts:39`、`src/adapter/dsh/host-floor.ts:33-40`),与 `package.json` 的 `engines.dsh` 对齐(能探测出宿主版本且不在 `0.2.3`/`0.3.0` 范围即直接抛错退出,避免半加载故障;版本不可探测时 fail-open)。
- **工具发布与官方工具替换**(`src/official-tool-hiding.ts:37-191`、`src/policy.ts:48-111`):按当前会话所属 preset 作用域注册 `ops_*` 工具并在 `systemPrompt` 写入单一路由表(`order: 3250-3252`,仅列举当前会话真实可见的工具)。启用 `hideOfficialTools` 时,必须先验证每个待替换官方工具对应的 `ops_*` 对等工具已就绪且确由本插件发布,再通过 `tools.restrict({ deny })` 一次性屏蔽;任一对等工具缺失则撤销屏蔽并阻断该作用域,杜绝半屏蔽状态。
- **权限与沙箱边界**:
  - **文件工具**:绝不直接裸读盘绕过策略,而是每次调用实时读取 `ctx.get('sandboxPolicy').resolve({ session })`(`src/execution/files.ts:109-115`)→ 校验凭据路径围栏(`:126-143`)→ 校验 `read-only` / `workspace-write` 写根与会话私有临时目录(`:148-170`)→ spawn 前再次比对 `sameAuthority(current, policy)` 防止并发切权漂移(`:199-218`)→ 经 `ctx.subprocess.spawn` 启动 `dsh-ops-worker` 执行(`:224`)。
  - **Bash 工具**:`ops_bash` 同样走 `ctx.subprocess.spawn`(`src/shells/execution.ts:141-154`),模型请求提权(`sandbox_permissions: 'workspace-write' | 'danger-full-access'`)必须提供非空 `justification`,并经 `ctx.get('approval').request(...)` 逐次审批且永不缓存授权,审批返回后复核策略未变才放行(`src/shells/approval.ts:11-41`)。

## 关键实现

### 核心模块清单

| 模块 | 职责 | 源码证据 |
|---|---|---|
| `src/index.ts` (106 行) | 单行组合根:版本地板、结果缓存 GC、`ops-ptc` preset 注册、5 模式 + 自定义 preset 挂载 | `:33-99` |
| `src/execution/files.ts` (250 行) + `src/execution/runtime.ts` (123 行) | 策略解析、凭据围栏、写根校验、并发权威复核、`dsh-ops-worker` SHA-256 溯源校验与 `fs/observed` 回写 | `files.ts:109-246`, `runtime.ts:35-43,72-122` |
| `src/credential-policy.ts` (176 行) + `src/permissions.ts` (55 行) | 13 类凭据路径后缀 + 4 类正则文件名拦截(支持 `DSH_OPS_DENY_READ`)与统一拒绝词表 | `credential-policy.ts:34-65,119-137`, `permissions.ts:5-55` |
| `native/src/main.rs` (66 行) + `native/src/lib.rs` (133 行) | `#![forbid(unsafe_code)]` Rust worker 入口、2 MiB 预算、超时退出码 124、`cap-std::fs::Dir` 能力句柄与 10 crate 分发 | `main.rs:1,12-65`, `lib.rs:1,7-37,75-132` |
| `src/bash-pe.ts` (28 行) + `src/bash-ipc.ts` (603 行) + `native/bash-ipc/` | Windows 受限 MSYS2 私有副本 PE 导入表重定向(`kernel32→opsipc.dll`, `ntdll→opsnt.dll`)、4 个 IPC API 代理与世代隔离回收 | `bash-pe.ts:2-24`, `bash-ipc.ts:59-74,143-178,196-222`, `native/bash-ipc/README.md:8-32` |
| `src/niubash/runtime.ts` (200 行) + `src/cli/niubash-payload-manifest.json` | 钉版原生 Niubash `v1.5.0` 全树校验、argv0 face 生成与原子发布退避 | `niubash/runtime.ts:20-80`, `niubash-payload-manifest.json:1-10` |
| `src/shells/execution.ts` (191 行) + `src/shells/approval.ts` (41 行) | 经宿主 `ctx.subprocess` 执行 Bash、Electron `ELECTRON_RUN_AS_NODE` 适配、溢出账本与单次审批提权 | `execution.ts:17-27,75-190`, `approval.ts:11-41` |
| `src/official-tool-hiding.ts` (297 行) | 作用域级官方工具替换:先校验对等工具就绪再 `tools.restrict({ deny })`,失败回滚并阻断 | `:37-191` |
| `src/presets/ops-ptc/register.ts` (755 行) | 运行时注册紧凑 `ops-ptc` preset(剔除 11 条冗余官方工具行),随插件停用自动撤销不留悬空预设 | `:33,50-63` |
| `src/client/index.tsx` (158 行) | 挂载 `opsSettings` Remote、门控伴侣安装器、渲染行配置/诊断/向导/会话提示槽位 | `:41-158` |

### 关键数据流拆解

1. **受限 Rust 文件/搜索调用流**(`src/execution/files.ts:83-249` → `native/src/main.rs:34-66` → `native/src/lib.rs:7-37,75-132`):模型发起 `ops_edit_file` / `ops_grep` / `ops_read_files` 等调用 → `withCallBudget` 与 `resolveSessionDirectory` 确定会话 cwd → 读 `sandboxPolicy` 并过 `credentialPath` 拦截凭据路径 → `read-only`/`workspace-write` 写根核验 → 封入 ≤2 MiB JSON 信封(含 `deny_roots`、`write_roots`、`read_only`、`timeoutMs`)→ 通过 `ctx.subprocess.spawn` 启动经过 `provenance.json` SHA-256 校验的 `dsh-ops-worker` → Rust 侧用 `cap_std::fs::Dir::open_ambient_dir` 约束工作区句柄并分发到对应 crate → 超大输出由 `ops_results::spill` 落盘为 `ref://` 分页引用 → 返回 TS 后同步 `ctx.emit('fs/observed')` 刷新宿主 read-before-edit 表。
2. **Windows 受限 Bash 兼容流**(`src/bash-ipc.ts:59-178` → `src/bash-pe.ts:2-24` → `src/shells/execution.ts:124-155`):Windows `read-only`/`workspace-write` 模式下执行 `ops_bash` 时,若选定载荷为 MSYS2,先校验 `msys-2.0.dll`、`opsipc.dll`、`opsnt.dll` 与 `provenance.json` SHA-256 一致,复制到 `<DSH_HOME>/dsh-ops/bash-ipc/<identity>` 私有世代目录,仅改写副本 PE 导入表中的 DLL 名称指向代理 DLL(不动任何指令字节),再将私有 `usr/bin` 置入子进程 `PATH` 首位并通过 DSH `ctx.subprocess.spawn` 在受限令牌下运行;代理 DLL 仅在 Low restricted token 下为 4 个 MSYS 内部命名管道/共享节对象补加当前登录 SID 与 Low 完整性标签,使 MSYS 信号管道与多根并发正常工作而不削弱磁盘 ACL 隔离。若选定 Niubash `v1.5.0`,则直接校验整树元数据后走宿主沙箱执行,无需 MSYS DLL 重定向。

## 为什么它突出

- **极速跃居 `tools` 类原生榜首**:2026-10-08 建仓仅两月余,2026-12-19 实时达到 **6,456★ / 259 forks**,超越绝大多数老牌原生插件,成为全注册表 `tools` 类第 1 名原生仓与全库第 10 名原生仓。
- **把“系统级性能 + 严格沙箱合规”合二为一的工程密度**:在插件中同时落地 `#![forbid(unsafe_code)]` + `cap-std` 的 10-crate Rust 工作进程、默认连 `danger-full-access` 也拒绝的凭据路径围栏、与宿主 `fs/observed` 对齐的 CAS 写语义,以及不修改原始二进制与指令字节的 Windows MSYS PE 导入表代理层——且辅以 363 个测试文件(61,911 行测试代码)与独立 `dsh-plugin.json` 0.15 契约声明。
- **跨插件生态萌芽**:已与 `xinspark/dsh-win-pwsh7` 形成双向伴侣联动(`src/settings/companion.ts:7`),并衍生出 `IsaacHuo/dsh-ops-pro`、`Willmylife/dsh-ops-lite` 等同路线条目;与同子分类其余单点工具的横向对照见 [single-purpose/README.md](README.md)。

## 代价与边界

- **极窄的运行时版本窗口**:`engines.node: "^24.22.3 || >=26.13.1"` 排除了目前广泛使用的 Node 20/22 LTS;`engines.dsh` 锁定 `0.2.3` 与 `0.3.0` 系列且 `assertHostFloor` 会在不匹配时直接拒绝激活(`src/adapter/dsh/host-floor.ts:38-40`),宿主小版本跨线即需等插件跟发。
- **二进制打包与校验边界**:`dsh-ops-worker` 的 `provenance.json` 放在同一 `runtime/<target>/` 目录旁——代码注释明确指出这只能防止构建/版本错配而非防本地同用户恶意替换(`src/execution/runtime.ts:106-111`),防篡改仍依赖 npm 完整性校验;源码检出本地构建需要 Rust `1.88+` 工具链(Windows 重建 IPC 代理还需 MSVC + Windows SDK)。
- **Windows 受限 Bash 的安全声明边界**:`native/bash-ipc/README.md:30-32` 明确写明代理创建的 IPC 对象在同一 Windows logon 会话内可见,仅保持 DSH Windows 后端既有的 `partial` 隔离定级,并非升级到跨会话内核隔离;且自定义 `bashPath` 或系统 Git for Windows 在受限模式下会被 `EXECUTOR_UNAVAILABLE` 硬拒(`src/bash-ipc.ts:50-56`),只能在 `danger-full-access` 下使用;此外 `treeMatches` 热路径仅核对 `size/mtimeMs` 防意外漂移,不逐次重算 174 MB 全树哈希(`src/bash-ipc.ts:110-125,136-138`)。
- **受检载荷的开源许可复杂度**:虽然 `dsh-ops` 主体为 MIT,但可选 Windows Bash 载荷涉及 GPLv2/GPLv3/LGPL 组件(Git for Windows / PortableGit 与 Niubash 内的 `gawk`/`niugit`/`winuxcmd`,`native/bash-ipc/README.md:52-58`、`src/cli/niubash-payload-manifest.json:56-74`),企业二次打包分发须单独做开源合规审查。
- **工具替换与缓存维护面**:`hideOfficialTools` 强依赖宿主 `tools.restrict`/`guard` 等作用域 API 形态(源码中已专门区分 `0.3` 与旧版 `isAlpha3Tools` 适配,`src/official-tool-hiding.ts:52-54`);结果溢出缓存与 Windows `bash-ipc` 世代目录落在 `<DSH_HOME>/dsh-ops/` 与临时目录,默认 `resultCache` 总额上限为 0(只报告不驱逐,`cordis.patch.yml:61-69`),长期高频使用需关注磁盘占用。

## 可信度与复现

**读了**:`package.json`、`cordis.patch.yml`、`dsh-plugin.json`、`native/Cargo.toml`、`native/src/main.rs`、`native/src/lib.rs`、`native/bash-ipc/README.md`、`src/index.ts`、`src/policy.ts`、`src/bash-pe.ts`、`src/bash-ipc.ts`(1–250 行)、`src/niubash/runtime.ts`(1–80 行)、`src/cli/niubash-payload-manifest.json`(1–120 行)、`src/execution/{boundary,runtime,transport,files}.ts`、`src/shells/{execution,approval}.ts`、`src/official-tool-hiding.ts`(1–200 行)、`src/credential-policy.ts`、`src/permissions.ts`、`src/adapter/dsh/host-floor.ts`、`src/presets/ops-ptc/register.ts`(1–150 行)、`src/settings/companion.ts`、`src/client/index.tsx`、`packages/{bash,pwsh}-win32-x64/package.json`。
**没读**:10 个 Rust crate 内部实现细节(`native/crates/*`)、`native/bash-ipc/{opsipc,opsnt}.cpp` C++ 源码全文、PTC SDK 运行时(`src/ptc/*`)与 `bench/` 基准脚本;未在本地运行 `npm test` 或 `cargo test`。

```sh
git clone --depth 1 https://github.com/T-Auto/dsh-ops.git && cd dsh-ops
git rev-parse HEAD                                # 1b6c50d1fd06891150279f28fad0c62922aaa9d5
cat native/Cargo.toml                             # edition 2024, cap-std 3.4, unsafe_code = "forbid"
find src -type f | wc -l                          # 348 files (36,944 lines)
find native -type f | wc -l                       # 204 files (51,251 lines)
find test -type f | wc -l                         # 363 files (61,911 lines)
grep -n "CREDENTIAL_SUFFIXES\|CREDENTIAL_NAMES" src/credential-policy.ts  # :34, :60
```

## 待验证

1. **真实 npm 月下载量与装机分布**:`dsh-ops` 尚未录入 2026-12-19 `live-2026-12-19.json`,其 6,456★ 对应的实际月下载量与各平台(Win/macOS/Linux)使用比例待下轮 `live_probe.py` 与真实反馈核实。
2. **Token 节省实测数据**:仓库内置 `bench:ab` 对比脚手架,但“相比官方原生工具实际节省多少 token 与回合数”缺乏独立第三方的复现基准报告。
3. **Windows 受限令牌实机压测**:PE 导入表重定向 + `opsipc.dll`/`opsnt.dll` 在 Windows 11 Defender/杀软实时扫描下的误报率、重命名退避成功率与多并发 Bash 稳定性未在真机验证。
4. **Rust 索引与文档解析边界**:`ops_read_docx`/`ops_read_pdf`/`ops_read_table` 对加密/扫描版 PDF、复杂表格及大文件内存峰值的退化行为需逐 crate 核验。
5. **`ops-ptc` 预设在 DSH `0.3.0-rc.x` 的长期稳定性**:`COMPACT_PLUGIN_DROP` 硬编码剔除 11 个上游行 id(`src/presets/ops-ptc/register.ts:50-54`),若上游增删核心行 id 是否会引发预设装配退化待跨版追踪。
