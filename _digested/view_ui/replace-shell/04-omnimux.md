---
kind: card
domain: ui
subcategory: replace-shell
repo: omnimux-ai/omnimux-client
evidence: 2
status: active
asof: 2026-12-05
---

# OmniMux — 基于 DSH 的本地 AI 视频工作室:电商/UGC 广告的桌面发行版

> 证据等级:★★(README/releases 级;**未读源码**。参考坐标:`omnimux-ai/omnimux-client` release `v2.0.29`(2026-12-05 发布),README 为 2026-12-05 经 gh api 读取的版本;注册表基线 `9dd2d8e54`)。
> ⚠ 星标 175 / forks 6 为 2026-12-05 gh api 实测,属主仓(发行版本体);本卡覆盖整套发行版,注册表以 3 个子包条目分计。

![OmniMux 一图总览](04-omnimux.svg)

## 它替谁解决什么问题

电商卖家与 UGC 广告主每天要产出大量商品短视频:真人出镜成本高、外包一条几十到几百元、自建剪辑团队不现实;市面云工具按条收费且素材必须上传到别人的云。他们要的是"本地跑、可批产、Agent 能代剪"的视频工作室——给一段商品素材和一个卖点,产出成片并批量变体。

OmniMux 的答案是**一套装在桌面上的 DSH 发行版**:本地优先的 AI 视频生成器 + 多模态工作流画布 + 数字人资产库 + 多轨剪辑器,macOS/Windows 双端,宣称"你与 AI Agent 共剪"(co-edited)。它把剪藏(clipe)、市场(market)、工作流(workflow)三个能力面以标准 DSH 插件形态上架,既服务自己的桌面产品,也单独进入 awesome-dsh-plugin 生态。

## 适用面:谁该用、谁别用

**适合**:电商/UGC 广告的内容团队与个人卖家——需要本地渲染(WebCodecs/WebGPU 本地导出 MP4,素材不出本机)、批量变体、Agent 协同剪辑;想要可视化 DAG 编排视频生产流程的进阶用户;接受 AGPL-3.0/商业双许可的中小团队。

**不适合**:需要云端多人协作剪辑的团队(定位是 local-first 单机);对 AGPL 敏感、想做闭源分发的商业化团队(商用需走 Commercial 许可);只想装一个轻量插件的 DSH 用户——它的主体是桌面应用,三个子包只是能力面。

**前置条件**:官网下载 macOS/Windows 安装包;模型服务自行接入;三个子包可单独装进公版 DSH(clip 需要支持 WebCodecs/WebGPU 的界面环境)。

## 业务价值

**能算清的**:本地导出 MP4——渲染不按条计费、素材不出本机(相对云工具每条几十到几百元的成本,量产后差价可直接计算);3 个子包(时间轴剪辑 / 插件技能市场 / DAG 工作流画布)一次安装;release `v2.0.29`(2026-12-05)几乎按日迭代,问题修复窗口短。

**只是预期**(推断):AI 代剪的成片质量与效率提升;数字人资产库的可用性;工作流画布对批产链路的实际提速——均无第三方实测。

## 一屏事实

| 项 | 值 |
|----|-----|
| 条目 | 注册表收 **3 个子包**:`omnimux-ai/omnimux-client#omnimux-clip`(tools)、`#omnimux-market`(market)、`#omnimux-workflow`(workflow),0008 轮一轮同上 |
| 节奏 | **release `v2.0.29`(2026-12-05 发布)**,pushed 2026-12-06,版本号按日跳动;CI 徽章在 README 头部 |
| 自述 | 「Open-Source Local AI Video Studio & Editor for E-Commerce & UGC Ads — built on DeepSeek Harness,co-edited by you and your AI Agent」 |
| 星标 | **175★ / 6 forks**(2026-12-05 实测,主仓) |
| 许可 | **AGPL-3.0 / Commercial 双许可**;官网 omnimux.ai;社区 Discord/X/微信 |
| 子包自述 | clip:多轨非线性时间轴 + WebCodecs/WebGPU 本地 MP4 导出 + Agent 协同剪辑;market:技能/插件/专家/连接器四标签市场面板;workflow:React Flow 可视化 DAG 无限画布,拓扑子图调度 + 断点恢复 + 本地文件存储 |
| 证据 | ★★:README 全文 + releases + 子包注册表自述;**未读源码** |

## 它到底是什么

**它不是"视频剪辑插件",而是把 DSH 当运行时的垂直桌面发行版**——与 EduWork(教育发行版)同构,垂直在电商/UGC 广告视频生产。四层形状(README「Architecture」节自述,未验证):

1. **桌面壳**:macOS/Windows 应用,本地优先,渲染走浏览器同源栈(WebCodecs/WebGPU);
2. **DSH 运行时**:Agent 会话、工具调用、技能体系复用上游;
3. **三个能力面插件**:clip(时间轴剪辑)、market(生态分发入口——它甚至内置了一个自己的"市场面板",与 dsh-market 同位竞争)、workflow(React Flow DAG 画布,拓扑子图调度 + 断点恢复);
4. **云资产与模型**:数字人资产库与模型接入(README「Cloud Assets / Models」节,细节未读)。

对上游生态最有意味的是 `omnimux-market`:一个第三方在 DSH 上自建插件/技能市场面板——分发轨道出现了**第二个市场入口**(第一个是 `dsh-market/dsh-market`,13.6k★)。

## 怎么接进 DSH

三个子包以标准 DSH 插件形态上架(`omnimux-ai/omnimux-client/tree/main/plugins/plugins/<name>`),公版 DSH 用户可单独安装;但产品的完整体验(桌面壳、资产库、云资产)只在其自家安装包内。即:**注册表条目是发行版的接口面,不是发行版本身**——引用其下载/星标数据时注意量纲属于主仓。

## 关键实现

★★ 证据级,**未读源码**,以下为子包注册表自述的机制形状(逐条待源码验证):clip 的"基于 WebCodecs 与 WebGPU 的本地 MP4 导出"与"Agent 时间轴协同剪辑工具";workflow 的"React Flow 可视化 DAG、拓扑子图调度、断点恢复、本地文件存储";market 的四标签面板与托管 MCP 连接器安装。

## 为什么它突出

- **形态第二例**:继 EduWork 之后,0008 轮第二个"基于 DSH 的桌面垂直发行版"——且是**商业公司形态**(官网 + 双许可 + 社区矩阵),不是高校公益项目;DSH 的"被发行"从教育扩到了电商内容生产。
- **版本机**:v2.0.29(12-05)、pushed 12-06,发版密度全注册表罕见;CI 徽章前置。
- **市场面板omnimux-market**:第三方自建 DSH 生态分发入口,与 dsh-market 构成直接竞争关系——分发轨道从单点变成赛马。
- **扩散**:0(0008 delta ③b 无 omnimux 候选)。

## 代价与边界

- **AGPL-3.0 传染性**:基于它二次分发的桌面产品需开源或购商业许可——对想"抄发行版工艺"的团队,这条比 EduWork(MulanPSL-2.0)苛刻得多。
- **主体不在注册表**:桌面壳、资产库、云资产全部在注册表之外;只装 3 个子包拿不到产品主体,量纲(175★)属于主仓而非插件。
- **未读源码**:clip 的本地导出管线、workflow 的断点恢复语义、market 面板与 dsh-market 的兼容/冲突关系均无源码证据。
- **6 forks 对 175★**:星/fork 比 29,可能是早期自然量,也可能有营销放大;按 AGENTS.md 异常比提醒,未交叉核验前只作 ★ 级线索。

## 可信度与复现

**读了**:README 全文(gh api,2026-12-05)、releases/latest(v2.0.29)、repo 元数据、3 个子包注册表 yml 自述。**没读**:任何子包源码、桌面安装包、omnimux.ai 官网内容。

```bash
gh api repos/omnimux-ai/omnimux-client --jq '{stars:.stargazers_count, pushed:.pushed_at}'
gh api repos/omnimux-ai/omnimux-client/releases/latest --jq '{tag:.tag_name, published:.published_at}'
cat data/plugins/omnimux-ai__omnimux-client--plugins-plugins-omnimux-clip.yml
```

## 待验证

- clip 源码级复核:WebCodecs/WebGPU 本地导出管线与 Agent 协同剪辑的工具协议——升 ★★★ 的首选入口。
- omnimux-market 与 dsh-market 的关系:是否兼容同一 bundle 格式、是否有互导路径、对上游分发轨道意味着什么。
- workflow 的断点恢复与 dsh 原生 session/续跑机制的关系(复用还是平行实现)。
- 星/fork 比异常(29)是否需要下载量交叉核验。
