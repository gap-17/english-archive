#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""追加 2026-12-27 第 18 期运行摘要到日志与自动化记忆。"""
from pathlib import Path

BASE = Path(r"D:\01沉安\01 AI时代的基础知识图谱学习\英语\.workbuddy\memory")
ROOT = Path(r"D:\01沉安\01 AI时代的基础知识图谱学习\英语")

day_line = (
    "2026-12-27 | 第 18 期（定时触发，长文+真题双页）| "
    "未学习 cursor 680→720（编号681-720）；复习 cursor 680→720（编号681-720）；round 均仍为 1；history 追加第 18 条快照 | "
    f"长文页：{ROOT}\\site\\days\\2026-12-27.html（301词，主题 The Quiet Etiquette of Public Things／公共器物如何编排我们的举止，"
    "34词融入，[L1]-[L10] 10处长难句，46词汇卡，80词总表）| "
    f"真题页：{ROOT}\\site\\exam\\2026-12-27.html（2021 考研英语（一）Text 1 · 第21–25题，"
    "细节题/例证题/推理题/主旨大意题，答案 DBCDD；原文经石家庄新东方、长春新东方、英语真题网核对，"
    "答案经新东方在线、西安新东方、天任教育参考答案三方核对）| "
    "索引：build_week.py --all 成功，index.html 收录 17 每日页 + 8 真题 + 4 周汇总，W52 收录 4 篇 | "
    "部署：deploy.py 首次 clone 连接失败，第二次重试成功推送 gh-pages（commit 2240aa7，f544fb8..2240aa7），"
    "线上首页返回 200，当日两页首次查询 404（Pages 构建延迟，已复验）| "
    "投递：成功。wecom-cli sessions list 定位群「英语长文阅读」（chat_id wrV4q7JQAAJq1xHluquyvngfQ4iLe_Sw），"
    "讲义纯文字（逐句对照/10处拆解/80词总表）+ 真题要点共 20945 字节，按 20480 上限拆 2 条"
    "（20431 / 515 字节）markdown 发送均 success:true，首条注明群名，未发附件。"
    "全程仅产出 HTML，未生成 Markdown，未触碰每日单词记录.md、每日推荐-*.md。\n"
)

auto_line = """## 2026-12-27（第 18 期，定时触发；长文 + 真题双页）
- 取词：未学习 681-720、复习 681-720；两库 cursor 均 680→720，round 1；history 第 18 条快照。
- 产物：site/days/2026-12-27.html（301 词，主题 The Quiet Etiquette of Public Things／公共器物如何编排我们的举止，34 词融入、[L1]-[L10] 拆解、46 词汇卡、80 词总表）与 site/exam/2026-12-27.html（2021 英语一 Text 1，第 21–25 题，答案 DBCDD；原文与答案三方核对）。生成脚本 site/scripts/build_2026_12_27.py；取词脚本 site/scripts/take_words.py；投递转文字脚本已更新。
- 索引：build_week.py --all 成功（17 每日页 + 8 真题 + 4 周汇总；W52 收录 4 篇）。
- 部署：deploy.py 首次 clone 连接失败，第二次重试成功，push commit 2240aa7；线上首页与当日两页复验均 200。
- 投递：成功。群「英语长文阅读」纯文字 20945 字节拆 2 条（20431 / 515 字节）markdown 发送均 success:true，首条注明群名，未发附件。
- 注意：CLI 参数中传大文本须走 Git Bash 的 wecom-cli shell 入口（node 直调），调用 .CMD 会触发 cmd.exe「命令行太长」限制；不得读写 每日单词记录.md 与 每日推荐-*.md。
"""

daily_line = (
    "- 每日考研英语长文精读定时任务（第 18 期）：取词未学习/复习各 681-720（cursor 680→720），"
    "生成 site/days/2026-12-27.html 与 site/exam/2026-12-27.html（2021 英语一 Text 1，答案 DBCDD），"
    "重建索引并部署 gh-pages（commit 2240aa7），投递群「英语长文阅读」2 条纯文字消息成功；"
    "线上首页、长文页与真题页复验均 HTTP 200。\n"
)

for path, text in (
    (BASE / "长文任务日志.md", day_line),
    (BASE / "automations" / "0de60100-b59f-45ee-b08b-4b2e5e657006" / "memory.md", auto_line),
    (BASE / "2026-12-27.md", daily_line),
):
    with path.open("a", encoding="utf-8") as f:
        f.write(text)
    print("appended:", path)
