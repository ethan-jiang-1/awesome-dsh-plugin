# contract-extensions — 吃运行契约,不搬代码

> D2 层:仓库里没有上游源码,但依赖它的事实契约——`stateDir`、`orchestrator.sqlite`、Source 接口(`SourceKind`)、profile 进程与 `bridge.js`。**本子分类 4 个成员,已立 2 张卡(01-trace、02-biz-ai-bridge-source);wechat-source、power 留待下一轮。** 实时星标与下载为 2026-12-19 实测。

## 定义

满足任一条即可:

1. 读上游写下的数据(`orchestrator.sqlite`、会话日志、`stateDir` 下的文件);
2. 实现上游的扩展接口(`SourceKind`:配置/scope/policy/channel/environment/threadContext),经 `ctx.orchestrator.sources.register` 挂载;
3. 与上游的 profile/进程生命周期对接(同 `homePath`/`profileName`/密钥,注册 `bridge.js`)。

**共同风险**:这些契约没有版本号,上游改形状时不会编译报错,往往表现为"页面正常、数据为空"或运行期注册失败/起不来。

## 成员

| 条目 | 实时声量(12-19) | 吃哪条契约 | 机制 | 卡 / 深读 |
|------|----------------:|------------|------|-----------|
| `luckyxiang6688/dsh-superagent-trace` | 0★ / npm **787/月** | `orchestrator.machine.stateDir` + `orchestrator.sqlite` 6 张表 + 会话日志 | 只读回看:来源页、泳道时间线、裁定/派工/工具调用;复刻上游 stage/reason 规则 | [01-trace](01-trace.md) · [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/07-observability-trace.md) |
| `ITC-cloud-soft/biz-ai#superagent-source` | **3★**(主仓) / npm **429/月** | `ctx.orchestrator` (`SourceHost` / `SourceKind` / `state` / `threads.describe` / `report`) | 0008 新增(`@aea7744e`, `@dsh-bridge/plugin-superagent-source@0.1.0`):零 import 上游,注册 `bridge` Source 轮询 Bridge v1 业务事件,回复以待审提案写回业务对象 | [02-biz-ai-bridge-source](02-biz-ai-bridge-source.md) |
| `luckyxiang6688/dsh-superagent-wechat-source` | 0★(11-26) | `SourceKind` + 自己的 `stateDir` | 微信私聊 → Trigger;扫码绑定、白名单默认空、纯文本一对一 | [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/08-wechat-source.md) |
| `MingoYung/dsh-superagent-power` | 0★(11-26) | profile 身份 + 进程内服务 + `bridge.js` | 输入栏 Sup 开关:起停独立 Super-agent profile 进程,失联不误报关闭 | [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/09-process-power.md) |

## 读法

- **它吃哪层契约**:表名/字段/服务名要具体;只写"扩展 superagent"不算证据。0008 后第三方 `SourceKind` 扩展从 1 翻倍到 2(`wechat-source` + `biz-ai-bridge-source`),标志着外部开始真实消费上游扩展点而不分叉代码。
- **失败模式**:读不到或注册不上时是静默空、显式报错、还是降级?`trace` 选择"说明原因,不显示空数据";`biz-ai-bridge-source` 无 `orchestrator` 时等 `notice` 后记一次日志保持空闲,轮询异常转 health error 防止未捕获拒绝杀进程;`wechat-source` 失败无回执;`power` 失败表现为进程探测不到。
- **写不写、凭据在哪**:只读插件(`trace`)与写插件(`biz-ai-bridge-source` 写 `bridge-cursor:<sys>` 与外部提案;`wechat-source` 写事件;`power` 写进程状态)风险不同;写操作是否守住上游 Policy 准入与令牌隔离是必查项。

## 立卡条件

默认 ≥500★ 或被 ≥5 个条目引用其契约;本层无人达标。已按机制例外立 2 张:

- **[01-trace](01-trace.md)**:唯一把"黑箱变白盒"做成只读工具的样本,把"内部表 → 对外视图"的代价暴露得最清楚;
- **[02-biz-ai-bridge-source](02-biz-ai-bridge-source.md)**:首个面向外部业务系统(Bridge v1)、零 import `dsh-superagent` 并完整实现 `SourceKind` 扩展点的样本,且自带对接上游真实 `SourceRegistry`/`Engine` 的契约验证脚本(`verify-with-superagent.mts`),把 D2 第三方 `Source` 扩展从 1 推到 2。

`wechat-source` 与 `power` 留待下一轮再评估。
