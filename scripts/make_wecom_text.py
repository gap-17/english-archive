#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 2026-12-31 两页 HTML 转为纯文字投递稿（保留逐句对照/拆解/80词总表 + 真题要点），按 20480 字节拆分。"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(os.path.dirname(ROOT), ".workbuddy", "wecom-out")
LIMIT = 20480
DATE = "2026-12-31"
ISSUE = 22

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
day = strip_comment(open(os.path.join(ROOT, "days", DATE + ".html"), encoding="utf-8").read())
lines = []
lines.append(f"## 每日长文精读 · {DATE}（第 {ISSUE} 期）")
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
        r'<p><span class="label">修饰：</span>(.*?)</p>\s*<p><span class="label">参考译文：</span>(.*?)</p>\s*</div>', day, re.S):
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
exam = strip_comment(open(os.path.join(ROOT, "exam", DATE + ".html"), encoding="utf-8").read())
lines.append("\n### 真题精读要点")
lines.append("年份：2022 ｜ 题型：细节题 / 推理题 ｜ 来源：2022 考研英语（一）Text 1 · 第 21–25 题")
lines.append("主题：塑料艺术品的保存难题——博物馆里的「定时炸弹」与时代记忆")
ans_summary = {
    "21": "塑料开裂、渗出添加剂、融成泥浆，博物馆的困难在于维护塑料藏品（A）。",
    "22": "Van Oosten 称先驱配料不准、成品已是「定时炸弹」，即某些塑料制品天生有缺陷（C）。",
    "23": "聚氨酯泡沫怕光易碎，博物馆将部分作品锁进暗处是为避免进一步受损（D）。",
    "24": "旧物持续劣化且可降解塑料增多，作者认为塑料保存将更具挑战性（D）。",
    "25": "Ferreira 认为今天收藏与保存什么将决定后人如何评价我们，具有深远历史意义（B）。",
}
qblocks = re.findall(r'<div class="question" data-answer="([A-D])">\s*<h3>第 (\d+) 题 <span class="qtype">(.*?)</span></h3>', exam)
for ans, num, typ in qblocks:
    lines.append(f"第{num}题（{typ}）答案 {ans}：{ans_summary.get(num, '')}")

text = clean("\n".join(lines))
os.makedirs(OUT_DIR, exist_ok=True)

header = f"【发给群聊『英语长文阅读』】{DATE} 考研英语精读讲义（长文 + 2022 真题 Text 1）\n\n"
full = header + text
data = full.encode("utf-8")
print("总字节:", len(data))

if len(data) <= LIMIT:
    parts = [full]
else:
    # 优先在「真题精读要点」处自然分条，避免把该节标题割裂到上一条
    marker = "\n### 真题精读要点"
    if marker in text:
        day_part, exam_part = text.split(marker, 1)
        parts = [header + day_part.strip(), "### 真题精读要点" + exam_part.strip()]
        assert all(len(x.encode("utf-8")) <= LIMIT for x in parts), "单条仍超限"
    else:
        raise SystemExit('未找到真题要点分隔标记，请检查文本格式')

for i, p in enumerate(parts, 1):
    pb = len(p.encode("utf-8"))
    path = os.path.join(OUT_DIR, f"{DATE}-part{i}.txt")
    open(path, "w", encoding="utf-8").write(p)
    print(f"part{i}: {pb} bytes -> {path}")
