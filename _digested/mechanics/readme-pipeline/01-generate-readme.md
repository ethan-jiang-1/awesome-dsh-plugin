# 01 · generate-readme 逐段机制

> 基线:`upstream/main@edb224dca`(2026-12-19)。**0009 状态:无对应 diff**——`scripts/generate-readme.mjs` 仍 **215 行**,自 0003 至 0009 连续七轮零改动(0001 的增量是 CRLF 归一化 +5 行,全部函数行为与行号均未变)。全文行号已按 `edb224dca` 逐段核实;README 16579 / 16579 高度与分母对账见 [00-map](./00-map.md) §0009。

## 主流程(:86-191)

```text
readEntries()(坏 YAML 在这里以可读消息退出,不打堆栈)
→ validateEntries(有问题列出全部后拒绝生成;仓库里唯一的调用点就是这里 :95,
   所以 icon 这类 schema 规则实际都在这一步落地)
→ orderEntries(CAT_IDS 类序 → url localeCompare)
→ for each locale:
    TOC = [Plugins] + 使用中的类目(带 emoji 前缀,仅非 en)+ [Badge, Disclaimer]
      —— awesome-lint 要求目录是一张单一列表,HTML 注释会把列表劈成两半触发
         remark-lint:awesome-toc,所以 marker 包住整张列表、外壳行也由脚本产出(:44-47)
    PLUGINS = 每类一段 ### 标题 + 条目行 `- [name](url) sep desc`(:140-153)
      —— en 无 emoji 前缀;缺译渲染 BASE_LOCALE(en)并收集 untranslated(:147-148)
    before !== after 时写盘(写模式)/ --check 模式则记 stale(:155-169)
    parsedUrls() 全文集合校验(smuggled / missing 都算 stale,:171-179)
→ untranslated 清单汇报(≥1 条时,:182-186)
→ stale 则 exit 1 并提示 regenerate(:188-191)
    (0001 起 --check 只在 PR 手改 README 时才由 pr-check 调用,现位于
     pr-check.yml:158-213 且比对 PR head 而非 merge ref;
     yml-only PR 由 runner 现场无 --check 生成;合并后由 sync-readme.yml 执行。
     0002 另加一道前置门:PR 改了 README 里的插件行却没带任何
     data/plugins/ 文件 → 直接拒(pr-check.yml:111-157,#5845))
```

**输入一路扩张到 16390 条,投影逻辑始终未变**:`generate-readme` 照旧只读 `url/name/category/description` 四个字段——`icon`(0009 已达 3500 条)和 `tarball`(2840 条)一样**不进 README**(只去 `docs/plugins.json`),README 行格式、TOC 生成、锚点算法一行未动。因此历轮(直至 0009 的 +1660 条)README 行数增量都可完全由数据解释(0009 唯一块外 diff 是 `56aea0233` 删掉 `README.md` 末尾 1 行多余空行)。

## 细节摘录

- **replaceBlock**(:54-62):marker 对丢失或逆序直接 exit 1——手编时不小心吃掉注释是常见事故。
- **escapeRefs**(:117-121):按 code span 切片,偶数段(非代码)才做 `(^|[^\\])\[(?![^\]]*\]\()` 的开括号转义;**0009 实测两个 README 各有 6 条条目依赖 inline link**(0004 为 5、0007 为 7、0008/0009 为 6),不能误伤(:112 注释仍写 "three entries",:115 仍写 "4,279 descriptions",均停在 0001)。
- **破链检查**(:193-202):README 内所有指向 `README*.md` 的链接必须存在(语言切换链接失效会被拦)。
- **category 清单看守**(:204-215):`contributing.md:80` 里必须逐字包含 `CAT_IDS` 反引号拼接串——taxonomy 曾加 usage/vision 后文档仍停在旧十二项,故改为脚本看守。0001 起 `contributing.md` 与 PR 模板(`.github/pull_request_template.md:6`)都已人工同步到含 wsl 的 23 项;PR 模板那份依然无脚本看守(见 00-map)。
- **幂等性**:`before==after` 不写盘打印 "up to date"(:167-169);整个脚本无增量概念,每次全量重建。`sync-readme.yml` 的三轮重试正是建立在这份确定性上。
- **CRLF 归一化(0001 新增,+5 行)**:`normalizeNewlines`(:52)把 `\r\n?` 归一为 `\n`,`parsedUrls` 切行用 `split(/\r?\n/)`(:74)——Windows 下 autocrlf 检出的 README 逻辑内容未变,不应报 stale。"Git sees no content diff" 是判据。(0009 侧证:带 CRLF 的条目文件已从 5→11→15→28→69→83 涨至 **98 个**,而 README 侧从未因此报 stale。)

## 它不做的事

- 不碰 `data/plugins/*`(单向:YAML→README),也不排序重写 YAML;而且它虽然会校验 `icon`,lib 层的 `dumpEntry` 并不写这个字段——任何"读进来再写回去"的工具都会静默丢掉 `icon`;
- 不管站点(tarball 映射、stars、双源 downloads、capabilities、icon 到 `docs/plugins.json` 与详情页的透传都是 `build-site.mjs` 的事);
- 不校验 README 外壳的手工部分(除上述三类守卫)——外壳的评审防线只有 awesome-lint。0004 就是活例:intro 里新增的市场索引 blockquote 是手写的,生成器既不生成也不检查它。

## 与 migrate-to-yaml.mjs 的镜像关系

`migrate-to-yaml.mjs` 是一次性脚本(README→YAML 方向),用同样的 `parseReadme` 正则与 URL join key(`migrate-to-yaml.mjs:20`);两边共享的正则 `/^- \[(.+?)\]\((https:\/\/github\.com\/[^)]+)\) ([—-]) (.+)$/` 是这个仓库事实上的「条目行格式合同」。写死分隔符允许 em-dash 或 hyphen 两变体(`[—-]`),zh 用 em-dash、en 用 hyphen 也因此成为 `locale.sep` 的取值依据(`site/locales.mjs:25, :215`)。**0004 留下的裂缝仍在**:合同里没有 `icon` 的位置,反向脚本走的是 `writeEntry`→`dumpEntry`,而 `dumpEntry`(`lib/entries.mjs:265-274`)只写 `url/name/category/description/tarball`。正反两向对"什么是一个条目"的定义已经不齐,只因为反向脚本一次性、没人再跑而暂时无害。
