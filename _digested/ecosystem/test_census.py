#!/usr/bin/env python3
"""census.py 的回归测试:重点防 YAML 解析器静默吞行与漏分母。

运行:python3 -m unittest _digested/ecosystem/test_census.py
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "census", Path(__file__).resolve().parent / "census.py")
census = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(census)


def parse_text(content):
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "sample.yml"
        p.write_text(content, encoding="utf-8")
        return census.parse_yml(p)


class CensusParserTest(unittest.TestCase):
    def test_apostrophe_in_plain_en_does_not_swallow_zh(self):
        doc = parse_text(
            "url: https://github.com/a/b\n"
            "name: a/b\n"
            "category: ui\n"
            "description:\n"
            "  en: Don't swallow the user's next line when apostrophes are odd\n"
            "  zh: 不应该被英文撇号吞掉的中文描述\n"
        )
        self.assertEqual(
            doc["description.en"],
            "Don't swallow the user's next line when apostrophes are odd",
        )
        self.assertEqual(doc["description.zh"], "不应该被英文撇号吞掉的中文描述")

    def test_zh_before_en_with_apostrophe_does_not_swallow_icon(self):
        doc = parse_text(
            "url: https://github.com/a/b\n"
            "name: a/b\n"
            "category: tools\n"
            "description:\n"
            "  zh: 中文在前\n"
            "  en: Summary of user's session\n"
            "icon: https://raw.githubusercontent.com/a/b/main/icon.png\n"
        )
        self.assertEqual(doc["description.zh"], "中文在前")
        self.assertEqual(doc["description.en"], "Summary of user's session")
        self.assertEqual(doc["icon"], "https://raw.githubusercontent.com/a/b/main/icon.png")

    def test_multiline_double_quoted_with_internal_apostrophe(self):
        doc = parse_text(
            "url: https://github.com/a/b\n"
            "name: a/b\n"
            "category: vision\n"
            "description:\n"
            '  en: "Generate images on the user\'s GPU\n'
            '    over local HTTP API."\n'
            '  zh: "在用户本地 GPU 上\n'
            '    直接生图。"\n'
        )
        self.assertEqual(
            doc["description.en"],
            "Generate images on the user's GPU over local HTTP API.",
        )
        self.assertEqual(doc["description.zh"], "在用户本地 GPU 上 直接生图。")

    def test_multiline_single_quoted_with_escaped_quote(self):
        doc = parse_text(
            "url: https://github.com/a/b\n"
            "name: a/b\n"
            "category: ui\n"
            "description:\n"
            "  en: 'Adds \"open\" menu to user''s\n"
            "    Explorer menu.'\n"
            "  zh: '加入右键菜单'\n"
        )
        self.assertEqual(doc["description.en"], 'Adds "open" menu to user\'s Explorer menu.')
        self.assertEqual(doc["description.zh"], "加入右键菜单")

    def test_block_scalar_folded(self):
        doc = parse_text(
            "url: https://github.com/a/b\n"
            "name: a/b\n"
            "category: ui\n"
            "description:\n"
            "  en: >-\n"
            "    Line one of folded block\n"
            "    and line two.\n"
            "  zh: >-\n"
            "    第一行中文\n"
            "    第二行中文。\n"
            "icon: https://raw.githubusercontent.com/a/b/main/i.png\n"
        )
        self.assertEqual(doc["description.en"], "Line one of folded block and line two.")
        self.assertEqual(doc["description.zh"], "第一行中文 第二行中文。")
        self.assertEqual(doc["icon"], "https://raw.githubusercontent.com/a/b/main/i.png")

    def test_json_in_yml_and_inline_comment_and_whole_indent(self):
        jdoc = parse_text(
            '{"url":"https://github.com/a/b","name":"a/b","category":"dev",'
            '"description":{"en":"e","zh":"z"}}\n'
        )
        self.assertEqual(jdoc["description.zh"], "z")
        idoc = parse_text(
            "   url: https://github.com/a/b#sub\n"
            "   name: a/b\n"
            "   category: tools # comment from template\n"
            "   description:\n"
            "     en: ok\n"
            "     zh: 好\n"
        )
        self.assertEqual(idoc["category"], "tools")
        self.assertEqual(idoc["url"], "https://github.com/a/b#sub")
        self.assertEqual(idoc["description.zh"], "好")
        self.assertTrue(census.is_monorepo_subpath(idoc["url"]))


if __name__ == "__main__":
    unittest.main()
