# host-backed — 外部记忆系统适配

> 记忆存在外部系统里,插件只做 DSH 侧的接入层:召回、注入、工具与隐私控制面。数据截止 `edb224dca`(2026-12-19)。

## 定义

后台是一个独立项目或服务(OpenViking、hindsight、flowix、misakanet.org),插件负责把它接进 DSH 的会话与工具面。判定标准:去掉外部项目,插件本身不能独立工作。**"默认安装是否需要外部端点"是这条判据的关键**——本地回退只改变安装形态,不改变默认依赖。(`mnemon` 是 local-store 分支插件的可选存储引擎,不归这里。)

## 成员(人工确认)

| 条目 | 实时声量(2026-12-19) / ⚠ 08-19 边车 | 说明 | 第三方候选(`edb224dca`) | 单卡 |
|------|--------|------|------|------|
| vectorize-io/hindsight#coding-agents | `74,993★`*(主仓) / `106,405/月` · ⚠ `20,218★` | 长期项目记忆,自动 recall/retain,配置与 bank 命名跨宿主收敛 | 15 (12 同名 + 3 描述) | [01-hindsight](01-hindsight.md) ★★★ |
| volcengine/OpenViking#examples/dsh-memory-plugin | `43,854★`*(主仓) / `43,981/月` · ⚠ `29,567★` | 跨 7 宿主共享内核 + `openvikingMemory` 隐私服务 + stdio MCP 代理 + `viking://` 防护 | 6 (4 同名 + 2 描述) | [02-openviking](02-openviking.md) ★★★ |
| Ikalus1988/MisakaNet | `548★`*(主仓) / `7,140/月` · ⚠ `407★` | 失败恢复知识库;默认一行 MCP 指向 misakanet.org,clone 才可本地 stdio | 0 | [03-misakanet](03-misakanet.md) ★★★ |
| text2future/flowix#dsh-flowix-memory | `532★`*(主仓) / 未发 npm · ⚠ `320★` | **反向**:Flowix 桌面端自己发行 DSH;插件是一行 MCP + 162 行 launcher,工具面在 Rust | 0 | [04-flowix](04-flowix.md) ★★★ |

## 立卡条件

≥3 个第三方衍生,或被 ≥5 个条目点名。

> 破例记录:MisakaNet 与 flowix 的第三方衍生都为 0,按"声量 + 形态独特性"立卡;它们的星标属于主项目,不算这层适配的扩散。门槛未变。

## 生长

**宿主背书是本分支的核心陷阱**:星标属于主项目。判断"是否被用"只能靠衍生候选、npm 月下载与真实耦合层。在 `edb224dca` 下,本分支 4 张卡已**全部升至 ★★★ 源码级**:

- **服务端/配置层收敛**(见 [01-hindsight](01-hindsight.md)):`hindsight` 的第三方候选已升至 **15 条**(12 同名 + 3 描述,0009 新增 `xinspark/dsh-hindsight-studio`),npm 月下载 `106,405/月`。它的收敛**不在插件接口层,而在服务端/配置层**——固定 `~/.hindsight/coding-agent.json` 与固定 bank 命名 `coding-agent::{gitProject}`。**"同名衍生数"是弱证据,"共用同一份配置/存储"才是强证据**。
- **官方基线长出控制面伴生环**(见 [02-openviking](02-openviking.md)):OpenViking 升至 ★★★ 源码审计后可见,它不是简单样板——1,177 行 DSH 适配层复用跨 7 宿主的 `shared/` 内核,刻意不做设置 UI 但通过 `ctx.provide("openvikingMemory")` 暴露会话级隐私策略服务,并用 `~/.openviking/pending/` 落离线队列。0009 第三方候选增至 **6 条**(+2:多账户切换 `dsh-openviking-su` 与队列看板 `dsh-memory-box`),npm 月下载 `43,981/月`,正在从单一对接基线演进为带伴生控制面的生态。
- **整条产品托管**(见 [03-misakanet](03-misakanet.md)):MisakaNet 把语料(1,057 篇 lesson)与检索(托管 Worker)都放在外部,DSH 侧只有一行 MCP 行 + 3,005 行面板;默认 npm 安装不含本地 Python 服务,零扩散与"可抄的只有一行指向同一端点的配置"一致,但 npm 侧有 `7,140/月`(2026-12-19)下载。
- **宿主自己发行 DSH**(见 [04-flowix](04-flowix.md)):Flowix 桌面端把 `deepseek-harness` 钉进自己的发行版,以 stdio 子进程拉起 DSH;`dsh-flowix-memory` 只是它 profile 里一行 insert + 一个 launcher,真正的工具面(`memo` / 17 action)在 Rust 二进制里,JSON Schema 由编译期 `include_str!` 钉住。**这一型的"host-backed"方向是反的**:外部应用把 DSH 当运行时。

⚠ **隐私**:hindsight 默认后端是 Cloud(`config.ts`),装完即上传;OpenViking 连远端时对话正文经 HTTP 离机且离线队列明文落盘、切换隐私模式不回溯删除已发记录;MisakaNet 默认把查询前 80 字符写入托管端 `search_signals`。选型前必须核对数据落点。

## 横向对照(成员之间)

| | hindsight | OpenViking | MisakaNet |
|---|---|---|---|
| 实时声量(2026-12-19) | `74,993★`*(主仓) / `106,405/月` | `43,854★`*(主仓) / `43,981/月` | `548★`*(主仓) / `7,140/月` |
| 历史边车 ⚠ (2026-08-19) | `20,218★`(主仓) | `29,567★`(主仓) | `407★`(主仓) |
| 第三方候选(`edb224dca`) | **15**(12 同名 + 3 描述) | **6**(4 同名 + 2 描述) | **0** |
| DSH 侧自研规模 | 567 行薄适配层(零 dsh import) | 1,177 行适配 + 跨 7 宿主 `shared/` + stdio MCP 代理 | 一行 MCP 行 + 3,005 行面板 |
| 扩展/耦合面 | 固定单文件配置 + bank 命名 | `ctx.provide('openvikingMemory')` 服务 + `~/.openviking/pending/` | 无公开扩展面 |
| 数据默认在哪 | Cloud(`api.hindsight.vectorize.io`)或本地 daemon | 本地 `127.0.0.1:1933` 或 `ovcli.conf` 远端服务端 | `misakanet.org` 托管端点 |
| 结论 | 事实标准(配置/服务端层) | 官方对接基线 + 伴生控制面起势 | 外来产品接入点,非锚 |

flowix 不放进这张表:它不在"DSH 选择哪个后端"的轴上,而是在"谁发行 DSH"的轴上。

**判据**:能被别人对着抄的**配置/服务契约**才算标准或扩展底座;只能被对着抄 UI 的,只是参照物。
