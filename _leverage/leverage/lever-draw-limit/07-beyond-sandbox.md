---
title: "沙箱之外：收紧与放松成本不对称"
domain: draw-limit
kind: card
positioning: "沙箱之外：收紧与放松成本不对称，以及 0.3.0 多可写根落地后依然存在的读围栏断层。"
takeaway: "重新围栏四规则 + 放绿灯五匹配 + 0.3.0 多根边界 + 跨平台读围栏与出站四件套。"
read_when: "要在沙箱外再围一道、评估 0.3.0 多可写根，或解决 workspace-write 不拦读问题。"
status: observed
updated: 2026-12-19
---
# 07 · 沙箱之外:同一个缺口的两种利用——收紧与放松

> **状态**:`observed`(源码已核) · **基线**:DSH `0.3.0-rc.4` · 名单 @ `edb224dca` · **样本**:`DevilSpiderX/dsh-workspace-only-plugin@5a41d251a5d3bbf829da052e9c0f200abcccbbc7` + `Fleey/dsh-workspace-folders@e628a67b208dd3a9efe94897b0bbb2f88bfe6bb2` + 个人 Agent 读围栏/出站四件套对照
> **坐标**:`DevilSpiderX/dsh-workspace-only-plugin@5a41d251a5d3bbf829da052e9c0f200abcccbbc7`(仓库 **0.2.6**,未发布)+ `Fleey/dsh-workspace-folders@e628a67b208dd3a9efe94897b0bbb2f88bfe6bb2`(仓库 **0.1.0**,未发布)
> **一句话**:`0.2.x` 时官方沙箱每会话只有一个工作区根，催生了同缝反向的「重新围栏」与「自动批准提权」；**`0.3.0-rc.4` 已原生补齐多可写根（触发本卡复核条件）**，但官方沙箱依旧**只拦写不拦读**（Windows/macOS/Landlock 读围栏断层），迫使个人 Agent 生态转向原生 Linux `bwrap --tmpfs` 与出站安全四件套。

## 1. 命题

> 当环境缺少某个策略维度时,生态会围绕这个缺口长出两种插件:补丁型(自己实现缺失的策略)与豁免型(替用户跳过缺失策略带来的确认)。**两者的实现成本不对称**——补丁要造拒绝路径,豁免只要答一个 `allowed-once`。因此缺口的自然演化方向是**变松**,不是变紧。

可证伪点:若某生态里补丁型插件数量与豁免型相当、且被同等采用,命题需限定「在缺少强制点的维度上」。

## 2. 杠杆点

| 样本 | 位置 | 阶梯级 | 它在这一层做什么 |
|---|---|---|---|
| workspace-only | 工具前置 + 审批应答(对所有文件类工具,含 `bash`/`pwsh`) | 4(policy) | 在**任何沙箱模式**下把访问限制在会话工作区内;越界弹三键卡 |
| workspace-folders | `tools/execute` 记录 + `approval/request` 应答 | 4(policy) | 对「读写目录」内的 `write`/`edit` **预先批准**沙箱提权 |
| 两者共同依赖 | 沙箱提权的请求形状:`sandbox_permissions` + 固定 reason 前缀 | 4(policy) | 提权不是「授予权限」,而是**一次可被审批的请求** |

**强制点可命名**:workspace-only 在审批应答上拒绝(默认 120 s 超时即拒绝);workspace-folders 在审批应答上 `allowed-once`,且**只对匹配的那一次调用**。

## 3. 机制

### 3.1 提权的真实形状 `[CAT]`

`workspace-folders` 的 `src/approval.ts` 把机制写得比任何文档都清楚:

> 在 `workspace-write` 下,文件沙箱只允许 `write`/`edit` 修改会话工作区。越界调用会带 `sandbox_permissions: "danger-full-access"` 重试,工具在运行前询问 `ctx.approval`。本模块在调用的派发生命周期内记住目标(经 `tools/execute`),当规范化后的目标位于一个读写目录下时,用 `allowed-once` 回答匹配的 `approval/request`。**其余全部委托给下一个应答者**,用户仍然决定。无论哪种情况,审批服务都会把问题与决定记进会话日志。

它的匹配条件有五条,少一条就不答:

| 条件 | 写法 | 防的是什么 |
|---|---|---|
| 调用身份 | `request.callId` 命中被跟踪的那次调用 | 别处的提权请求被顺手批准 |
| 同一 agent | `call.agent !== request.agent` → 委托 | 子代理冒用父级批准 |
| 同一工具 | `call.toolName !== request.toolName` → 委托 | 用 `write` 的批准去跑 `bash` |
| 原因前缀 | `request.reason` 必须以 `escalate sandbox to danger-full-access:` 开头 | 把**别的**审批请求误判成提权 |
| 目标与模式 | 规范化目标落在某读写目录内,**且**当前沙箱模式允许该目录 | 只读目录 / 只读会话 / 完全访问下都不该走这条路 |

结果就是一张很干净的语义表:

| 当前模式 | 目录权限 | 行为 |
|---|---|---|
| `workspace-write` | 读-写 | 自动 `allowed-once` |
| `workspace-write` | 只读 | 仍询问 |
| 会话「只读」模式 | 任意 | 不自动批准 |
| 完全访问 | 任意 | 本就不受限(仍记录) |
| 任意 | 终端命令 `bash` 写这些目录 | **仍询问**——「插件无法可靠判断命令会写哪里」 |

**最后一行是最重要的边界声明**:它没有把「目录在白名单里」推广成「任何能写该目录的动作都放行」。**只放行它能看清的那一种调用。** 这正是本域反复出现的正确姿势:宁可不覆盖,也不假装覆盖。

### 3.2 反向:任何模式下都重新围栏 `[CAT]`

`workspace-only` 的规则更硬:

- 拦截**任何沙箱模式**下越界的 `read` / `write` / `edit` / `read_image` / `glob` / `grep` / `bash` / `pwsh`,**包括 Full access**;
- 越界弹**三键卡**:仅此一次 / 总是允许该目录 / 拒绝;
- **默认拒绝**:120 s 超时按拒绝处理;没有应答者时**失败关闭**;
- 每会话有一个档位选择器(仅工作区内 / 工作区外只读 / 完全放开),**写进会话日志**,并作为可继承快照传给子代理;
- 即使 Full access 下,**敏感路径模式仍然询问**;
- `deny` 规则优先级最高;
- **重复/畸形的升权请求故意不跳过**——防「重复升权绕过」;
- 白名单按会话隔离:`<DSH_HOME>/dsh-workspace-only-plugin/sessions/<主会话id>/whitelist.json`;
- 子代理并发请求**排队**处理,不并发弹卡。

**第 7 条值得单独记**:绝大多数审批实现在收到「同一次调用的重复请求」时会去重。它反过来——**去重就是绕过通道**:先发一个能过的,再发一个不同目标的,去重逻辑把第二个当成重复跳过,就等于批准。这条经验在本域具有普遍性。

### 3.3 两者的结构性对照 `[CAT]`

| | workspace-only | workspace-folders |
|---|---|---|
| 对缺口的姿态 | 补丁:自己造「工作区边界」 | 豁免:替用户跳过提权确认 |
| 覆盖工具 | 文件类 + `bash`/`pwsh` | 仅 `write`/`edit` |
| 多目录支持 | 白名单(按目录、按会话) | 工作区级目录列表,读写/只读两档 |
| 配置存储 | 会话日志 + 会话级白名单文件 | `$DSH_HOME/workspace-folders.json`(原子写、串行) |
| 损坏处理 | — | **拒绝加载并指出文件路径,绝不用空列表覆盖** |
| 默认方向 | 越界 → 拒绝 | 越界写 → 自动批准(仅限读写目录) |

**两者共享同一个历史前提**（`0.2.x` 单工作区根）。而 `0.3.0-rc.4` 的演进让这对样本呈现出极清晰的分叉结局——见 §3.4。

### 3.4 `0.3.0-rc.4` 复核触发：多可写根原生化，但「读围栏断层」接棒成为最大缺口 `[SRC-DSH]` + `[CARD]`

本卡 §10 曾预言：「官方若给 `SandboxExecutionPolicy` 加多可写根，这两个插件的存在理由将被重写」。**该触发条件已在 `@deepseek-ai/dsh@0.3.0-rc.4` 落地**：

- **被原生吸收的一半（写侧多根）**：`dsh-sandbox-policy@0.3.0-rc.4` 新增配置 `additionalWritableRoots`（`README.md:49`）与插件运行时 API `ctx.sandboxPolicy.registerWritableRoot(session, directory)`（`README.md:57`、`lib/types/index.d.ts:125`），并配套 `@deepseek-ai/dsh-sandbox-policy-git`（自动为 linked Git worktree 授予共享 `.git` 目录写权）与 `@deepseek-ai/dsh-sandbox-windows-acl`（Windows 低完整性受限令牌 + 能力 SID ACE）。`workspace-folders` 为 `write`/`edit` 做的“审批层预批准绕路”因此在非 Windows 宿主上已被原生策略吸收——**但在 Windows 上沙箱子进程仍忽略 `additionalWritableRoots`，且运行时注册不持久化、不跨子代理继承**。
- **未被吸收的一半（读侧与 Full access）**：`workspace-only` 覆盖 `read`/`glob`/`grep` 与 `danger-full-access` 下敏感路径拦截的理由不仅没消失，反而被个人常驻 Agent 放大为全生态最痛的**跨平台读围栏断层**：
  - `dsh-sandbox-local@0.3.0-rc.4` 与 `dsh-sandbox-windows-acl@0.3.0-rc.4` 实核表明：`workspace-write` 在 **macOS Seatbelt**（allow-default + `(deny file-write*)`）、**Windows ACL**（明言 `reads stay unconfined`）与 **Docker Landlock** 下**只拦写不拦读**；
  - [`view_personal_agent`](../../../_digested/view_personal_agent/README.md) 源码审计中，`Fei-Craft/DS-Bot@7963e66a`、`MJ-CJM/DSH-Bot@4f08cf12`、`BotHarness/DeepSeekBot@b296cac7` 与 `modelflare-ai/AnyModelBot@06b05e26` 全部撞上同一堵墙——只有原生 Linux **`bwrap --tmpfs <dataDir>`** 能隐藏宿主密钥/数据库/他 Bot 记忆（`AnyModelBot` `src/agent/host.ts:1022-1121` 另配 `/proc` 进程树防子进程自批）。
- **当读隔离与出站控制都在沙箱词汇之外时，个人 Agent 生态沉淀出四类沙箱外硬门禁**：① 跑在 LLM/PRoot 之外的 OS 原生 `SafetyGate`（`ccch1mneyyy/dsh-Go@3b9fbbbb` `SafetyGate.kt:8-350` 硬拒自身与 29 款金融 App）；② 凭据不进沙箱与 LLM 的盲填 Vault（`DeepSeekBot@b296cac7` `ask_secret`+`secret_http`/`secret_cli`；纯 Apache-2.0 蓝本 `n8n-io/nod@591788f6`）；③ 会话污点追踪 IFC + 内存不可序列化 5m TTL `OnceGrant`（`MJ-CJM/DSH-Bot@4f08cf12`）；④ 参数绑定 `HMAC-SHA256` 审批票据（`nano-muse/nanoMuse@f7d77524` `mcp_server.py:167-183`）+ 6 级说话人每回合 `tools.restrict` 动态剪枝（`roost-qq/dsh-roost@04af0822` `src/host.js:9264-9274,9838-9843`）。

## 4. 样本(对照)

| 样本 | 覆盖方式 | 代价 |
|---|---|---|
| workspace-only | 在**工具层**重新围栏,任何模式都生效 | 多一次裁决;`bash` 的目标靠路径判定,可能误判;每会话白名单文件是新的状态面 |
| workspace-folders | 在**审批层**预批准,只在能看清的调用上生效 | 目录列表是全局可编辑的 JSON(改完需重启);`bash` 不覆盖;子目录指令文件需另开开关 |
| 官方沙箱 `[DSH]` | 模式 + 单一根 | 额外可写根无表达;网络/进程无词汇 |
| `dsh-permission-rules` `[CAT]` | 路径 glob + 规则 | 规则要人写,不自动跟随目录 |

## 5. 标杆

主样本 **workspace-only**,对照 **workspace-folders**。

| 必答项 | 内容 |
|---|---|
| **代表什么典型** | 「在沙箱之外补一层」与「在沙箱之上放一马」这对**同缝反向**样本 |
| **为什么选它** | 过 **E 反面**(同一缺口的两种相反取法,人工认定)+ **C 接缝**(workspace-only 自述拦截工具面;workspace-folders 自述 `tools/execute` + `approval/request`);`G` 已核(默认 120 s 拒绝、无应答者失败关闭、五条匹配条件可读源码) |
| **影响力多大** | 两者在 2026-09-30 星标快照与 2026-09-12 下载快照中**均无记录**(新入库);npm 上 `dsh-workspace-only-plugin` / `dsh-workspace-folders` 均未发布(registry 查无)。本域按名引用均为 0。**因此本卡的入选依据是 E(同缝反向)与 G(机制已核),不是影响力 A/B/C/D**——这正是准入设计里「E 只能人工认定」的用途 |
| **主要特点** | ①workspace-only:三键卡 + 默认拒绝 + 敏感路径永远询问 + 重复升权不跳过 + 会话级白名单 ②workspace-folders:五条匹配 + `allowed-once`(不是永久授权)+ 只覆盖 `write`/`edit` + 存储损坏时拒绝加载 |
| **代价与失效条件** | ①workspace-folders 的目录列表可被手改(改完重启才生效),等于把边界写进一个 JSON ②`bash` 写入两边都不覆盖/只部分覆盖 ③workspace-only 的路径判定是启发式,符号链接与 `..` 需要规范化 ④两者都在「工具层」,直连 Node 的插件不受约束 |
| **证据级别** | `[SRC-TARGET]`(`workspace-only@5a41d251`、`workspace-folders@e628a67b`)+ `[SRC-DSH]`(`0.3.0-rc.4` 多根与读围栏源码)+ `[CARD]`(个人 Agent ★★★ 源码卡);状态 `observed` |

## 6. 体验

**人看到的**:workspace-only 是一个**稳定出现**的模态卡(三键,120 秒倒计时按拒绝);workspace-folders 是「添加目录」对话框与 `/add-dir` 命令,以及**沉默**——因为它在批准,不弹卡。

**模型看到的**:workspace-folders 在每次请求的运行时上下文里(紧跟沙箱策略之后)列出额外目录及其读写权限,并写入会话日志可回放;workspace-only 则通过拒绝理由告诉模型「越界了,可以申请一次」。

**这里有一个值得警惕的体验不对称**:「自动批准」的插件让流程更顺,用户**感知不到边界在被移动**;「每次裁决」的插件让流程更卡,但边界是可见的。**审批疲劳与边界可见性,在同一处接缝上直接冲突。**

## 7. 失败模式(具名)

| 失效条件 | 后果 | 方向 |
|---|---|---|
| workspace-folders:目录列表被手改成 `/` | 全盘写自动批准 | fail-open(配置面) |
| workspace-folders:reason 前缀变化(宿主改文案) | 预批准静默失效,退回询问 | fail-safe |
| workspace-folders:`bash` 写额外目录 | 仍询问(不覆盖) | 未覆盖 |
| workspace-only:应答者缺失 | 拒绝 | fail-closed |
| workspace-only:重复升权请求被去重 | 绕过 | **它刻意不跳过** |
| 两者:直连 Node 的写入 | 不经过工具层 | 结构性缺口 |

## 8. 评估清单

1. 它覆盖的是**工具调用**还是**真实副作用**?后者需要沙箱/OS 支持。
2. 自动批准的是**一次调用**还是**一类调用**?前者是 `allowed-once` 还是永久 grant?
3. 预批准前核对了几个字段?少核对一个就是越权通道。
4. 终端命令被覆盖了吗?没有的话,它自己说了吗?
5. 重复/畸形的升权请求会被去重跳过吗?
6. 白名单存在哪?会话级还是全局?损坏时是拒绝加载还是清空?
7. 符号链接、`..`、大小写、`/tmp` vs `/private/tmp` 这些等价路径处理了吗?
8. Full access 下还拦不拦?如果不拦,是设计还是遗漏?

## 9. 能搬走的东西:补边界与放绿灯的通用做法

> 这一节是**设计借法**。左半是「怎么在别人的沙箱外面再围一道」,右半是「怎么安全地开一个口子」。

### 9.1 重新围栏的四条规则(照抄)

**规则一:围栏必须覆盖「所有模式」,而不是「较弱模式」。**

样本的取值是「任何沙箱模式,包括 Full access」。理由很实际:**用户切到 Full access 是为了别的理由(A 项目要写 /tmp),不是为了「取消工作区约束」。** 如果不覆盖 Full access,那最高危的模式恰好是唯一没人管的模式。

**规则二:默认拒绝,而且把超时也算成拒绝。**

| 情形 | 裁决 |
|---|---|
| 用户点「拒绝」 | 拒绝 |
| 用户 120 秒没点 | **拒绝** |
| 根本没有应答者 | **拒绝**(fail-closed) |
| 卡片渲染不出来(无 Web 端) | 回退到通用问答卡 → 官方审批弹窗 → **再没有就拒绝** |

**规则三:敏感路径在任何档位都问。**  这不是「多加一条规则」,而是承认**档位是粗粒度的**,总有一些目标不该由档位决定。

**规则四:重复/畸形请求**不要**去重跳过。**

> 样本原话:带 `sandbox_permissions` 的升权调用**仅当目标模式严格宽于会话当前模式**时才跳过插件门禁(避免双弹窗);**重复(等于当前模式)或畸形的升权请求**在官方侧零弹窗直接放行/报错,**一律照走三键门禁**,堵死「重复升权绕过」。

**这是全卡最反直觉、也最该抄的一条**。大多数审批实现的默认反射是「同一次调用的重复请求去重」——而这里,去重恰好是绕过通道:先发一个能过的,再发一个不同目标的,去重逻辑把第二个当成重复跳过,等于批准。

**可搬的判据**:审批去重的键必须是「**调用身份 + 目标**」,不是「调用身份」。**目标不同就是新请求。**

### 9.2 放绿灯的五条匹配(少一条就是越权通道)

如果你想实现「某个目录里的写入自动批准」,照抄这五条,一条都不能省:

```
① request.callId  命中被跟踪的那一次调用      ← 别处的请求不能被顺手批准
② call.agent      === request.agent          ← 子代理不能冒用父级批准
③ call.toolName   === request.toolName       ← write 的批准不能给 bash
④ request.reason  以固定前缀开头              ← 别的审批请求不能被误判成提权
⑤ 规范化目标落在白名单目录内 且 当前模式允许该目录
```

**以及最重要的一句**:

> 终端命令 `bash` 写这些目录**仍询问**——「插件无法可靠判断命令会写哪里」。

**这就是「只放行你能看清的那一种调用」**:目录在白名单里 ≠ 任何能写该目录的动作都放行。**宁可不覆盖,也不假装覆盖。**

### 9.3 「自动批准」的可搬清单

| 要回答的问题 | ✅ 好答案 | ❌ 坏答案 |
|---|---|---|
| 批准的是**一次**还是**一类**? | `allowed-once`,生命周期 = 一次调用的派发 | 永久 grant / 「本目录始终允许」 |
| 核对几个字段? | 调用 + agent + 工具 + 原因 + 目标 + 模式 | 只看目标路径 |
| 看不清的动作怎么办? | 不覆盖,仍然询问 | 一律放行 |
| 只读目录怎么办? | 仍然询问 | 和读写目录一起放行 |
| 会话是只读模式? | 什么都不批准 | 照常批准 |
| 存储损坏? | **拒绝加载并指出文件路径** | 用空列表覆盖 |

**最后一行是「配置面 fail-closed」的样本**:`$DSH_HOME/workspace-folders.json` 损坏时,它「拒绝加载并指出文件路径,**绝不用空列表覆盖**」。空列表看起来无害,实际上是**悄悄把全部授权撤销**,用户下次打开发现自己配的东西没了——比报错更糟。

### 9.4 状态放在哪:一张决策表

| 状态 | 放会话日志 | 放会话级文件 | 放全局文件 |
|---|---|---|---|
| 本会话的档位选择 | ✅ 可回放 | — | ❌ |
| 本会话的白名单目录 | — | ✅ `<DSH_HOME>/<plugin>/sessions/<主会话id>/` | ❌ |
| 工作区级额外目录 | — | — | ✅ 但要**原子写 + 串行** |
| 用户的全局偏好 | — | — | ✅ |

**三条可搬的规则**:

1. **能放进会话日志的就不放进文件**——日志可回放、可恢复、自动按会话隔离。
2. **会话级状态用主会话 id 做目录名**——子代理继承快照,但写各自不串。
3. **全局文件必须原子写 + 串行**,损坏时**拒绝加载而不是清空**。

### 9.5 符号链接:默认不解析,但要能开

样本给了一个很诚实的做法:**词法围栏默认不解析符号链接**(工作区内指向区外的链接,词法上仍是「工作区内」→ 不拦),并提供 `realpathCheck` 开关做 opt-in 复核,解析失败时 **fail-closed 按越界询问**。

**可搬的判据**:

- 打开复核后,`root` 与目标**双方**都要 canonicalize(否则 macOS `/tmp` → `/private/tmp` 会误拒);
- 对**尚不存在**的目标,取「最深存在的祖先」canonicalize 后重拼余段(覆盖「写新文件、父目录是链接」);
- **残余面要写明**:白名单与 deny 规则**仍按词法路径匹配**,链接路径与其真身不互通。

**最后一句是教科书式的边界登记**:它没有说「我们处理了符号链接」,而是说「我们收窄了残余面,但白名单仍按词法匹配」。**能被逐条挑战的陈述,才是可信的陈述。**

## 10. 开放问题

- [x] ~~官方会不会给 `SandboxExecutionPolicy` 加「多可写根 + 各自权限」?~~ → **`0.3.0-rc.4` 已原生加入 `additionalWritableRoots` / `registerWritableRoot` / `dsh-sandbox-policy-git`**（仍无按根只读/读写读围栏，且 Windows 子进程忽略额外根）。
- [ ] `dsh-sandbox-local` 未来是否会在 macOS Seatbelt / Windows ACL / Landlock 补齐**读围栏**，使普通宿主不必退化到命令词法正则或强依赖原生 Linux `bwrap`？
- [ ] 「自动批准提权」是否应当被视为一种**策略变更**(而非体验优化)?若是,它就该像模式切换一样留下可回放事件——目前它只留下 `approval/asked` + `approval/decided`。
- [ ] workspace-only 的白名单按主会话隔离,子代理继承快照——**继承的是权限还是目录**?两者的安全含义不同。
- [ ] 「词法匹配 + 可选 realpath」这种双层结构,能否推广成通用做法?它把「默认便宜、需要时精确」做成了配置项。

---

## 证据与边界

> 核对时点 2026-12-19；宿主固定 `@deepseek-ai/dsh@0.3.0-rc.4`；样本固定 `DevilSpiderX/dsh-workspace-only-plugin@5a41d251a5d3bbf829da052e9c0f200abcccbbc7`（v0.2.6）与 `Fleey/dsh-workspace-folders@e628a67b208dd3a9efe94897b0bbb2f88bfe6bb2`（v0.1.0，注：`engines.dsh` 上限 `<0.3.0`）。

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| `0.3.0-rc.4` 沙箱支持 `additionalWritableRoots`、`registerWritableRoot(session, dir)`、`dsh-sandbox-policy-git` 与 `dsh-sandbox-windows-acl`，但仍仅限文件写、Windows 子进程忽略额外根且 Windows/macOS/Landlock 不拦读 | `[SRC-DSH]` | `dsh-sandbox-policy/README.md:49,57,162`、`lib/types/index.d.ts:58,81,125`；`dsh-sandbox-local/README.md`；`dsh-sandbox-windows-acl/README.md` | 运行时注册不持久化、不跨子代理继承 |
| `workspace-only@5a41d251` 挂 `tools/pre-execute`，默认 `dialogTimeoutMs: 120_000`、`realpathCheck: false`，重复升权不跳过，白名单按血缘根存 `sessions/<rootSessionId>/whitelist.json` | `[SRC-TARGET]` | `src/host/index.js:30-49,103,115,154-160,237,539-552`、`src/host/ask.js:18,57`、`src/host/session-whitelist.js:3,23` | 属于工具层拦截，直连 Node fs 的宿主代码不受约束 |
| `workspace-folders@e628a67b` 在 `tools/execute` 追踪目标并在 `approval/request`（`{ prepend: true }`）按五条件返回 `allowed-once`，配置落 `$DSH_HOME/workspace-folders.json` | `[SRC-TARGET]` | `src/index.ts:86-88`、`src/approval.ts:8-9,23,60-91`、`src/config.ts:16,34` | `bash` 不覆盖；在 `0.3.0-rc.4` 非 Windows 场景下核心写需求已被原生多根吸收 |
| 跨平台 `workspace-write` 读围栏断层与个人 Agent 出站四件套（`bwrap --tmpfs` / `SafetyGate` / 盲填 Vault / IFC+`OnceGrant` / HMAC 票据+说话人剪枝） | `[CARD]` | `_digested/view_personal_agent/` ★★★ 源码卡（`AnyModelBot@06b05e26`、`dsh-Go@3b9fbbbb`、`DeepSeekBot@b296cac7`、`DSH-Bot@4f08cf12`、`nanoMuse@f7d77524`、`dsh-roost@04af0822`、`n8n-io/nod@591788f6`） | 原生 Linux `bwrap` 依赖容器外内核权限，Docker 默认退化为 Landlock |
| “缺一块策略词汇既让收紧变贵，也让放松极便宜” | `[OBS]` | 本章对照归纳 | 经验判断；随上游补齐多根后在写侧已部分缓解，在读侧仍成立 |

**未验证**：`dsh-sandbox-windows-acl` 与 `workspace-only` 叠加时的实际拦截优先级、以及多根下符号链接竞态实测，均 `[OPEN]`。
