#!/usr/bin/env node
// SVG 质量体检器：覆盖 `_digested/`、`_faq_on_digested/`、`_leverage/` 全部 SVG。
// 检查：严格 UTF-8、真实 XML 解析（复用 python3 ElementTree）、viewBox、
// 裸 Markdown 反引号、微缩字号(<9px)、累计 translate 右边界溢出估算、
// 过期 Sync 哈希（5e7dc7eb / 38976afd）、文字密度与 Markdown *.svg 引用存在性。
// 用法：
//   node _digested/check-svgs.mjs          # 全仓体检报告（严格拦截 figures/ 与 XML/反引号/过期/微字号）
//   node _digested/check-svgs.mjs --all    # 显示全部警告详情

import { spawnSync } from 'node:child_process';
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const repoRoot = resolve(here, '..');
const roots = ['_digested', '_faq_on_digested', '_leverage'];
const showAll = process.argv.includes('--all');

// 收集 SVG 与 Markdown
const svgs = [];
const mds = [];
for (const root of roots) {
  (function walk(dir) {
    for (const ent of readdirSync(join(repoRoot, dir), { withFileTypes: true })) {
      const rel = join(dir, ent.name);
      if (ent.isDirectory()) walk(rel);
      else if (ent.name.endsWith('.svg')) svgs.push(rel);
      else if (ent.name.endsWith('.md')) mds.push(rel);
    }
  })(root);
}
svgs.sort();
mds.sort();

// 1. 核查 Markdown 内引用的 *.svg 文件全部存在
const brokenRefs = [];
for (const rel of mds) {
  const txt = readFileSync(join(repoRoot, rel), 'utf8');
  let inFence = false;
  txt.split('\n').forEach((line, idx) => {
    if (/^(```|~~~)/.test(line.trim())) { inFence = !inFence; return; }
    if (inFence) return;
    for (const m of line.matchAll(/\[[^\]]*\]\(([^)\s#]+\.svg)(?: "[^"]*")?\)/g)) {
      if (/^https?:/.test(m[1])) continue;
      const abs = resolve(dirname(join(repoRoot, rel)), decodeURIComponent(m[1]));
      if (!existsSync(abs)) brokenRefs.push(`${rel}:${idx + 1} -> ${m[1]}`);
    }
  });
}

// 2. 用 Python ElementTree 一次性精确校验全部 SVG（含累计 translate 偏移）
const pyScript = String.raw`
import json, re, sys, xml.etree.ElementTree as ET
from pathlib import Path

root_dir = Path(sys.argv[1])
paths = json.loads(sys.stdin.read())
STALE = ['5e7dc7eb', '38976afd', 'c18ba4a0', '4693e5a8', 'b4d0049a', 'efe602e7', '29b3ed46']

def est_w(s, fs):
    w = 0.0
    for ch in s:
        if ord(ch) > 127:
            w += fs * 1.02
        elif ch.isupper():
            w += fs * 0.66
        else:
            w += fs * 0.56
    return w

def parse_translate(t):
    dx = dy = 0.0
    if not t:
        return dx, dy
    for m in re.finditer(r'translate\(\s*([+-]?\d*\.?\d+)(?:[\s,]+([+-]?\d*\.?\d+))?\s*\)', t):
        dx += float(m.group(1))
        if m.group(2) is not None:
            dy += float(m.group(2))
    return dx, dy

out = []
for rel in paths:
    p = root_dir / rel
    item = {'file': rel, 'errors': [], 'warnings': [], 'chars': 0, 'nodes': 0, 'overflows': []}
    try:
        raw = p.read_bytes().decode('utf-8')
    except UnicodeDecodeError:
        item['errors'].append('非严格 UTF-8')
        out.append(item)
        continue
    try:
        svg = ET.fromstring(raw)
    except ET.ParseError as e:
        item['errors'].append(f'XML 解析失败: {e}')
        out.append(item)
        continue
    vb = svg.attrib.get('viewBox', '')
    if not vb:
        item['errors'].append('缺 viewBox')
        cw = float(re.sub(r'[^\d.]', '', svg.attrib.get('width', '960')) or 960)
    else:
        parts = re.split(r'[ ,]+', vb.strip())
        cw = float(parts[2]) if len(parts) == 4 else 960.0

    # DFS 累加 translate
    all_text = []
    def walk(el, ox, oy, inherited_fs):
        dx, dy = parse_translate(el.attrib.get('transform', ''))
        nx, ny = ox + dx, oy + dy
        fs = inherited_fs
        if 'font-size' in el.attrib:
            try:
                fs = float(re.sub(r'px$', '', el.attrib['font-size'].strip()))
            except ValueError:
                pass
        tag = el.tag.split('}')[-1]
        if tag == 'text':
            t = ''.join(el.itertext()).strip()
            if t:
                all_text.append(t)
                item['nodes'] += 1
                item['chars'] += len(t)
                if chr(96) in t:
                    item['errors'].append(f'裸反引号: {t[:44]}')
                if fs < 9.0:
                    item['errors'].append(f'字号过小({fs}px): {t[:36]}')
                tx = el.attrib.get('x', '0')
                try:
                    x = float(re.sub(r'px$', '', tx.strip())) + nx
                    anchor = el.attrib.get('text-anchor', 'start')
                    w = est_w(t, fs)
                    right = x + w if anchor == 'start' else (x + w / 2 if anchor == 'middle' else x)
                    if right > cw - 4:
                        item['overflows'].append(f'x={x:.0f} estR={right:.0f}>{cw:.0f} "{t[:28]}"')
                except ValueError:
                    pass
            return
        for ch in el:
            walk(ch, nx, ny, fs)

    walk(svg, 0.0, 0.0, 12.0)
    joined = ' '.join(all_text)
    for h in STALE:
        if h in joined:
            item['errors'].append(f'含过期 Sync 哈希: {h}')
    if item['chars'] > 2200:
        item['warnings'].append(f'文字过密({item["chars"]} 字/{item["nodes"]} 节点)')
    elif item['chars'] > 1600:
        item['warnings'].append(f'文字偏密({item["chars"]} 字/{item["nodes"]} 节点)')
    out.append(item)

print(json.dumps(out, ensure_ascii=False))
`;

const res = spawnSync('python3', ['-c', pyScript, repoRoot], {
  input: JSON.stringify(svgs),
  encoding: 'utf8',
  maxBuffer: 20 * 1024 * 1024,
});
if (res.status !== 0) {
  console.error(res.stderr || 'python3 校验失败');
  process.exit(1);
}
const report = JSON.parse(res.stdout);

const isStrict = (f) => f.includes('/figures/');
let strictErrors = 0;
let legacyErrors = 0;
let legacyOverflowFiles = 0;
let denseFiles = 0;

for (const r of report) {
  const strict = isStrict(r.file);
  if (r.warnings.length) denseFiles += 1;
  if (r.overflows.length) {
    if (strict) {
      strictErrors += r.overflows.length;
      console.error(`✗ [figures 溢出] ${r.file} (${r.overflows.length} 处): ${r.overflows[0]}`);
    } else {
      legacyOverflowFiles += 1;
      if (showAll) console.log(`! [存量溢出] ${r.file} (${r.overflows.length} 处): ${r.overflows[0]}`);
    }
  }
  for (const e of r.errors) {
    if (strict) {
      strictErrors += 1;
      console.error(`✗ [figures] ${r.file}: ${e}`);
    } else {
      legacyErrors += 1;
      if (showAll) console.log(`! [存量错误] ${r.file}: ${e}`);
    }
  }
  if (showAll && r.warnings.length) {
    console.log(`· [密度] ${r.file}: ${r.warnings.join('; ')}`);
  }
}

for (const b of brokenRefs) {
  strictErrors += 1;
  console.error(`✗ [断链] ${b}`);
}

const figCount = report.filter((r) => isStrict(r.file)).length;
console.log(
  `SVG 体检汇总：共 ${report.length} 张（figures/ 严格档 ${figCount} 张） | ` +
  `断链 ${brokenRefs.length} | figures 错误/溢出 ${strictErrors} | ` +
  `存量硬伤 ${legacyErrors} 项 · 存量右溢 ${legacyOverflowFiles} 张 · 偏密/过密 ${denseFiles} 张`
);

if (strictErrors > 0) process.exit(1);
