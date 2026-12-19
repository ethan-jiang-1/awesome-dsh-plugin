# im-personal-hubs — 注册表 IM 实装个人管家与多渠道协议轨(已入 `awesome-dsh-plugin`)

> 本子分类收纳**已经正式收录在 `awesome-dsh-plugin/data/plugins/`、可用 `dsh plugin add` 或 Release tarball 直接安装、且以 IM 群/私聊、多 Bot 工作台或 D2 IM 协议总线为入口的个人 Agent 插件**。目前立 **4 张 ★★★ 源码卡**,另有 3 个已入库观察样本留在成员表(Sync 0009 基线 `main@edb224dca`,16,390 条;实时声量取自 `live-2026-12-19.json`、`stars-2026-12-19.json` 与 `radar-9dd2d8e54-to-edb224dca-2026-12-19.json`)。
> 注:本册第 5 个已入库项目 **`chenkezhen480/dsh-world`**(667★ / npm 25,859/月,2026-12-01 PR `#20109` 合入 `agi`)因架构属单机 24/7 自唤醒个人世界与桌面/浏览器操控,仍归类于 [cross-device-agents/04-dsh-world](../cross-device-agents/04-dsh-world.md)。

## 定义

同时满足三条:

1. 已注册在 `data/plugins/*.yml`,是原生 DSH 插件而非独立桌面/手机宿主;
2. 提供面向个人/小团队的完整 IM 常驻入口、多 Bot 个人工作台或跨插件 D2 IM 协议总线(含显式会话路由、交互审批/提问闭环与访问控制边界),不是纯桌宠皮肤或一次性单向 Webhook 推送;
3. 具备突出实证指标(高真实下载 npm 月下载 ≥10,000、高星官方通道或 ≥5 条真实第三方协议复用/衍生,或注册表内多 Bot 工作台品类头部且具源码级安全机制)。

## 成员

| 条目 | 实时星标(12-19) | npm 月下载(11-19~12-18) | 一句话 | 卡 |
|------|----------------:|------------------------:|--------|----|
| `roost-qq/dsh-roost` | **60★** | **11,984** | 官方 QQ 1:1 持久会话 + 6 级说话人动态工具剪枝 + 零外部 DB 三层夜间整理记忆 | [01-dsh-roost](01-dsh-roost.md) |
| `MJ-CJM/DSH-Bot`(`dsh-botgroup`) | **132★** | **3,336** | 注册表最高星多 Bot 工作台;三层 IFC 防私密记忆外泄 + 零模型群根 + TLA+ 规约 | [02-dsh-bot-mjcjm](02-dsh-bot-mjcjm.md) |
| `xmanrui/dsh-im`(`@xmanrui/dsh-im`) | **4,146★** | **113,516** | 14 渠道统一 IM 总线 + `ctx.provide('dshIm')` v1 D2 协议轨 + 29 候选(14 真采纳/衍生) | [03-dsh-im](03-dsh-im.md) |
| `tencent-connect/dsh-qqbot`(`@tencent-connect/dsh-qqbot`) | **688★** | **32,025** | QQ 开放平台官方通道(Sync 0009 原生新星 #1):非阻塞扫码 + 12 段中间件 + 0.2→0.3 适配(10 衍生/扩展) | [04-dsh-qqbot](04-dsh-qqbot.md) |
| `hanshanyike/dsh-yolo` | 52★(11-27) | — | 对话抽承诺→跨会话看板与离线补发提醒(暂不自动执行外部动作;观察中) | — |
| `Dely0/dsh-personal-workbench` | 47★(11-27) | — | 本地日历+层级任务+AI 提请完成人验收+可选 `@xmanrui/dsh-im` 提醒(观察中) | — |
| `Kevinwu901113/dsh-dot` | 19★(11-27) | — | 藏在 `fun` 类的 Dots/独立设备原型:自带安卓机+可选 microVM+`/qq owner` 围栏(观察中) | — |

## 读法

- **要一个插件覆盖飞书/微信/钉钉/企微/QQ/Telegram 等多渠道,或让其他插件经 `ctx.dshIm` 借道发消息**:看 [03-dsh-im](03-dsh-im.md),重点核对 `POST /api/dsh-im/delivery/messages` 无鉴权与 9 渠道默认 `open` 边界;
- **只要官方维护的 QQ 通道、扫码即用并关注 DSH 0.2→0.3 兼容**:看 [04-dsh-qqbot](04-dsh-qqbot.md),注意扫码后 `groupMode` 仍默认 `open`、明文凭据落 `cordis.patch.yml` 及无 `ctx.provide` 扩展槽;
- **要在 QQ 群做 6 级说话人动态工具剪枝 + 夜间三层离线记忆**:看 [01-dsh-roost](01-dsh-roost.md),重点核对它群聊 `confirmGate` 未验回复者身份的实测边界;
- **要在 DSH Web 内做多 Bot 个人工作台并抄信息流控制(IFC)**:看 [02-dsh-bot-mjcjm](02-dsh-bot-mjcjm.md),注意 npm 包名是 `dsh-botgroup` 且 `rc.2` 宿主锁死。

## 立卡条件

已入库条目须满足「高真实下载(npm 月下载 ≥10,000)」、「≥5 条真实第三方协议复用/衍生」或「注册表内品类头部(≥100★)且具备源码级可借鉴安全/记忆机制」;其余 19–52★ 原型记入成员表持续跟踪,达标或出现协议复用后再补卡。
