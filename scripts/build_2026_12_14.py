#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-14（第 12 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-14"
ISSUE = 12
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Choreography of Crowds／人群的编舞"
ENTRIES = [
    ("A crowd is never a mere aggregate of bodies; it is a <strong>mobilized</strong> thing with a pulse of its own, capable of generosity one hour and <strong>insult</strong> the next.",
     "人群从来不只是身体的简单聚合；它是被调动起来的、有自身脉搏的存在，前一刻慷慨，下一刻出言侮辱。",
     "mobilize = vt. 动员、调动；insult = n. 侮辱、冒犯"),
    ("What a <strong>philosopher</strong> might call the <strong>universal</strong> layer of collective life is <strong>contained</strong> in the smallest gestures: the <strong>stumble</strong>, the pause, the hand held out.",
     "哲学家或许会称之为集体生活的普遍层面，它就包含在最细微的姿态里：一次踉跄、一次停顿、一只伸出的手。",
     "philosopher = n. 哲学家；universal = adj. 普遍的；contain = vt. 包含；stumble = n. 踉跄、失足"),
    ("It is precision, rather than numbers, that <strong>determines</strong> whether a gathering becomes a <strong>suitable</strong> conversation or a quarrel, and the <strong>accuracy</strong> of that judgment matters more than any count.",
     "决定一场聚集变成合适的交谈还是争吵的，是精确度而非人数，而这种判断的准确性比任何计数都重要。",
     "determine = vt. 决定；suitable = adj. 合适的；accuracy = n. 准确性"),
    ("Observers <strong>attribute</strong> the <strong>tolerance</strong> of a civil crowd to <strong>upheld</strong> norms, yet anyone who has watched a queue knows that the truth is more delicate than that.",
     "观察者把文明人群的宽容归因于得到维护的规范，然而任何观察过排队的人都知道，真相要微妙得多。",
     "attribute = vt. 归因于；tolerance = n. 容忍、宽容；uphold = vt. 维护、支持"),
    ("A <strong>statement</strong> that <strong>constitutes</strong> a rumour, verbal and unfinished, travels faster than any verified <strong>evidence</strong>, for uncertainty makes a better story than fact.",
     "一句构成谣言的、口头的、未说完的陈述，比任何经过核实的证据传播得都快，因为不确定比事实更能成就一个故事。",
     "statement = n. 陈述、说法；constitute = vt. 构成；evidence = n. 证据"),
    ("When fear is <strong>available</strong> in such abundance, <strong>restrain</strong> becomes a civic skill, and the neighbour who <strong>consoles</strong> a stranger performs a quieter victory than any headline.",
     "当恐惧如此随处可得，克制便成为一种公民技能，而安慰陌生人的邻居，成就的是比任何头条都安静的胜利。",
     "available = adj. 可获得的；restrain = v. 克制、抑制；console = vt. 安慰"),
    ("Rarely does a <strong>specialist</strong> notice how a queue is composed: bodies angled, shoulders narrowing under <strong>strain</strong>, each person silently negotiating the distance that <strong>security</strong> requires.",
     "专家很少注意到队伍是如何构成的：身体侧转、肩膀在压力下收紧，每个人都在默默商定安全所要求的距离。",
     "specialist = n. 专家；strain = n. 压力、紧张；security = n. 安全"),
    ("Were a philosopher to read such gestures closely, he would <strong>reveal</strong> that <strong>civilized</strong> life is a <strong>pursuit</strong> carried on in small, <strong>humiliating</strong> negotiations rather than grand declarations.",
     "倘若一位哲学家细读这些姿态，他会揭示：文明的生活是在细小的、近乎羞辱的协商中展开的追求，而非宏大的宣言。",
     "reveal = vt. 揭示、展现；civilize = vt. 使文明、教化；pursuit = n. 追求；humiliate = vt. 羞辱、使丢脸"),
    ("The <strong>storage</strong> of these small <strong>significances</strong> is memory, and a <strong>vulnerable</strong> crowd is one that forgets them, stumbling into contempt before it knows it has fallen.",
     "这些微小意义的储存之处是记忆，而脆弱的人群正是遗忘它们的人群，在意识到跌落之前就踉跄着陷入轻蔑。",
     "storage = n. 储存、存储；significance = n. 意义、重要性；vulnerable = adj. 脆弱的"),
    ("Only when a crowd can <strong>articulate</strong> the <strong>distinction</strong> between security and freedom does it deserve the <strong>satisfaction</strong> of being called <strong>tolerant</strong>.",
     "只有当一群人能够清楚表达安全与自由之间的区别，它才配得上被称为宽容的满足感。",
     "articulate = vt. 清楚表达；distinction = n. 区别、区分；satisfaction = n. 满足；tolerant = adj. 宽容的"),
    ("The question is not whether crowds <strong>represent</strong> wisdom, but whether we can design the spaces in which they gather so that patience, not panic, sets the terms.",
     "问题不在于人群是否代表智慧，而在于我们能否设计他们聚集的空间，让耐心而非恐慌来决定相处的规则。",
     "represent = vt. 代表、体现"),
]

BREAKDOWNS = [
    ("[L1] 分号并列 + 过去分词作定语 + 形容词短语作后置定语",
     "A crowd is never a mere aggregate of bodies; it is a mobilized thing with a pulse of its own.",
     "分号连接两个并列分句；mobilized 为过去分词作定语修饰 thing；with a pulse of its own 为介词短语作定语；capable of... 为形容词短语作后置定语；one hour... the next 形成时间对比。",
     "人群从来不只是身体的简单聚合；它是被调动起来、有自身脉搏的存在，前一刻慷慨，下一刻侮辱。"),
    ("[L2] what 引导主语从句 + 被动谓语 + 冒号列举式同位语",
     "What a philosopher might call the universal layer of collective life is contained in the smallest gestures.",
     "What 引导名词性从句作主语；is contained 为被动谓语；冒号后 the stumble, the pause, the hand held out 为列举式同位语；held out 为过去分词作定语修饰 hand。",
     "哲学家所谓的集体生活的普遍层面，包含在最细微的姿态里：踉跄、停顿、伸出的手。"),
    ("[L3] 强调句 + whether 宾语从句 + 比较状语",
     "It is precision, rather than numbers, that determines whether a gathering becomes a suitable conversation or a quarrel.",
     "It is...that... 为强调句型，强调主语 precision；rather than numbers 为插入的并列成分；whether...or... 引导宾语从句；and 后分句中 more than any count 为比较状语。",
     "决定聚集成为合适交谈还是争吵的是精确度而非人数；这种判断的准确性比任何计数都重要。"),
    ("[L4] attribute...to 结构 + 定语从句 + yet 转折并列",
     "Observers attribute the tolerance of a civil crowd to upheld norms, yet anyone who has watched a queue knows that the truth is more delicate.",
     "attribute...to... 意为“归因于”；upheld 为过去分词作定语修饰 norms；who has watched a queue 为定语从句修饰 anyone；yet 连接转折并列分句；that 引导宾语从句。",
     "观察者把文明人群的宽容归因于既有规范，然而观察过排队的人知道真相更微妙。"),
    ("[L5] that 定语从句 + 插入式同位语 + for 原因状语",
     "A statement that constitutes a rumour travels faster than any verified evidence.",
     "that constitutes a rumour 为定语从句修饰 statement；verbal and unfinished 为插入的同位语成分；than any verified evidence 为比较状语；for 引导原因状语从句。",
     "构成谣言的、口头而未完成的陈述，比任何核实的证据传播得更快，因为不确定更能成就故事。"),
    ("[L6] when 时间状语 + who 定语从句 + 比较结构",
     "When fear is available in such abundance, restrain becomes a civic skill.",
     "When 引导时间状语从句；who consoles a stranger 为定语从句修饰 neighbour；and 后分句以 quieter...than any headline 作比较状语；performs 与 becomes 并列。",
     "当恐惧如此随处可得，克制成为公民技能；安慰陌生人者成就比头条更安静的胜利。"),
    ("[L7] 否定副词置于句首的倒装 + wh- 宾语从句 + 独立主格",
     "Rarely does a specialist notice how a queue is composed.",
     "Rarely 置于句首引起部分倒装（does a specialist notice）；how 引导宾语从句；冒号后 bodies angled, shoulders narrowing under strain 为独立主格结构；that security requires 为定语从句修饰 distance。",
     "专家很少注意到队伍如何构成：身体侧转、肩膀在压力下收紧，每人默默商定安全所需的距离。"),
    ("[L8] Were 虚拟条件倒装 + that 宾语从句 + 过去分词短语",
     "Were a philosopher to read such gestures closely, he would reveal that civilized life is a pursuit carried on in small, humiliating negotiations.",
     "Were a philosopher to read 为省略 if 的虚拟条件倒装，主句用 would reveal；that 引导宾语从句；carried on... 为过去分词短语作定语修饰 pursuit；rather than 引出并列成分。",
     "倘若哲学家细读这些姿态，他会揭示：文明生活是在细小、近乎羞辱的协商中展开的追求，而非宏大宣言。"),
    ("[L9] 并列句 + that 定语从句 + 现在分词状语 + before 时间状语",
     "The storage of these small significances is memory, and a vulnerable crowd is one that forgets them.",
     "and 连接两个并列分句；that forgets them 为定语从句修饰 one；stumbling into contempt 为现在分词短语作状语；before 引导时间状语从句。",
     "微小意义的储存是记忆，脆弱人群正是遗忘它们的人群，在自知跌落之前已陷入轻蔑。"),
    ("[L10] Only + 状语置于句首的部分倒装",
     "Only when a crowd can articulate the distinction between security and freedom does it deserve the satisfaction.",
     "Only when... 置于句首引起部分倒装（does it deserve）；between security and freedom 为介词短语作定语修饰 distinction；of being called tolerant 为介词 + 动名词被动式作定语修饰 satisfaction。",
     "只有当人群能清楚表达安全与自由的区别，才配得被称为宽容的满足。"),
    ("[L11] 并列表语从句 + 定语从句 + so that 目的状语",
     "The question is not whether crowds represent wisdom, but whether we can design the spaces in which they gather.",
     "not whether...but whether... 为两个并列表语从句；in which they gather 为介词 + 关系代词引导的定语从句修饰 spaces；so that 引导目的状语从句；patience, not panic 为并列主语。",
     "问题不在于人群是否代表智慧，而在于我们能否设计聚集空间，让耐心而非恐慌决定规则。"),
]

BASE = {"mobilized": "mobilize", "contained": "contain", "determines": "determine",
        "constitutes": "constitute", "consoles": "console", "civilized": "civilize",
        "humiliating": "humiliate", "significances": "significance", "upheld": "uphold"}
IN_SENTENCE = {}
for en, zh, note in ENTRIES:
    for item in note.split("；"):
        if "=" in item:
            k, v = item.split("=", 1)
            IN_SENTENCE[BASE.get(k.strip(), k.strip())] = v.strip()
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        IN_SENTENCE.setdefault(BASE.get(w, w), "见文中加粗处")

IPA = {
    "stab": "/stæb/", "uphold": "/ʌpˈhəʊld/", "articulate": "/ɑːˈtɪkjuleɪt/",
    "commemorate": "/kəˈmeməreɪt/", "envisage": "/ɪnˈvɪzɪdʒ/", "exclaim": "/ɪkˈskleɪm/",
    "expend": "/ɪkˈspend/", "groan": "/ɡrəʊn/", "inhale": "/ɪnˈheɪl/", "insult": "/ˈɪnsʌlt/",
    "mobilize": "/ˈməʊbəlaɪz/", "punch": "/pʌntʃ/", "rectify": "/ˈrektɪfaɪ/",
    "stumble": "/ˈstʌmbl/", "suck": "/sʌk/", "toss": "/tɒs/", "tuck": "/tʌk/",
    "civilize": "/ˈsɪvəlaɪz/", "console": "/kənˈsəʊl/", "humiliate": "/hjuːˈmɪlieɪt/",
    "restrain": "/rɪˈstreɪn/", "skull": "/skʌl/", "chin": "/tʃɪn/", "abdomen": "/ˈæbdəmən/",
    "elbow": "/ˈelbəʊ/", "thigh": "/θaɪ/", "skeleton": "/ˈskelɪtn/", "spine": "/spaɪn/",
    "rib": "/rɪb/", "artery": "/ˈɑːtəri/", "vein": "/veɪn/", "valve": "/vælv/",
    "bowel": "/ˈbaʊəl/", "kidney": "/ˈkɪdni/", "brow": "/braʊ/", "liver": "/ˈlɪvə/",
    "palm": "/pɑːm/", "patron": "/ˈpeɪtrən/", "successor": "/səkˈsesə/", "lad": "/læd/",
    "cycle": "/ˈsaɪkl/", "discuss": "/dɪˈskʌs/", "aware": "/əˈweə(r)/", "accuracy": "/ˈækjərəsi/",
    "vulnerable": "/ˈvʌlnərəbl/", "security": "/sɪˈkjʊərəti/", "involve": "/ɪnˈvɒlv/",
    "provision": "/prəˈvɪʒn/", "voluntary": "/ˈvɒləntri/", "evidence": "/ˈevɪdəns/",
    "investment": "/ɪnˈvestmənt/", "universal": "/ˌjuːnɪˈvɜːsl/", "verbal": "/ˈvɜːbl/",
    "attribute": "/əˈtrɪbjuːt/", "convenient": "/kənˈviːniənt/", "reveal": "/rɪˈviːl/",
    "contain": "/kənˈteɪn/", "available": "/əˈveɪləbl/", "triumph": "/ˈtraɪəmf/",
    "tolerance": "/ˈtɒlərəns/", "tolerant": "/ˈtɒlərənt/", "determine": "/dɪˈtɜːmɪn/",
    "extend": "/ɪkˈstend/", "strain": "/streɪn/", "distinction": "/dɪˈstɪŋkʃn/",
    "storage": "/ˈstɔːrɪdʒ/", "statement": "/ˈsteɪtmənt/", "constitute": "/ˈkɒnstɪtjuːt/",
    "specialist": "/ˈspeʃəlɪst/", "establish": "/ɪˈstæblɪʃ/", "philosopher": "/fɪˈlɒsəfə(r)/",
    "significance": "/sɪɡˈnɪfɪkəns/", "suitable": "/ˈsuːtəbl/", "pursuit": "/pəˈsjuːt/",
    "represent": "/ˌreprɪˈzent/", "presence": "/ˈprezns/", "section": "/ˈsekʃn/",
    "present": "/ˈpreznt/", "render": "/ˈrendə(r)/", "satisfaction": "/ˌsætɪsˈfækʃn/",
}
EXAMPLE = {
    "stab": "He felt a sudden stab of pain.", "uphold": "The court upheld the original decision.",
    "articulate": "She articulated her concerns clearly.", "commemorate": "A statue commemorates the poet.",
    "envisage": "We envisage a brighter future.", "exclaim": "Incredible! he exclaimed.",
    "expend": "They expended great effort on the plan.", "groan": "The old floorboards groaned.",
    "inhale": "She inhaled deeply before speaking.", "insult": "He shouted an insult at a stranger.",
    "mobilize": "The volunteers were mobilized quickly.", "punch": "He punched the wall in anger.",
    "rectify": "We must rectify the error at once.", "stumble": "He stumbled on the uneven step.",
    "suck": "The child sucked his thumb.", "toss": "She tossed the ball to her friend.",
    "tuck": "He tucked his shirt into his trousers.", "civilize": "Education is said to civilize the mind.",
    "console": "She consoled her friend after the loss.", "humiliate": "He was publicly humiliated.",
    "restrain": "She could hardly restrain her tears.", "skull": "The ancient skull was on display.",
    "chin": "He rested his chin on his hand.", "abdomen": "His abdomen hurt after the meal.",
    "elbow": "She nudged him with her elbow.", "thigh": "He injured his thigh while running.",
    "skeleton": "The skeleton was almost complete.", "spine": "She has a strong spine and calm manner.",
    "rib": "He broke a rib in the fall.", "artery": "The blocked artery required surgery.",
    "vein": "A vein bulged in his arm.", "valve": "The heart valve was replaced.",
    "bowel": "The illness affected his bowel.", "kidney": "One kidney was badly damaged.",
    "brow": "His brow was furrowed with worry.", "liver": "The liver filters the blood.",
    "palm": "She read the lines on his palm.", "patron": "He is a generous patron of the arts.",
    "successor": "Her successor took office in June.", "lad": "The lad smiled and waved.",
    "cycle": "The seasons follow a predictable cycle.", "discuss": "We discussed the plan at length.",
    "aware": "He was fully aware of the risks.", "accuracy": "The report was praised for its accuracy.",
    "vulnerable": "The elderly are vulnerable to the cold.", "security": "Security was tight at the event.",
    "involve": "The job involves a lot of travel.", "provision": "The contract makes provision for delays.",
    "voluntary": "Her help was entirely voluntary.", "evidence": "There is little evidence for the claim.",
    "investment": "Education is a sound investment.", "universal": "The wish for dignity is universal.",
    "verbal": "They reached a verbal agreement.", "attribute": "She attributes her success to luck.",
    "convenient": "Online banking is very convenient.", "reveal": "The report revealed the true figures.",
    "contain": "The box contains old letters.", "available": "Tickets are available at the door.",
    "triumph": "The team celebrated a hard-won triumph.", "tolerance": "Tolerance is a civic virtue.",
    "tolerant": "He is tolerant of different views.", "determine": "The results will determine our next step.",
    "extend": "They extended the deadline by a week.", "strain": "The extra work put a strain on her.",
    "distinction": "There is a clear distinction between the two.", "storage": "The firm offers cheap data storage.",
    "statement": "He made a brief statement to the press.", "constitute": "Women constitute half the workforce.",
    "specialist": "A specialist examined the rare case.", "establish": "They established a new school.",
    "philosopher": "The philosopher questioned the nature of justice.", "significance": "The discovery has great significance.",
    "suitable": "This time is suitable for everyone.", "pursuit": "The pursuit of truth is never easy.",
    "represent": "She represents the company abroad.", "presence": "His presence calmed the room.",
    "section": "The final section deals with ethics.", "present": "He was present at the meeting.",
    "render": "The fog rendered the road invisible.", "satisfaction": "She smiled with quiet satisfaction.",
}

all_words = []
for lib in ("未学习", "复习"):
    info = ENTRY[lib]
    for x in VOCAB[lib]:
        if info["from"] <= x["n"] <= info["to"]:
            item = dict(x)
            item["lib"] = lib
            all_words.append(item)

bold_words = set()
for en, zh, note in ENTRIES:
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        bold_words.add(BASE.get(w, w))
    for part in note.split("；"):
        if "=" in part:
            key = part.split("=", 1)[0].strip()
            bold_words.add(BASE.get(key, key))

word_set = {x["w"] for x in all_words}
outside = bold_words - word_set
assert not outside, f"加粗词越出当日80词表: {sorted(outside)}"
plain_en = re.sub(r"<[^>]+>", "", " ".join(e[0] for e in ENTRIES))
english_words = len(plain_en.split())
assert 270 <= english_words <= 330, f"词数越界: {english_words}"
assert 25 <= len(bold_words) <= 35, f"融入词数越界: {len(bold_words)}"
assert len(all_words) == 80, f"取词数错误: {len(all_words)}"

sent_html = "\n".join(
    f'    <div class="entry"><div class="en"><span class="tag">[L{i}]</span>{en}</div>\n'
    f'      <div class="zh">{zh}</div>\n'
    f'      <div class="note">〔注：{note}〕</div></div>'
    for i, (en, zh, note) in enumerate(ENTRIES, 1)
)
break_html = "\n".join(
    f'    <div class="breakdown"><h3>{title}</h3>\n'
    f'      <p><span class="label">主干：</span>{html.escape(core)}</p>\n'
    f'      <p><span class="label">修饰：</span>{html.escape(mod)}</p>\n'
    f'      <p><span class="label">参考译文：</span>{html.escape(trans)}</p>\n'
    f'    </div>'
    for title, core, mod, trans in BREAKDOWNS
)
rest = [x for x in all_words if x["w"] not in bold_words]
card_rows = "\n".join(
    f'      <tr><td>{html.escape(x["w"])}</td><td>{IPA.get(x["w"], "")}</td>'
    f'<td>{html.escape(x["m"])}</td><td>{html.escape(EXAMPLE.get(x["w"], ""))}</td></tr>'
    for x in rest
)

def brief(x):
    if x["w"] in IN_SENTENCE:
        return "句中：" + IN_SENTENCE[x["w"]]
    return html.escape(x["m"])

word_rows = "\n".join(
    f'      <tr><td>{html.escape(x["w"])}</td><td>{x["lib"]} #{x["n"]}</td><td>{brief(x)}</td>'
    f'<td class="{"yes" if x["w"] in bold_words else "no"}">{"是" if x["w"] in bold_words else "否"}</td></tr>'
    for x in all_words
)

def render(tpl, mapping):
    t = open(os.path.join(ROOT, "templates", tpl), encoding="utf-8").read()
    t = re.sub(r"<!--.*?-->\s*", "", t, count=1, flags=re.S)
    for k, v in mapping.items():
        t = t.replace("{{" + k + "}}", v)
    assert "{{" not in t, re.findall(r"\{\{(\w+)\}\}", t)
    return t

day_html = render("day-template.html", {
    "DATE": DATE, "ISSUE": str(ISSUE), "TOPIC": TOPIC,
    "COUNTS": f"取词：未学习 40 + 复习 40 = 80 ｜ {english_words} 词 / {len(ENTRIES)} 处长难句 ｜ 融入 {len(bold_words)} 词",
    "SENTENCES": sent_html, "BREAKDOWN": break_html,
    "VOCAB_CARDS": "<table><thead><tr><th>word</th><th>音标</th><th>词性/释义</th><th>自拟短例句</th></tr></thead><tbody>\n" + card_rows + "\n</tbody></table>",
    "WORD_TABLE": "<table><thead><tr><th>word</th><th>来源</th><th>句中义或释义</th><th>是否融入</th></tr></thead><tbody>\n" + word_rows + "\n</tbody></table>",
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-13.html">上一期（第 11 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2019 英语（一）Text 4 ----------------
YEAR = "2019"
QTYPE = "细节题 ×2 / 推理题 ×2 / 主旨大意题"
SOURCE = "2019 考研英语（一）Text 4 · 第 36–40 题"
TITLE = "最高法院裁决：网购销售税"
PARAS = [
    ("States will be able to force more people to pay sales tax when they make online purchases under a Supreme Court decision Thursday that will leave shoppers with lighter wallets but is a big financial win for states.",
     "根据最高法院周四的一项裁决，各州将能够迫使更多人在网购时缴纳销售税。这一裁决会让购物者钱包变轻，却是各州在财政上的重大胜利。"),
    ("The Supreme Court’s opinion Thursday overruled a pair of decades-old decisions that states said cost them billions of dollars in lost revenue annually. The decisions made it more difficult for states to collect sales tax on certain online purchases.",
     "最高法院周四的意见推翻了两项已有数十年历史的裁决。各州表示，这些裁决每年让他们损失数十亿美元的税收。这些裁决使各州更难对某些网购征收销售税。"),
    ("The cases the court overturned said that if a business was shipping a customer’s purchase to a state where the business didn’t have a physical presence such as a warehouse or office, the business didn’t have to collect sales tax for the state. Customers were generally responsible for paying the sales tax to the state themselves if they weren’t charged it, but most didn’t realize they owed it and few paid.",
     "被推翻的案件裁定：如果企业把顾客所购商品运往某州，而该企业在该州没有仓库或办公室等实体存在，企业就不必替该州代征销售税。如果未被收费，顾客通常要自己向州政府缴纳销售税，但多数人并未意识到自己欠税，真正缴纳的人寥寥无几。"),
    ("Justice Anthony Kennedy wrote that the previous decisions were flawed. “Each year the physical presence rule becomes further removed from economic reality and results in significant revenue losses to the States,” he wrote in an opinion joined by four other justices. Kennedy wrote that the rule “limited states’ ability to seek long-term prosperity and has prevented market participants from competing on an even playing field.”",
     "大法官安东尼·肯尼迪写道，先前的裁决存在缺陷。他在一份另有四位大法官联署的意见中写道：“实体存在规则每年都愈发脱离经济现实，并给各州造成巨额税收损失。”肯尼迪写道，该规则“限制了各州谋求长期繁荣的能力，并阻止市场参与者在公平的竞争环境中竞争”。"),
    ("The ruling is a victory for big chains with a presence in many states, since they usually collect sales tax on online purchases already. Now, rivals will be charging sales tax where they hadn’t before. Big chains have been collecting sales tax nationwide because they typically have physical stores in whatever state a purchase is being shipped to. Amazon.com, with its network of warehouses, also collects sales tax in every state that charges it, though third-party sellers who use the site don’t have to.",
     "这项裁决对在许多州都有业务的大型连锁企业是胜利，因为它们通常已经在网购中代征销售税。如今，竞争对手也将在过去不曾征税的地方收取销售税。大型连锁企业一直在全美范围代征销售税，因为无论商品被运往哪个州，它们通常都在那里设有实体店。亚马逊凭借其仓储网络，也在每个征税的州代征销售税，不过使用该网站的第三方卖家则不必如此。"),
    ("Until now, many sellers that have a physical presence in only a single state or a few states have been able to avoid charging sales taxes when they ship to addresses outside those states. Sellers that use eBay and Etsy, which provide platforms for smaller sellers, also haven’t been collecting sales tax nationwide. Under the ruling Thursday, states can pass laws requiring out-of-state sellers to collect the state’s sales tax from customers and send it to the state.",
     "到目前为止，许多只在一个州或少数几个州有实体存在的卖家，在把商品寄往这些州以外的地址时，一直能够避免收取销售税。通过 eBay 和 Etsy（为小卖家提供平台）销售的卖家，也一直没有在全美范围代征销售税。根据周四的裁决，各州可以通过法律，要求州外卖家向顾客代征本州销售税并上缴州政府。"),
    ("Retail trade groups praised the ruling, saying it levels the playing field for local and online businesses. The losers, said retail analyst Neil Saunders, are online-only retailers, especially smaller ones. Those retailers may face headaches complying with various state sales tax laws. The Small Business & Entrepreneurship Council advocacy group said in a statement, “Small businesses and internet entrepreneurs are not well served at all by this decision.”",
     "零售贸易团体赞扬这项裁决，称它为本地企业和线上企业创造了公平的竞争环境。零售分析师尼尔·桑德斯说，输家是纯线上零售商，尤其是规模较小者。这些零售商可能因遵守各州不同的销售税法而头疼。小企业与创业委员会这一倡导团体在一份声明中说：“这项决定根本没有很好地服务于小企业和互联网创业者。”"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (36, "细节题", "The Supreme Court decision Thursday will ______.",
     ["better businesses’ relations with states.", "put most online businesses in a dilemma.",
      "make more online shoppers pay sales tax.", "force some states to cut sales tax."], "C",
     "定位首段：“States will be able to force more people to pay sales tax when they make online purchases under a Supreme Court decision Thursday”。“more people ... pay sales tax when they make online purchases” 同义替换为 “more online shoppers pay sales tax”。",
     "A 项“改善企业与各州关系”文中未提；B 项“让多数网商陷入两难”言过其实，仅小商家合规麻烦；D 项与原文“对州是财政胜利”相反，州是增收而非减税。"),
    (37, "推理题", "It can be learned from paragraphs 2 and 3 that the overruled decisions ______.",
     ["have led to the dominance of e-commerce.", "have cost consumers a lot over the years.",
      "were widely criticized by online purchasers.", "were considered unfavorable by states."], "D",
     "定位第二、三段：旧裁决 “cost them billions of dollars in lost revenue annually”，且 “made it more difficult for states to collect sales tax”。可见各州认为旧裁决对自己不利（unfavorable），故被推翻。",
     "A 项“导致电商占主导”无中生有；B 项消费者多数未缴税，谈不上“损失惨重”；C 项文中未写网购者广泛批评旧裁决。"),
    (38, "细节题", "According to Justice Anthony Kennedy, the physical presence rule has ______.",
     ["hindered economic development.", "brought prosperity to the country.",
      "harmed fair market competition.", "boosted growth in states’ revenue."], "C",
     "定位第四段肯尼迪意见：“has prevented market participants from competing on an even playing field”，即妨碍公平竞争，同义替换为 “harmed fair market competition”。",
     "A 项“阻碍经济发展”过宽且非其强调点；B、D 项与 “results in significant revenue losses” 方向相反。"),
    (39, "推理题", "Who are most likely to welcome the Supreme Court ruling?",
     ["Internet entrepreneurs.", "Big-chain owners.", "Third-party sellers.", "Small retailers."], "B",
     "定位第五段首句：“The ruling is a victory for big chains with a presence in many states”，因大型连锁本已代征税，新规让对手也须征税，故最欢迎的是大型连锁经营者。",
     "A、C、D 项均为文中所说的“输家”：互联网创业者、第三方卖家与小零售商都面临合规负担，不会欢迎。"),
    (40, "主旨大意题", "In dealing with the Supreme Court decision Thursday, the author ______.",
     ["gives a factual account of it and discusses its consequences.", "describes the long and complicated process of its making.",
      "presents its main points with conflicting views on them.", "cites some cases related to it and analyzes their implications."], "A",
     "通观全文：作者先客观陈述裁决内容（推翻旧判例、各州可要求代征），再逐层讨论后果（州财政增收、连锁企业受益、纯网店与小商家承压）。这是“事实陈述 + 影响分析”。",
     "B 项“裁决制定的漫长过程”无中生有；C 项错在 “conflicting views”，文中是各方反应而非裁决要点相互冲突；D 项把作为背景的旧判例误读为全文援引案例并分析其含义。"),
]
q_html = []
for num, typ, stem, opts, ans, locate, exclude in QUESTIONS:
    li = "\n".join(f'      <li>{chr(65+i)}. {html.escape(o)}</li>' for i, o in enumerate(opts))
    q_html.append(
        f'    <div class="question" data-answer="{ans}">\n'
        f'      <h3>第 {num} 题 <span class="qtype">{typ}</span></h3>\n'
        f'      <p>{html.escape(stem)}</p>\n'
        f'      <ul class="options">\n{li}\n      </ul>\n'
        f'      <details class="analysis"><summary>查看解析</summary>\n'
        f'      <p><strong>定位与同义替换：</strong>{html.escape(locate)}</p>\n'
        f'      <p><strong>干扰项排除：</strong>{html.escape(exclude)}</p>\n'
        f'      </details>\n    </div>'
    )
questions_html = "\n".join(q_html)
vocab_rows = [
    ("sales tax", "n.", "销售税", "States collect sales tax on purchases."),
    ("overrule", "v.", "推翻（裁决）", "The court overruled the earlier decision."),
    ("physical presence", "n.", "实体存在", "A warehouse counts as physical presence."),
    ("revenue", "n.", "税收；收入", "The rule caused a loss of revenue."),
    ("flawed", "adj.", "有缺陷的", "The old reasoning was deeply flawed."),
    ("even playing field", "n.", "公平竞争环境", "The ruling created an even playing field."),
    ("chain", "n.", "连锁企业", "Big chains already collect the tax."),
    ("warehouse", "n.", "仓库", "Goods were shipped from a warehouse."),
    ("third-party seller", "n.", "第三方卖家", "Third-party sellers use the platform."),
    ("comply with", "v.", "遵守", "Retailers must comply with state laws."),
    ("retailer", "n.", "零售商", "Online-only retailers faced extra costs."),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 1 段末句", "States will be able to force more people to pay sales tax when they make online purchases under a Supreme Court decision Thursday that will leave shoppers with lighter wallets but is a big financial win for states.",
     "主干为 States will be able to force more people to pay sales tax；when 引导时间状语从句；that 引导定语从句修饰 decision，从句中 leave ... but is ... 为并列谓语。"),
    ("第 3 段首句", "The cases the court overturned said that if a business was shipping a customer’s purchase to a state where the business didn’t have a physical presence such as a warehouse or office, the business didn’t have to collect sales tax for the state.",
     "the court overturned 为省略关系词的定语从句修饰 cases；said 后接 that 宾语从句；其中 if 引导条件状语从句，where 引导定语从句修饰 a state；主句为 the business didn’t have to collect sales tax。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-13.html">上一篇真题（2019 Text 3）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
