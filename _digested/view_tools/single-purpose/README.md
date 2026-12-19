# single-purpose — 单点工具

> 解决一个明确问题:转换、检索、精读、桌面控制、代码仓原生工具链或对接单一托管代理服务。

## 定义

一个插件完成一件明确的事:转换、检索、计算、桌面操作、代码仓读写/受限 Shell 运行时或对接单一服务。判定标准:去掉它就少一种业务能力,而不是少一种工作方式或公共桥接协议。

## 成员(人工确认,6 张 ★★★ 源码卡)

| 条目 | 实时(2026-12-19) | 边车 ⚠(08-19) | 说明 |
|------|---:|---:|------|
| superdesigndev/treg | 11,110★(主仓) / — | 477★ / — | 星标属主项目,DSH 面仅 150 行(一行 MCP + 一页 skill;[01](01-treg.md) ★★★) |
| T-Auto/dsh-ops | 6,456★ / — | — | 跨平台 10-crate `#![forbid(unsafe_code)]` Rust 能力沙箱文件工具链(20 个 `ops_*` 工具 + 凭据围栏)与 Windows 受限 Bash PE 导入表代理/Niubash 运行时;全表 `tools` 类原生第 1([06](06-dsh-ops.md) ★★★) |
| taxueseek/argo#dsh-plugin | 295★(主仓) / 7,031/mo | 101★ / — | 统一搜索 + 证据核验;主项目约 20 万行 Python,插件 6,561 行;默认只露 2 个原生工具([02](02-argo.md) ★★★) |
| zhaoolee/notes#dsh-plugin | 360★(主仓) / 779/mo | 147★ / — | 对话→便签双通道;插件 808 行 HTTP 客户端,PNG 由服务端 headless Chromium 渲染,默认出网;**`frozen`**(`dsh-plugin/` 停更于 `2026-08-15`)([03](03-notes.md) ★★★) |
| Anionex/dsh-computer-use | 120★ / 4,591/mo | 22★ / 360 | macOS Accessibility 快照 + `stateHash` 重校验;182 个测试([04](04-dsh-computer-use.md) ★★★) |
| xiehuan123/dsh-deepread | 75★ / 2,222/mo | 20★ / 1,974 | 五种精读模式共用「分段提炼 → 合并」流水线;预算 preflight + 后台 jobs;**`stale`**(末次提交 `2026-09-11`,停更 99 天)([05](05-dsh-deepread.md) ★★★) |

## 立卡条件

≥800 星(工具类头部门槛高于其他类)。

> 历史破例:前 5 张卡初立时边车星标均未达 800,按“类内头部 + 五种接入形态(托管 MCP 薄壳 / 自研重客户端 / 服务端渲染 HTTP 客户端 / 桌面控制参考实现 / 精读工作流)”立 ★★★ 源码卡;第 6 张 `dsh-ops`(2026-12-19 实测 6,456★,原生仓)已远超 800★ 门槛并补齐“原生系统级 Rust 能力沙箱工具链”第六种形态。默认门槛未变。

## 生长

**“单点工具”已演化出六种完全不同的实现代价**:

- **`treg`** 是 150 行 vendor 适配层——一行远程 MCP + 一页生成的 `SKILL.md`,4,197 个 endpoint、凭据注入、计费全在托管服务后面。它可抄,但抄了只得到“指向同一服务的配置”。
- **`dsh-ops`** 是**系统级原生执行运行时**——36.9k 行 TS 控制平面 + 51.3k 行 `#![forbid(unsafe_code)]` Rust(`cap-std` 能力句柄,10 crates)与 Windows MSYS2 PE 导入表重定向 C++ 代理/Niubash 载荷 + 61.9k 行测试;20 个 `ops_*` 工具严格过 DSH `sandboxPolicy`/`approval` 并附加默认拦截 13 类凭据路径的围栏,代价是极窄的 Node(`^24.22.3 || >=26.13.1`)与 DSH(`0.2.3`/`0.3.0`)版本地板,以及 Windows 可选 Bash 载荷的 GPL/LGPL 许可审查。
- **`argo`** 是 4 千行自研 DSH 客户端——17 个文件、6,561 行(其中 718 行原生工具由 Python 生成),底下是 198,081 行 Python 的搜索基础设施;默认只暴露 2 个原生工具,其余按需。它不可抄,因为能力在主项目。
- **`notes`** 是 808 行 HTTP 客户端——两条能力共用一个工具的一次 if/else:不配置 `baseUrl` 就默认 POST 作者的演示服务器,由服务端 Playwright+Chromium 截本应用前端出 PNG;配置了 `baseUrl` 才走自建服务整工作区读改写。渲染、分页、图片落盘都不在插件里。
- **`computer-use`** 是**机制密度型参考实现**——macOS Accessibility 快照 + `stateHash` 动作前重校验 + scoped permissions + 182 个测试;实时月下载 4,591/mo(2026-12-19)。它卖的不是“接一个服务”,是“怎么安全地驱动桌面”。
- **`deepread`** 是**工作流型单点工具**——五种模式其实是同一条 `splitChunks(6000 字/20 段) → 逐段 JSON 提炼 → 合并` 的参数化;外面套预算 preflight(零模型调用)、URL 缓存与官方 `jobs`(可取消、无恢复)。

**读 `tools` 的头部仍必须把主仓星标与原生体量拆开**:主仓 11,110★ 的 `treg` 在 DSH 侧只有 150 行,而原生建仓两个多月冲到 **6,456★** 的 `dsh-ops` 以近 9 万行 TS/Rust/C++ 源码成为 `tools` 类首个真正的高星原生重工程样本,并已出现 `xinspark/dsh-win-pwsh7` 双向伴侣与 `dsh-ops-pro` 衍生形态。
