# runtime-forks — 整树分叉或 vendor 上游内核

> D1 层:把上游 `dsh-superagent` 的代码搬过来,改部署面;或把它的 `core/` 原样 vendor 进自己的仓。**本子分类 7 个成员,已立 4 张卡(01–04);ctrl439、adapt、dingtalk 留待下一轮。** 实时星标与下载来自 2026-12-19 快照(`_data/health.md` / `radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json`)。

## 定义

同时满足两条:

1. 仓库里有上游代码(整树 `src/` 同名文件,或 `core/` vendor 目录);
2. 复用上游的领域模型(Source/Policy/Ticket/Mandate/Assignment),不是另写一套。

按"改了多少"再分:

- **深分叉**:上游源文件基本都在、且多数有实质改动(HiSeax 92/92 全改;ctrl439 110 个 TS/TSX 里 58 个逐字节相同;dingtalk 整树 133 个 `src/` 文件,保留 `github-watch`/`feishu-watch` 并新增 `dingtalk-watch`);
- **薄分叉**:只动部署面(desktop 只改 7 个 `src` 文件);
- **vendor**:只搬纯内核(open-a2a-net 的 `src/superagent/upstream/` 15 文件 / 2,088 行,逐字节相同)。

## 成员

| 条目 | 实时声量(12-19) | 形态 | 改了什么 | 卡 / 深读 |
|------|----------------:|------|----------|-----------|
| `HiSeax/dsh-windows-superagent` | **143★** / npm — | 深分叉 | Windows 路径/进程/服务 + 微信 iLink + 看板;92/92 文件改,+22 新文件 | [01-hiseax](01-hiseax.md) · [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/01-windows-hiseax.md) |
| `mengzhongjie/dsh-superagent-local` | **12★** / npm — | 深分叉 | 改成"本机工作区"版:workspace→主会话→工单→worker;同包名/id | [02-local](02-local.md) · [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/02-local-fork.md) |
| `NelsonLongXiang/dsh-open-a2a-net` | **11★** / npm **9,832/月** | vendor | 只搬 `core/` 15 文件 + 2 个测试,逐字节相同;外层换 A2A | [03-nelson](03-nelson.md) · [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/06-vendored-engine-a2a.md) |
| `jinghuaihuaxiang-star/dsh-superagent-desktop` | **2★** / npm **1,138/月** | 薄分叉 | 装进现有 profile、默认 `stateDir`、peer 放宽;pushed 2026-11-09 | [04-desktop](04-desktop.md) · [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/03-desktop-fork.md) |
| `chenkai2/dsh-superagent-dingtalk` | 0★ / npm **9,652/月** | 深分叉(`is_fork: true`) | 0008 新增(`@5a82b88c`, `@chenkai114/dsh-superagent-dingtalk@0.0.50`):完整上游运行时分叉(133 个 `src/` 文件),在 `github-watch`/`feishu-watch` 旁新增 `dingtalk-watch` 钉钉来源,**非薄 D2 插件** | 未立卡(待下轮评估) |
| `439436269-ctrl/dsh-superagent` | 0★(11-26) | 深分叉 | 多仓 + IM 桥(钉钉/企微);GitHub 真 fork,npm 0.3.0 | [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/05-multi-repo-im-fork.md) |
| `DASHAN-0079/dsh-superagent-adapt` | 0★(11-26) | 整树适配 | 上游源码改到 DSH 0.2.2-rc.3;1213 例等价性测试 | [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/04-adapt-fork.md) |

## 读法

- **先看上游文件命中率**:`diff -rq` 或 `cmp` 上游 `src/` 与目标仓;命中率越高,升级债越大。
- **再看宿主钉版与真身**:别被名字骗——像 `chenkai2/dsh-superagent-dingtalk` 注册表自述像单个钉钉 Source,实读 `package.json`/`cordis.patch.yml` 却是完整运行时分叉(同 id `dsh-superagent` + `github-watch`/`feishu-watch`/`dingtalk-watch`)。
- **最后看它补的面**:Windows、本机、桌面、版本适配、多仓、A2A、钉钉——每家只补一个,没有一家全补。

## 立卡条件

默认 ≥500★ 或被 ≥5 个条目引用其协议;本层只有 HiSeax 过百星。已按机制例外立 4 张:HiSeax(深分叉 + 唯一过百星)、local(本机模式)、nelson(vendor 不变量)、desktop(2★ 但有稳定 npm 分发样本)。剩余 ctrl439(多仓 + IM 桥)、adapt(版本适配)与 0008 新增的 `chenkai2/dsh-superagent-dingtalk`(0★ 但 npm 月下载 9,652、含钉钉 Stream + `dws` CLI 完整分叉)留待下一轮按实装价值评估是否补卡。
