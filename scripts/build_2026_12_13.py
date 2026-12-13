#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-13 每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-13"
ISSUE = 11
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]

# ---------------- 原创长文 ----------------
TOPIC = "The Case for Useful Boredom／无聊的用处"
ENTRIES = [
    ("It is a curious feature of modern life that boredom, once childhood's background, is now treated as a defect requiring a cure.",
     "现代生活有一个耐人寻味的特点：无聊曾是童年单纯的底色，如今却被当作一种需要医治的缺陷。", ""),
    ("The devices that now accompany us from waking to sleeping are <strong>automatic</strong> in their solicitude, yet the remedy they promise may quietly <strong>undermine</strong> the attention they claim to protect.",
     "如今从醒来到入睡都陪伴我们的设备，其关切是自动化的；然而它们许诺的补救办法，或许正悄悄损害它们声称要保护的注意力。",
     "automatic = adj. 自动的、不假思索的；undermine = vt. 逐渐削弱"),
    ("A child who cannot bear ten minutes without a screen will <strong>clutch</strong> her phone, as though solitude were an emergency requiring her to <strong>notify</strong> someone at once.",
     "一个连十分钟没有屏幕都受不了的孩子，会紧紧抓住手机，仿佛独处是一场要求她立刻通知某人的紧急事件。",
     "clutch = vt. 抓紧；notify = vt. 通知、告知"),
    ("What concerns teachers is not the hours adolescents spend online, but a shrinking <strong>preference</strong> for intervals in which nothing happens.",
     "让教师忧虑的并非青少年上网的时长，而是他们对“什么都不发生”的时间段的偏好正在收缩。",
     "preference = n. 偏好"),
    ("Boredom, which is rarely pleasant, can <strong>arouse</strong> mental <strong>activity</strong> no timetable can <strong>define</strong>: its claims unchecked, it is in the blank interval that the imagination tests them.",
     "无聊很少令人愉快，却能唤起任何课程表都无法界定的心智活动：其主张未受检验之时，恰恰是在空白处，想象力才检验它们。",
     "arouse = vt. 激起、唤起；activity = n. 活动；define = vt. 界定"),
    ("A pupil who learns to <strong>dwell</strong> in emptiness acquires the capacity to <strong>persevere</strong> with a hard question long after the easy answer appears; such patience is hard to <strong>quantify</strong>.",
     "学会在空无中停留的学生，会获得一种能力：在轻易的答案出现很久之后，仍坚持追问难题；这种耐心难以量化。",
     "dwell = vi. 停留、居住；persevere = vi. 坚持不懈；quantify = vt. 量化"),
    ("Critics, who are right to distrust nostalgia, <strong>allege</strong> that the past <strong>decade</strong> has been sentimentalized and that earlier generations were no more patient; their <strong>argument</strong> deserves a hearing.",
     "批评者有权怀疑怀旧，他们声称过去十年被感伤化了，而更早的一代人并不更有耐心；他们的论点值得倾听。",
     "allege = vt. 声称；decade = n. 十年；argument = n. 论点、理由"),
    ("Yet they <strong>underestimate</strong> a structural <strong>difference</strong>: digital distractions are engineered to interrupt, whereas a dull afternoon merely waits, and the algorithm's <strong>authority</strong>, a power <strong>confined</strong> to one purpose, never asks why.",
     "然而他们低估了一种结构性差异：数字干扰被设计来打断我们，而沉闷的下午只是在等待；算法的权威是一种被限定于单一目的的力量，从不追问缘由。",
     "underestimate = vt. 低估；difference = n. 差异；authority = n. 权威；confined = confine 的过去分词，限定"),
    ("Were schools to protect unstructured time, they would not be <strong>flattering</strong> their pupils; they would <strong>endow</strong> them with a <strong>benefit</strong> that every examination secretly rewards.",
     "倘若学校保护不被安排的时间，并非在讨好学生；它是在赋予学生一种每场考试都在暗中嘉奖的益处。",
     "flattering = flatter 的现在分词，讨好；endow = vt. 赋予；benefit = n. 益处"),
    ("This is no <strong>propaganda</strong> for idleness, nor does it deny that technology can <strong>impart</strong> useful skills; it simply rejects the <strong>deceit</strong> of calling every empty moment a failure.",
     "这不是为懒散做宣传，也不否认技术能够传授有用的技能；它只是拒绝那种把每一段空白都称为失败的欺骗。",
     "propaganda = n. 宣传、鼓吹；impart = vt. 传授；deceit = n. 欺骗"),
    ("A modest reform, a <strong>sprinkle</strong> of unprogrammed hours in the school day, would <strong>ventilate</strong> the subject in staff meetings and let children <strong>stroll</strong>, <strong>giggle</strong>, or <strong>doze</strong> without being <strong>summoned</strong> back to work.",
     "一项温和的改革——在上课日里撒入少量不被安排的时光——会让这一话题在教师会议上得到公开讨论，并让孩子们散步、咯咯笑，甚至打盹，而不被召回书桌。",
     "sprinkle = n. 少量；ventilate = vt. 公开讨论；stroll = vi. 散步；giggle = vi. 咯咯笑；doze = vi. 打盹；summoned = summon 的过去分词，召唤"),
    ("If we can <strong>endure</strong> the discomfort of doing nothing, we may discover that boredom, <strong>adequate</strong> to no immediate task and <strong>generalizing</strong> beyond the classroom, is a quiet privilege of a free mind.",
     "若能忍受无所事事的短暂不适，我们或许会发现：无聊虽不足以应付任何眼前任务，却能把影响扩展到课堂之外，它是自由心灵一项安静的特权。",
     "endure = vt. 忍受；adequate = adj. 足够的；generalizing = generalize 的现在分词，扩展、概括"),
]

BREAKDOWNS = [
    ("[L1] 主语从句的外置", "It is a curious feature of modern life that boredom ... is now treated as a defect.",
     "It 为形式主语，真正主语是 that 引导的从句；once the mere background of childhood 为插入语；requiring a cure 为现在分词短语作后置定语。",
     "现代生活有一个耐人寻味的特点：无聊曾是童年单纯的底色，如今却被当作一种需要医治的缺陷。"),
    ("[L2] 限定性定语从句", "The devices ... are automatic, yet the remedy ... may quietly undermine the attention ...",
     "that now accompany us from waking to sleeping 限定修饰 devices；they promise 与 they claim to protect 均为省略关系词的定语从句；yet 连接两个并列分句。",
     "陪伴我们的设备是自动的，然而其许诺的补救办法或许正损害它声称保护的注意力。"),
    ("[L3] as though 引导的虚拟语气", "A child ... will clutch her phone, as though solitude were an emergency ...",
     "who cannot bear ten minutes without a screen 为定语从句；as though 引导方式状语从句，用 were 表与现在事实相反的假设；requiring her to notify 为分词短语作定语。",
     "孩子会抓紧手机，仿佛独处是一场要求她立刻通知某人的紧急事件。"),
    ("[L4] what 引导的名词性从句 + in which 定语从句", "What concerns teachers is not the hours ..., but a shrinking preference ...",
     "What concerns teachers 为主语从句；not ... but ... 并列表语；in which nothing happens 为介词 + 关系代词引导的定语从句修饰 intervals。",
     "教师忧虑的不是上网时长，而是对空白时段日渐缩小的偏好。"),
    ("[L5] 非限定定语从句 + 独立主格 + 强调句", "Boredom, which is rarely pleasant, can arouse mental activity ...; it is in the blank interval that ...",
     "which is rarely pleasant 为非限定性定语从句；no timetable can define 为省略关系词的定语从句；its claims unchecked 为独立主格；it is ... that ... 为强调句型。",
     "无聊能唤起课程表无法界定的心智活动；恰恰是在空白处，想象力才检验自身的主张。"),
    ("[L6] who 定语从句 + 分词状语", "A pupil who learns to dwell in emptiness acquires the capacity ...; such patience is hard to quantify.",
     "who learns to dwell in emptiness 为定语从句；long after the easy answer appears 为时间状语从句；分号后为并列分句。",
     "学会在空无中停留的学生能坚持追问难题；这种耐心难以量化。"),
    ("[L7] 插入性非限定定语从句 + 双宾语从句", "Critics, who are right to distrust nostalgia, allege that ... and that ...; their argument deserves a hearing.",
     "who are right to distrust nostalgia 为插入的非限定定语从句；allege 后接两个 that 宾语从句；分号后为并列分句。",
     "批评者声称过去十年被感伤化、前人并不更耐心；其论点值得倾听。"),
    ("[L8] 同位语 + 比较状语从句", "They underestimate a structural difference: digital distractions are engineered to interrupt, whereas a dull afternoon merely waits ...",
     "冒号后为对 difference 的解释性同位结构；whereas 引导对比状语从句；a power confined to one purpose 为 authority 的同位语，过去分词作后置定语。",
     "他们低估了结构性差异：数字干扰意在打断，沉闷的下午只是等待；算法权威从不过问缘由。"),
    ("[L9] were 引导的虚拟倒装", "Were schools to protect unstructured time, they would not be flattering their pupils; they would endow them with a benefit ...",
     "Were schools to protect 为省略 if 的虚拟条件倒装，主句用 would；that every examination secretly rewards 为定语从句修饰 benefit。",
     "倘若学校保护不被安排的时间，并不是讨好学生，而是赋予他们考试暗中嘉奖的益处。"),
    ("[L10] nor 引导的部分倒装 + 宾语从句", "This is no propaganda for idleness, nor does it deny that technology can impart useful skills ...",
     "nor does it deny 为否定词置于句首引起的部分倒装；that technology can impart useful skills 为 deny 的宾语从句；of calling every empty moment a failure 为介词短语作定语。",
     "这不是为懒散宣传，也不否认技术能传授技能；它拒绝把空白称作失败。"),
    ("[L11] 同位语 + 不带 to 的不定式", "A modest reform, a sprinkle of unprogrammed hours in the school day, would ventilate the subject ... and let children stroll, giggle, or doze ...",
     "a sprinkle of ... 为 reform 的同位语；would ventilate 与 let 并列；let children stroll / giggle / doze 为省略 to 的不定式作宾补；without being summoned 为被动式介词短语。",
     "温和的改革是在上课日撒入少量空白时光，让孩子们散步、说笑、打盹而不被召回。"),
    ("[L12] that 宾语从句 + 分词短语插入", "We may discover that boredom, adequate to no immediate task and generalizing beyond the classroom, is a quiet privilege ...",
     "that 引导 discover 的宾语从句；adequate ... and generalizing ... 为插入的分词/形容词短语作后置定语，修饰 boredom；主句谓语为 is。",
     "我们或许会发现：无聊虽不足以应付眼前任务，却能越出课堂，是自由心灵安静的特权。"),
]

# 融入词 -> 释义（用于总表）
BASE = {"flattering": "flatter", "confined": "confine", "summoned": "summon", "generalizing": "generalize"}
IN_SENTENCE = {}
for en, zh, note in ENTRIES:
    for item in note.split("；"):
        if "=" in item:
            k, v = item.split("=", 1)
            k = k.strip()
            IN_SENTENCE[BASE.get(k, k)] = v.strip()
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        IN_SENTENCE.setdefault(BASE.get(w, w), "见文中加粗处")

IPA = {
    "commend": "/kəˈmend/", "delegate": "/ˈdelɪɡət/", "adore": "/əˈdɔː(r)/", "stroke": "/strəʊk/",
    "intercourse": "/ˈɪntəkɔːs/", "rouse": "/raʊz/", "recollect": "/ˌrekəˈlekt/", "gauge": "/ɡeɪdʒ/",
    "lubricate": "/ˈluːbrɪkeɪt/", "screw": "/skruː/", "wrench": "/rentʃ/", "deter": "/dɪˈtɜː(r)/",
    "propagate": "/ˈprɒpəɡeɪt/", "undo": "/ʌnˈduː/", "clash": "/klæʃ/", "embark": "/ɪmˈbɑːk/",
    "glare": "/ɡleə(r)/", "murmur": "/ˈmɜːmə(r)/", "poke": "/pəʊk/", "refusal": "/rɪˈfjuːzl/",
    "bribe": "/braɪb/", "kneel": "/niːl/", "bracket": "/ˈbrækɪt/", "attend": "/əˈtend/",
    "upgrade": "/ˌʌpˈɡreɪd/", "confront": "/kənˈfrʌnt/", "so-called": "/ˌsəʊ ˈkɔːld/",
    "ownership": "/ˈəʊnəʃɪp/", "formation": "/fɔːˈmeɪʃn/", "aircraft": "/ˈeəkrɑːft/",
    "affect": "/əˈfekt/", "inform": "/ɪnˈfɔːm/", "influential": "/ˌɪnfluˈenʃl/",
    "artefact": "/ˈɑːtɪfækt/", "fierce": "/fɪəs/", "professional": "/prəˈfeʃənl/",
    "conference": "/ˈkɒnfərəns/", "defence": "/dɪˈfens/", "equality": "/iˈkwɒləti/",
    "ethic": "/ˈeθɪk/", "reduction": "/rɪˈdʌkʃn/", "electrical": "/ɪˈlektrɪkl/",
    "productivity": "/ˌprɒdʌkˈtɪvəti/", "introduction": "/ˌɪntrəˈdʌkʃn/", "introduce": "/ˌɪntrəˈdjuːs/",
    "dominant": "/ˈdɒmɪnənt/", "democracy": "/dɪˈmɒkrəsi/",
}
EXAMPLE = {
    "commend": "The dean commended her quiet patience.", "delegate": "She delegated the routine work to a colleague.",
    "adore": "He adores old bookshops.", "stroke": "A single stroke of ink changed the picture.",
    "intercourse": "Healthy intercourse between disciplines helps research.", "rouse": "The debate roused public interest.",
    "recollect": "I recollect a long and quiet summer.", "gauge": "We gauge interest by attendance.",
    "lubricate": "Routine lubricates cooperation.", "screw": "He tightened the screw.",
    "wrench": "She wrenched the door open.", "deter": "Fear of failure deters experiment.",
    "propagate": "Rumours propagate quickly.", "undo": "No policy can undo the loss.",
    "clash": "Their views clashed at the meeting.", "embark": "They embarked on a modest reform.",
    "glare": "He glared at the clock.", "murmur": "She murmured an objection.",
    "poke": "He poked the fire.", "refusal": "His refusal surprised the committee.",
    "bribe": "No one bribed the inspector.", "kneel": "She knelt to pick up the pen.",
    "bracket": "Do not bracket all reforms together.", "attend": "Few attended the lecture.",
    "upgrade": "The library upgraded its system.", "confront": "We must confront the evidence.",
    "so-called": "The so-called fix created new problems.", "ownership": "Ownership matters less than stewardship.",
    "formation": "The formation of habits takes time.", "aircraft": "The aircraft landed safely.",
    "affect": "Sleep affects memory.", "inform": "The data informed the decision.",
    "influential": "She is an influential critic.", "artefact": "The museum displays an artefact.",
    "fierce": "The debate grew fierce.", "professional": "He sought professional advice.",
    "conference": "The conference opened at dawn.", "defence": "His defence was unconvincing.",
    "equality": "Equality requires equal access.", "ethic": "The ethic of care guides her work.",
    "reduction": "A reduction in noise helped.", "electrical": "An electrical fault stopped the lift.",
    "productivity": "Productivity rose after the reform.", "introduction": "The introduction of timers changed class.",
    "introduce": "They introduced a new rule.", "dominant": "Speed is the dominant value.",
    "democracy": "Democracy needs patient citizens.",
}

all_words = []
for lib, key in (("未学习", "未学习"), ("复习", "复习")):
    info = ENTRY[key]
    items = [x for x in VOCAB[lib] if info["from"] <= x["n"] <= info["to"]]
    for x in items:
        x = dict(x)
        x["lib"] = lib
        all_words.append(x)
bold_words = set(BASE.get(w, w) for en, zh, note in ENTRIES for w in re.findall(r"<strong>(.*?)</strong>", en))
for item in ENTRIES:
    for part in item[2].split("；"):
        if "=" in part:
            k = part.split("=", 1)[0].strip()
            bold_words.add(BASE.get(k, k))
english_words = len(re.sub(r"<[^>]+>", "", " ".join(e[0] for e in ENTRIES)).split())
assert 270 <= english_words <= 330, f"词数越界: {english_words}"
assert 25 <= len(bold_words) <= 35, f"融入词数越界: {len(bold_words)}"

sent_html = "\n".join(
    f'    <div class="entry"><div class="en"><span class="tag">[L{i}]</span>{en}</div>\n'
    f'      <div class="zh">{zh}</div>' + (f'\n      <div class="note">〔注：{note}〕</div>' if note else "") + '</div>'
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
    f'<td>{html.escape(x["m"])}</td><td>{html.escape(EXAMPLE[x["w"]])}</td></tr>'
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
    assert "{{" not in t, [x for x in re.findall(r"\{\{(\w+)\}\}", t)]
    return t

day_html = render("day-template.html", {
    "DATE": DATE, "ISSUE": str(ISSUE), "TOPIC": TOPIC,
    "COUNTS": f"取词：未学习 40 + 复习 40 = 80 ｜ {english_words} 词 / {len(ENTRIES)} 处长难句 ｜ 融入 {len(bold_words)} 词",
    "SENTENCES": sent_html, "BREAKDOWN": break_html,
    "VOCAB_CARDS": "<table><thead><tr><th>word</th><th>音标</th><th>词性/释义</th><th>自拟短例句</th></tr></thead><tbody>\n" + card_rows + "\n</tbody></table>",
    "WORD_TABLE": "<table><thead><tr><th>word</th><th>来源</th><th>句中义或释义</th><th>是否融入</th></tr></thead><tbody>\n" + word_rows + "\n</tbody></table>",
    "WEEK_LINK": "../weeks/2026-W50.html",
    "PREV_LINK": '<a href="2026-12-12-第10期.html">上一期（第 10 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2019 英语（一）Text 3 ----------------
YEAR = "2019"
QTYPE = "写作方法题（例证） / 细节题 ×2 / 态度题 / 主旨大意题"
SOURCE = "2019 考研英语（一）Text 3 · 第 31–35 题"
TITLE = "人工智能的良知：复杂却不可回避"
PARAS = [
    ("This year marks exactly two centuries since the publication of Frankenstein; or, The Modern Prometheus, by Mary Shelley. Even before the invention of the electric light bulb, the author produced a remarkable work of speculative fiction that would foreshadow many ethical questions to be raised by technologies yet to come. Today the rapid growth of artificial intelligence (AI) raises fundamental questions: “What is intelligence, identity, or consciousness? What makes humans humans?”",
     "今年恰逢玛丽·雪莱《弗兰肯斯坦——现代普罗米修斯》问世两百周年。早在电灯泡发明之前，这位作家就写出了一部非凡的推测性小说，预示了未来技术将引出的诸多伦理问题。如今人工智能的迅猛发展提出了根本性问题：“什么是智能、身份或意识？是什么造就了人类？”"),
    ("What is being called artificial general intelligence, machines that would imitate the way humans think, continues to evade scientists. Yet humans remain fascinated by the idea of robots that would look, move, and respond like humans, similar to those recently depicted on popular sci-fi TV series such as “Westworld” and “Humans”.",
     "所谓通用人工智能——能够模仿人类思维方式的机器——始终让科学家难以企及。然而人类依旧痴迷于这样的设想：机器人能像人一样看上去、活动并作出反应，就像热门科幻剧《西部世界》和《真实的人类》中描绘的那样。"),
    ("Just how people think is still far too complex to be understood, let alone reproduced, says David Eagleman, a Stanford University neuroscientist. “We are just in a situation where there are no good theories explaining what consciousness actually is and how you could ever build a machine to get there.”",
     "斯坦福大学神经科学家大卫·伊格尔曼说，人类的思维机制仍复杂得难以理解，更遑论复制。“我们当前的处境是：没有成熟的理论能够解释意识究竟是什么，更不用说说明如何造出一台具备意识的机器。”"),
    ("But that doesn’t mean crucial ethical issues involving AI aren’t at hand. The coming use of autonomous vehicles, for example, poses thorny ethical questions. Human drivers sometimes must make split-second decisions. Their reactions may be a complex combination of instant reflexes, input from past driving experiences, and what their eyes and ears tell them in that moment. AI “vision” today is not nearly as sophisticated as that of humans. And to anticipate every imaginable driving situation is a difficult programming problem.",
     "但这并不意味着与人工智能相关的重大伦理问题尚在远处。以即将投入使用的自动驾驶汽车为例，它带来了棘手的伦理难题。人类司机有时必须在瞬间作出判断：其反应可能是即时反射、过往驾驶经验以及此刻耳目所获信息的复杂结合。今天的AI“视觉”远不如人类精密，而预想每一种可能的驾驶情形也是棘手的编程难题。"),
    ("Whenever decisions are based on masses of data, “you quickly get into a lot of ethical questions,” notes Tan Kiat How, chief executive of a Singapore-based agency that is helping the government develop a voluntary code for the ethical use of AI.",
     "每当决策建立在海量数据之上，“你很快就会陷入大量伦理问题”，新加坡一家协助政府制定AI伦理使用自愿准则的机构负责人陈杰豪指出。"),
    ("Along with Singapore, other governments and mega-corporations are beginning to establish their own guidelines. Britain is setting up a data ethics center. India released its AI ethics strategy this spring. On June 7 Google pledged not to “design or deploy AI” that would cause “overall harm,” or to develop AI-directed weapons or use AI for surveillance that would violate international norms. It also pledged not to deploy AI whose use would violate international laws or human rights.",
     "除新加坡外，其他国家和大型企业也开始建立自己的准则。英国正在设立数据伦理中心，印度于今年春天发布了AI伦理战略。6月7日，谷歌承诺不“设计或部署”会造成“整体伤害”的人工智能，不研发AI制导武器，也不将AI用于违反国际规范的监控；它还承诺不部署违反国际法或人权的AI应用。"),
    ("While the statement is vague, it represents one starting point. So does the idea that decisions made by AI systems should be explainable, transparent, and fair. To put it another way: How can we make sure that the thinking of intelligent machines reflects humanity’s highest values? Only then will they be useful servants and not Frankenstein’s out-of-control monster.",
     "尽管这份声明措辞含糊，它仍代表了一个起点。“AI系统的决策应当可解释、透明且公平”这一主张同样如此。换句话说：我们如何确保智能机器的思维反映人类最高的价值？唯有如此，它们才会成为有用的仆人，而不是弗兰肯斯坦手下失控的怪物。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (31, "写作方法题（例证）", "Mary Shelley’s novel Frankenstein is mentioned because it",
     ["fascinates AI scientists all over the world.", "has remained popular for as long as 200 years.",
      "involves some concerns raised by AI today.", "has sparked serious ethical controversies."], "C",
     "定位首段第二句“would foreshadow many ethical questions to be raised by technologies yet to come”。例子位于篇首，作用是引出全文主题：AI带来的伦理关切。ethical questions ≈ concerns；technologies yet to come ≈ AI today。",
     "A 项“吸引AI科学家”无中生有；B 项只抓住 two centuries 这一背景细节，非举例目的；D 项把“预示伦理问题”偷换为小说本身引发争论。"),
    (32, "细节题（观点细节）", "In David Eagleman’s opinion, our current knowledge of consciousness",
     ["helps explain artificial intelligence.", "can be misleading to robot making.",
      "inspires popular sci-fi TV series.", "is too limited for us to reproduce it"], "D",
     "定位第三段：“how people think is still far too complex to be understood, let alone reproduced”，以及“no good theories explaining what consciousness actually is”。too limited ≈ far too complex / no good theories；reproduce 原词复现。",
     "A 项反向曲解；B 项把 no good theories 说成“有误导性”，程度与方向均不符；C 项把第二段电视剧例子错安到伊格尔曼的观点上。"),
    (33, "细节题（推理判断）", "The solution to the ethical issues brought by autonomous vehicles",
     ["can hardly ever be found.", "is still beyond our capacity.", "causes little public concern.", "has aroused much curiosity."], "B",
     "定位第四段：AI vision “not nearly as sophisticated as that of humans”且“to anticipate every imaginable driving situation is a difficult programming problem”。两点共同说明目前尚无力解决，beyond our capacity 是对 difficult programming problem 的概括。",
     "A 项 hardly ever 过于绝对，原文只说目前困难；C、D 项的 public concern / curiosity 文中未涉及，属于无中生有。"),
    (34, "态度题", "The author’s attitude toward Google’s pledges is one of",
     ["affirmation.", "skepticism.", "contempt.", "respect."], "A",
     "定位末段首句“While the statement is vague, it represents one starting point.”while 让步后才是作者态度：承认它是一个起点，接着“So does the idea that decisions ... should be explainable, transparent, and fair”进一步肯定，故为肯定（affirmation）。",
     "B 项只抓住 vague 这一让步信息，忽略主句；C 项 contempt 语气过强，作者无贬斥；D 项 respect 虽为正向，但原文未体现“尊敬”，affirmation 更贴合“认可其价值”。"),
    (35, "主旨大意题", "Which of the following would be the best title for the text?",
     ["AI’s Future: In the Hands of Tech Giants", "Frankenstein, the Novel Predicting the Age of AI",
      "The Conscience of AI: Complex But Inevitable", "AI Shall Be Killers Once Out of Control"], "C",
     "全文由《弗兰肯斯坦》引出AI的伦理问题，中段论证意识难以复制、自动驾驶带来现实困境，末段落到准则与“反映人类最高价值”。Conscience 对应 ethical questions / ethics strategy，Complex But Inevitable 对应 difficult 与 at hand。",
     "A 项缩小为科技巨头，忽略伦理主线；B 项只对应首段引子；D 项把结尾修辞夸张为文章结论，偏离“可作有用仆人”的主旨。"),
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
    ("speculative fiction", "n.", "推测性小说", "The novel is a work of speculative fiction."),
    ("foreshadow", "v.", "预示", "The report foreshadowed a wider crisis."),
    ("consciousness", "n.", "意识", "No theory fully explains consciousness."),
    ("let alone", "conj.", "更不用说", "He cannot run, let alone sprint."),
    ("at hand", "phrase", "近在手边；即将到来", "The real problem is at hand."),
    ("thorny", "adj.", "棘手的", "It is a thorny ethical question."),
    ("split-second", "adj.", "瞬间的", "Drivers make split-second decisions."),
    ("sophisticated", "adj.", "精密复杂的", "The system is less sophisticated than expected."),
    ("pledge", "v./n.", "承诺", "The firm pledged to cut emissions."),
    ("surveillance", "n.", "监控", "The policy limits data surveillance."),
    ("vague", "adj.", "含糊的", "His answer was deliberately vague."),
    ("transparent", "adj.", "透明的", "The rules must be transparent."),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 2 段首句", "What is being called artificial general intelligence, machines that would imitate the way humans think, continues to evade scientists.",
     "主语为 what 引导的名词性从句，machines that would imitate the way humans think 是同位语，其中 that 定语从句修饰 machines；谓语 continues to evade。"),
    ("第 7 段末句", "Only then will they be useful servants and not Frankenstein’s out-of-control monster.",
     "Only + 状语置于句首引起部分倒装（will they be）；and not 连接对比表语，呼应篇首的《弗兰肯斯坦》。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": "../weeks/2026-W50.html",
    "PREV_LINK": '<a href="2026-12-12.html">上一篇真题（2019 Text 2）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
