---
kind: card
domain: ui
subcategory: replace-shell
repo: ECNU/EduWork
evidence: 2
status: active
asof: 2026-12-05
---

# EduWork — 基于 DSH 的教育发行版:机构接入 + 隐私加固 + 12 子包随包插件

> 证据等级:★★(README/releases 级;**未读源码**。参考坐标:`ECNU/EduWork` release `v0.4.15`(2026-12-02 发布),README 为 2026-12-05 经 gh api 读取的版本;注册表基线 `9dd2d8e54`)。
> ⚠ 星标 476 / forks 60 为 2026-12-05 gh api 实测,属主仓(发行版本体);本卡覆盖整套发行版,注册表以 12 个子包条目分计。

![EduWork 一图总览](03-eduwork.svg)

## 它替谁解决什么问题

高校师生与科研辅助人员要在同一套环境里完成"查文献 → 读资料 → 写报告/PPT → 发邮件 → 管日程",还得满足学校的两道硬约束:模型接入要走**学校统一的网关/账号**(不能人人自己去买 API Key),数据不能被产品方随意上传。直接用 DSH 公版,这两件事都要自己配:接机构网关要手写配置,隐私要自己核;再逐个装文献、邮件、批注、记忆插件,版本 compatibility 各自为战。

EduWork 的做法是发一**整包**:以 DSH 为运行时的桌面发行版(Windows x64 / macOS arm64+x64),预装 13 个教育场景插件,公版**默认关闭** DSH 的额外会话日志、产品操作与设备埋点、插件清单上报与官方会话反馈上传;机构通过 OIDC 接自己的模型网关,甚至可以发自己的机构版(README 给出 `EduWork@ECNU` 作为实践)。

## 适用面:谁该用、谁别用

**适合**:高校/科研机构的师生与行政岗——想要"开箱即用的科研工作台"且学校有兼容的登录网关(LiteLLM OAuth / 实验性 oidc-llm);想在受控环境试点 DSH 的机构 IT(发行版可预设中继与账号登录)。

**不适合**:追求最新 DSH 版本与全插件生态的用户——发行版钉 `DSH 0.2.2-rc.3`,插件集是策展过的子集,不是市场;非教育场景的个人玩家(桌宠/校历/VeryMath 这些随包件与你无关);不能接受 MulanPSL-2.0 / 机构发行策略的人。

**前置条件**:下载平台安装包(官网 ecnu.github.io/EduWork);机构模型接入需要学校网关地址与账号;部分插件(远程访问/VeryMath/外部智能体)默认关闭,需在插件页启用并配置。

## 业务价值

**能算清的**:模型接入从"逐人配置 API Key"变成"机构网关一次接入、自动续期"(README 自述,未实测);文献检索(DBLP/arXiv + BibTeX)、邮件(IMAP/SMTP)、批注、侧聊、记忆等 **12 个注册表子包 + README 另列 3 件**(日历/桌宠/外部智能体)不再逐个挑选安装;发行版每个插件可单独启停,关闭保留配置与数据。

**只是预期**(推断):教学/科研工作流的整体提效;隐私加固的实际效果(README 自述关闭埋点,未审计)。

## 一屏事实

| 项 | 值 |
|----|-----|
| 条目 | 注册表收 **12 个子包**:`ECNU/EduWork#dsh-*`(annotation / auto-approval / decision / knowledge-studio / literature / mail / memory / message-edit / oidc / remote-access / side-chat / verymath),跨 **9 个官方类目**(tools 3、session 2、identity/memory/docs/ui/security/workflow/remote 各 1) |
| 节奏 | 0007 轮先入 6 包,0008 轮再入 6 包;**release `v0.4.15`(2026-12-02)**,pushed 2026-12-06,几乎按日迭代 |
| 自述 | 「基于 DSH 的教育发行版。机构接入 · 资料创作 · 插件与技能」 |
| 星标 | **476★ / 60 forks**(2026-12-05 实测,主仓) |
| 版本钉 | README 徽章自述钉 `DSH 0.2.2-rc.3`;平台 Windows x64 / macOS arm64+x64;License MulanPSL-2.0 |
| 隐私姿态 | 公版默认关闭:额外会话日志、产品操作与设备埋点、插件清单上报、官方会话反馈上传(README「数据与隐私」节自述,未审计) |
| 证据 | ★★:README 全文 + releases + gh api 元数据;**未读任何子包源码** |

## 它到底是什么

**它不是"一个插件",而是一层发行:**以 DSH 为运行时,组合插件、技能和桌面运行环境,面向教育场景重新打包。README 的定位语很自觉——「DSH 提供 Agent 运行时与插件体系;EduWork 复用上游的会话、工具、浏览器与文件能力,维护教育场景的公共组合」。

三个组成部分:

1. **机构接入层**:`dsh-oidc` 经浏览器登录兼容机构网关,发现模型并自动续期(支持 LiteLLM OAuth 与实验性 oidc-llm)——解决"学校统一账号接 AI"这一上游没有标准答案的问题;
2. **教育插件面**:knowledge-studio(资料→报告/演示/导图/测验)、annotation(选段批注留来源编号)、side-chat(带历史快照的侧聊)、literature(DBLP/arXiv/BibTeX)、verymath(数学科研技能管理)、decision(SystemOne 决策服务)、auto-approval(命令与文件越界申请的规则审查,不确定时留人工)、message-edit(经原生分叉编辑已发消息)、memory、mail(IMAP/SMTP)、remote-access(自托管中继 + 端到端加密 + 设备配对撤销);
3. **隐私与发行工艺**:公版关埋点、插件可单独启停、机构可衍生自己的发行版。

## 怎么接进 DSH

它不是"装进 DSH"而是"带着 DSH 走":用户装的是 EduWork 桌面包,内含钉版的 DSH 运行时与预装插件。对上游生态的关系是**消费侧**:12 个子包以标准 DSH 插件形态上架 awesome-dsh-plugin(`ECNU/EduWork/tree/main/packages/<name>`),意味着这些插件理论上也能被公版 DSH 用户单独安装;README 另列 3 件随包件(日历/桌宠/外部智能体)与注册表清单**不重合**(注册表另收 auto-approval/message-edit 两包)——两个清单存在镜像漂移,引用时以各自原文为准。

## 关键实现

★★ 证据级,**未读源码**,以下为 README 自述的机制形状(逐条待源码验证):OIDC 浏览器登录 + 模型发现 + 自动续期;annotation 复用 DSH 输入框与草稿、保留来源编号;side-chat 携历史快照、关闭后归档、可与批注联动;message-edit 走 DSH 原生分叉、原对话归档保留;remote-access 自托管 HTTPS/WebSocket 中继 + 端到端加密 + 本机确认配对 + 设备撤销,含中继服务与部署指南;mail 只查信不动已读状态;decision 依赖外部 SystemOne 服务。

## 为什么它突出

- **形态首例**:注册表 14730 条里第一个成系列的**教育垂直发行版**(12 子包 + 桌面运行环境 + 机构接入叙事);在此之前"发行版/换壳"路线只有终端 TUI(dsh-TUI、tianshu-tui)。
- **机构信号**:华东师范大学 org 直投、官网 + Roadmap issue(#95)+ 机构实践仓(`EduWork@ECNU`)——高校把 DSH 当作可发行的平台,而非工具箱。
- **版本机**:v0.4.15(12-02)近按日发版;0007/0008 连续两轮各入 6 包,是同期最稳定的批量收录来源之一。
- **扩散**:0(0008 delta ③b 无 EduWork 候选)。

## 代价与边界

- **钉版代价**:发行版钉 `DSH 0.2.2-rc.3`,上游升级要等 EduWork 跟进——换壳路线的通用失效面(宿主 API 断裂 → 发行版整体过期)在这里以"整包版本"的形式存在。
- **隐私自述未审计**:「公版已关闭埋点/会话反馈上传」是 README 自述;正常模型与工具调用仍向所选服务发送任务所需内容(README 自己也这么写)。
- **镜像漂移**:README 随包清单(13 件)与注册表收录(12 条)不重合(README 有日历/桌宠/外部智能体,注册表有 auto-approval/message-edit)——两份清单谁是"随包全集"未验证。
- **部分插件默认关闭**(verymath/remote-access/外部智能体),开箱体验 ≠ 全量能力;decision/auto-approval 依赖外部 SystemOne 服务另行配置。
- **未读源码**:本卡全部机制判断停留在 README 级,子包的权限面、数据流、与宿主的耦合方式都没有源码证据。

## 可信度与复现

**读了**:README 全文(gh api,2026-12-05)、releases/latest(v0.4.15)、repo 元数据(stars/forks/pushed)、12 个注册表子包 yml 的自述字段。**没读**:任何子包的源码、安装包本体、EduWork@ECNU 机构仓。

```bash
gh api repos/ECNU/EduWork --jq '{stars:.stargazers_count, pushed:.pushed_at}'
gh api repos/ECNU/EduWork/releases/latest --jq '{tag:.tag_name, published:.published_at}'
ls data/plugins/ | grep ECNU   # 12 个子包条目
```

## 待验证

- 子包源码级复核:oidc 的令牌续期实现、remote-access 中继的端到端加密实现、auto-approval 的审查规则引擎——三者任何一个升 ★★★ 都足以让本卡升级。
- 隐私自述审计:公版关闭埋点的具体手段(构建期剔除还是运行时开关)。
- 钉版 `0.2.2-rc.3` 与上游 0008 轮新增机制(targeted probes / screenshot bust)的兼容窗口。
- README 随包清单与注册表清单漂移的原因(日历/桌宠/外部智能体为何未入册)。
