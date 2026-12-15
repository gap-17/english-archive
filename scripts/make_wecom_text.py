#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 2026-12-14 两页 HTML 转为纯文字投递稿（保留逐句对照/拆解/80词总表 + 真题要点），按 20480 字节拆分。"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(os.path.dirname(ROOT), ".workbuddy", "wecom-out")
LIMIT = 20480

def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s).strip()

def clean(s):
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()

def strip_comment(t):
    return re.sub(r"<!--.*?-->", "", t, count=1, flags=re.S)

# ---------- 长文页 ----------
day = strip_comment(open(os.path.join(ROOT, "days", "2026-12-14.html"), encoding="utf-8").read())
lines = []
lines.append("## 每日长文精读 · 2026-12-14（第 12 期）")
m = re.search(r'<p class="meta">(.*?)</p>', day, re.S)
if m:
    lines.append(strip_tags(m.group(1)))

lines.append("\n### 一、英文原文（逐句对照）")
for en, zh, note in re.findall(
        r'<div class="entry"><div class="en">(.*?)</div>\s*<div class="zh">(.*?)</div>\s*<div class="note">(.*?)</div></div>', day, re.S):
    lines.append(strip_tags(en))
    lines.append(strip_tags(zh))
    lines.append(strip_tags(note))
    lines.append("")

lines.append("### 二、长难句拆解")
for title, core, mod, trans in re.findall(
        r'<div class="breakdown"><h3>(.*?)</h3>\s*<p><span class="label">主干：</span>(.*?)</p>\s*'
        r'<p><span class="label">修饰：</span>(.*?)</p>\s*<p><span class="label">参考译文：</span>(.*?)</p></div>', day, re.S):
    lines.append("【" + strip_tags(title) + "】")
    lines.append("主干：" + strip_tags(core))
    lines.append("修饰：" + strip_tags(mod))
    lines.append("参考译文：" + strip_tags(trans))
    lines.append("")

lines.append("### 四、今日 80 词总表（word | 来源 | 句中义或释义 | 是否融入）")
wt = re.search(r'<h2>四、今日 80 词总表</h2>\s*<table>.*?<tbody>(.*?)</tbody></table>', day, re.S)
if wt:
    for tr in re.findall(r"<tr>(.*?)</tr>", wt.group(1), re.S):
        cells = [strip_tags(td) for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if cells:
            lines.append(" | ".join(cells))

# ---------- 真题要点 ----------
exam = strip_comment(open(os.path.join(ROOT, "exam", "2026-12-14.html"), encoding="utf-8").read())
lines.append("\n### 真题精读要点")
lines.append("年份：2019 ｜ 题型：细节题×2 / 推理题×2 / 主旨大意题 ｜ 来源：2019 考研英语（一）Text 4 · 第 36–40 题")
ans_summary = {
    "36": "裁决将使更多网购者缴纳销售税。",
    "37": "被推翻的旧裁决被各州认为不利。",
    "38": "实体存在规则损害了公平竞争。",
    "39": "大型连锁经营者最欢迎该裁决。",
    "40": "作者客观陈述裁决并讨论其后果。",
}
qblocks = re.findall(r'<div class="question" data-answer="([A-D])">\s*<h3>第 (\d+) 题 <span class="qtype">(.*?)</span></h3>', exam)
for ans, num, typ in qblocks:
    lines.append(f"第{num}题（{typ}）答案 {ans}：{ans_summary.get(num, '')}")

text = clean("\n".join(lines))
os.makedirs(OUT_DIR, exist_ok=True)

# 首条加抬头
header = "【发给群聊『英语长文阅读』】2026-12-14 考研英语精读讲义（长文 + 2019 真题 Text 4）\n\n"
full = header + text
data = full.encode("utf-8")
print("总字节:", len(data))

if len(data) <= LIMIT:
    parts = [full]
else:
    parts = []
    cur = header
    cur_len = len(cur.encode("utf-8"))
    for para in text.split("\n"):
        pline = para + "\n"
        b = len(pline.encode("utf-8"))
        if cur_len + b > LIMIT:
            parts.append(cur)
            cur = pline
            cur_len = b
        else:
            cur += pline
            cur_len += b
    if cur.strip():
        parts.append(cur)

for i, p in enumerate(parts, 1):
    pb = len(p.encode("utf-8"))
    idx = f"① " if i == 1 else (f"② " if i == 2 else (f"③ " if i == 3 else f"[{i}] "))
    path = os.path.join(OUT_DIR, f"2026-12-14-part{i}.txt")
    open(path, "w", encoding="utf-8").write(idx + p)
    print(f"part{i}: {len((idx+p).encode('utf-8'))} bytes -> {path}")
