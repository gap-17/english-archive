#!/usr/bin/env python3
"""给已有 HTML 页面注入学习交互脚本（一次性迁移工具，可重复运行）。

用法：python scripts/patch_interactive.py
只改 <head> 中的 script 引用，不动讲义正文。
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGETS = []
for folder, prefix in (("days", "../"), ("weeks", "../")):
    d = os.path.join(ROOT, folder)
    if os.path.isdir(d):
        TARGETS += [(os.path.join(d, n), prefix) for n in os.listdir(d) if n.endswith(".html")]
TARGETS.append((os.path.join(ROOT, "about.html"), ""))

TAG = '  <script src="{prefix}assets/app.js" defer></script>\n</head>'

changed = 0
for path, prefix in TARGETS:
    text = open(path, encoding="utf-8").read()
    if "assets/app.js" in text:
        continue
    if "</head>" not in text:
        print("跳过（无 head）:", path)
        continue
    text = text.replace("</head>", TAG.format(prefix=prefix), 1)
    open(path, "w", encoding="utf-8").write(text)
    changed += 1
    print("已注入:", path)
print(f"完成，共修改 {changed} 个页面")
