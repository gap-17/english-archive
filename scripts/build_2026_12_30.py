#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-30（第 21 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-30"
ISSUE = 21
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
assert ENTRY["date"] == DATE and ENTRY["issue"] == ISSUE
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Manners of Power／权力的礼节：从帝国条约到公共程序"

ENTRIES = [
    ("When an <strong>imperial</strong> <strong>treaty</strong> was signed behind guarded doors, a <strong>fleet</strong> often waited offshore, and the <strong>protocol</strong> of the ceremony mattered almost as much as the <strong>clause</strong> that divided a map.",
     "当一纸帝国条约在戒备森严的门后签下，舰队往往在近海待命；而仪式的礼节，几乎与那条划分疆界的条款同样要紧。",
     "imperial = adj. 帝国的；treaty = n. 条约；fleet = n. 舰队；protocol = n. 礼节、议定书；clause = n.（法律文书的）条款"),
    ("A <strong>statesman</strong> who dared to <strong>defy</strong> a <strong>governor</strong>, <strong>veto</strong> a ministerial <strong>compact</strong> or raise a <strong>tariff</strong> once measured his standing by <strong>conquest</strong> and by the <strong>rally</strong> he could summon in a square.",
     "一位敢违抗总督、否决内阁协定或提高关税的政治家，从前惯以征服的疆土和能在广场召集起多少人来衡量自己的分量。",
     "statesman = n. 政治家；defy = vt. 违抗；governor = n. 总督、州长；veto = vt. 否决；compact = n. 协定；tariff = n. 关税；conquest = n. 征服；rally = n. 公众集会"),
    ("That language of <strong>invasion</strong> and <strong>ethnic</strong> <strong>hierarchy</strong>, however, has given way to a humbler <strong>forum</strong> in which <strong>ballot</strong> papers and <strong>proceeding</strong> records are read aloud, and a ministry must <strong>endorse</strong> what it can no longer simply decree.",
     "然而，入侵与种族等级那套语汇，已让位于一个更为谦逊的论坛：在那里，选票与会议记录被当众宣读，部委必须为它再也不能单凭命令行使的事情公开背书。",
     "invasion = n. 入侵；ethnic = adj. 种族的；hierarchy = n. 等级体系；forum = n. 论坛、讨论会；ballot = n. 选票；proceeding = n.（会议）记录；endorse = vt. 公开支持、认可"),
    ("It is not a <strong>diplomatic</strong> smile but the <strong>precedent</strong> behind it that renders a public promise <strong>capable</strong> of outliving its author.",
     "使一项公共承诺得以比承诺者活得更久的，并非圆滑的外交微笑，而是微笑背后可供援引的先例。",
     "diplomatic = adj. 外交的、圆滑的；precedent = n. 先例；capable = adj. 有能力的（capable of 能够）"),
    ("Their <strong>mortgage</strong> still unpaid, their <strong>transit</strong> still delayed, <strong>ordinary</strong> citizens judge an institution less by its speeches than by the <strong>equity</strong> of its daily decisions.",
     "按揭未清、通勤仍被耽搁，普通公民评判一个机构，与其说看它的演说，不如说看它日常裁决是否公平。",
     "mortgage = n. 房屋抵押贷款；transit = n. 运输、交通系统；ordinary = adj. 普通的；equity = n. 公平"),
    ("Were a <strong>plumber</strong> or a shopkeeper to <strong>flee</strong> a violent quarrel in the street, the law would still owe him the same protection that a landed proprietor enjoys.",
     "倘若一名水管工或小店主为躲避街头的激烈争执而仓皇离去，法律依然应当给予他与有产者同样的保护。",
     "plumber = n. 水管工；flee = vi./vt. 逃离"),
    ("Rarely is the <strong>passive</strong> language of official notices so <strong>visible</strong> as when a government explains why a promise cannot be kept.",
     "官方通告中那套被动语态，很少像政府解释一项诺言何以无法兑现时那样醒目。",
     "passive = adj. 被动的；visible = adj. 明显的、可见的"),
    ("The ancestor of these rules was not a decree from a palace but an organic habit of settling quarrels in public, where neighbours learned to state a grievance without dissolving the peace.",
     "这些规则的祖先并非宫殿里的一道敕令，而是一种在公开场合了结争执的自然习惯：邻里在其中学会陈述不满，却不至于毁掉安宁。",
     "本句无新增加粗目标词；not...but... 连接并列表语，where 引导非限定性定语从句"),
    ("What a political order needs, then, is not more eloquent speeches but a mechanism by which the powerful can be corrected without the streets catching fire.",
     "那么，一个政治秩序所需要的，并不是更雄辩的演说，而是一种能让权势者受到纠偏、又不致令街头燃起火焰的机制。",
     "本句无新增加粗目标词；What 引导主语从句，by which 引导定语从句"),
    ("Only when a <strong>unanimous</strong> vote is followed by an accountable administration does the grammar of power stop sounding like command and begin to resemble conversation.",
     "只有当一致通过的表决之后紧跟着一个须对民众负责的行政机构，权力的语法才会不再听上去像命令，而开始像一场对话。",
     "unanimous = adj. 一致通过的"),
]

BREAKDOWNS = [
    ("[L1] When 时间状语从句 + and 并列分句 + that 定语从句",
     "When an imperial treaty was signed behind guarded doors, a fleet often waited offshore, and the protocol of the ceremony mattered almost as much as the clause that divided a map.",
     "主句由 and 连接两个并列分句：a fleet often waited offshore 与 the protocol of the ceremony mattered almost as much as the clause；When an imperial treaty was signed behind guarded doors 为时间状语从句，behind guarded doors 作地点状语；that divided a map 为限制性定语从句修饰 clause，matter as much as 为同级比较结构。",
     "当一纸帝国条约在戒备森严的门后签下，舰队往往在近海待命；而仪式的礼节，几乎与那条划分疆界的条款同样要紧。"),
    ("[L2] who 定语从句 + 并列不定式 + 省略关系词的定语从句 + by 并列状语",
     "A statesman who dared to defy a governor, veto a cabinet compact or raise a tariff once measured his standing by conquest and by the rally he could summon in a square.",
     "主干为 A statesman once measured his standing by conquest and by the rally；who dared to defy..., veto... or raise... 为定语从句修饰 statesman，三个并列不定式共享 to；by conquest 与 by the rally 为并列方式状语；he could summon in a square 为省略关系代词 that/which 的定语从句修饰 the rally。",
     "一位敢违抗总督、否决内阁协定或提高关税的政治家，从前惯以征服的疆土和能在广场召集起多少人来衡量自己的分量。"),
    ("[L3] 插入语 however + in which 非限定性定语从句 + 被动语态 + what 宾语从句",
     "That language of invasion and ethnic hierarchy, however, has given way to a humbler forum in which ballot papers and proceeding records are read aloud, and a ministry must endorse what it can no longer simply decree.",
     "主干为 That language has given way to a humbler forum，of invasion and ethnic hierarchy 为后置定语，however 为插入语；in which ballot papers and proceeding records are read aloud 为「介词 + which」引导的非限定性定语从句修饰 forum，从句用被动语态；and 连接并列分句 a ministry must endorse what it can no longer simply decree，what 引导宾语从句，其中 it 指代 a ministry。",
     "然而，入侵与种族等级那套语汇，已让位于一个更为谦逊的论坛：在那里，选票与会议记录被当众宣读，部委必须为它再也不能单凭命令行使的事情公开背书。"),
    ("[L4] It is...that... 强调句（not...but... 并列强调对象）+ 宾语补足语",
     "It is not a diplomatic smile but the precedent behind it that renders a public promise capable of outliving its author.",
     "It is...that... 为强调句型，被强调部分为 not...but... 连接的并列主语 not a diplomatic smile but the precedent behind it，behind it 为介词短语作后置定语；去掉框架后主干为 The precedent renders a public promise capable of outliving its author，render + 宾语 + 形容词作宾语补足语，capable of outliving its author 说明承诺的性质。",
     "使一项公共承诺得以比承诺者活得更久的，并非圆滑的外交微笑，而是微笑背后可供援引的先例。"),
    ("[L5] 独立主格（名词 + 过去分词 / 名词 + 形容词短语）+ less...than... 比较结构",
     "Their mortgage still unpaid, their transit still delayed, ordinary citizens judge an institution less by its speeches than by the equity of its daily decisions.",
     "句首 Their mortgage still unpaid 与 their transit still delayed 为两个独立主格结构，作原因/背景状语，逻辑主语分别是 their mortgage 与 their transit，与主句主语 ordinary citizens 不同；主句为 ordinary citizens judge an institution less by its speeches than by the equity of its daily decisions，less...than... 连接两个 by 介词短语作比较状语，否定的是「凭演说」而肯定「凭日常裁决的公平」。",
     "按揭未清、通勤仍被耽搁，普通公民评判一个机构，与其说看它的演说，不如说看它日常裁决是否公平。"),
    ("[L6] Were...to do 省略 if 的虚拟条件倒装 + would + that 定语从句",
     "Were a plumber or a shopkeeper to flee a violent quarrel in the street, the law would still owe him the same protection that a landed proprietor enjoys.",
     "Were a plumber or a shopkeeper to flee... 为省略 if 的虚拟条件倒装（= If a plumber or a shopkeeper were to flee...），表示对将来的假设；主句 the law would still owe him the same protection，owe sb sth 为双宾结构；that a landed proprietor enjoys 为定语从句修饰 protection，the same...that... 表示「与……相同」；a violent quarrel 中 violent 为普通用法，未加粗。",
     "倘若一名水管工或小店主为躲避街头的激烈争执而仓皇离去，法律依然应当给予他与有产者同样的保护。"),
    ("[L7] 否定副词 Rarely 置于句首的部分倒装 + as when 比较结构 + why 宾语从句",
     "Rarely is the passive language of official notices so visible as when a government explains why a promise cannot be kept.",
     "否定副词 Rarely 置于句首，主句用部分倒装 is the passive language of official notices so visible（正常语序为 the passive language of official notices is rarely so visible）；of official notices 为后置定语；so...as when... 为同级比较，when 从句作比较对象；why a promise cannot be kept 为 explains 的宾语从句，用被动语态。",
     "官方通告中那套被动语态，很少像政府解释一项诺言何以无法兑现时那样醒目。"),
    ("[L8] not...but... 并列表语 + 动名词短语 + where 非限定性定语从句 + without 动名词",
     "The ancestor of these rules was not a decree from a palace but an organic habit of settling quarrels in public, where neighbours learned to state a grievance without dissolving the peace.",
     "主干为 The ancestor of these rules was not a decree from a palace but an organic habit，not...but... 连接并列表语，of settling quarrels in public 为动名词短语作后置定语修饰 habit；where 引导非限定性定语从句修饰 the habit（抽象地点），从句谓语 learned 后接不定式 to state a grievance，without dissolving the peace 为介词 + 动名词作伴随状语。",
     "这些规则的祖先并非宫殿里的一道敕令，而是一种在公开场合了结争执的自然习惯：邻里在其中学会陈述不满，却不至于毁掉安宁。"),
    ("[L9] What 主语从句 + 插入语 + not...but... 并列表语 + by which 定语从句 + with 复合结构",
     "What a political order needs, then, is not more eloquent speeches but a mechanism by which the powerful can be corrected without the streets catching fire.",
     "What a political order needs 为 What 引导的主语从句，then 为插入语；表语由 not...but... 连接 more eloquent speeches 与 a mechanism；by which the powerful can be corrected 为「介词 + which」引导的定语从句修饰 mechanism，the powerful 为「the + 形容词」表示一类人；without the streets catching fire 为 with/without 复合结构（名词 + 现在分词）作伴随状语。",
     "那么，一个政治秩序所需要的，并不是更雄辩的演说，而是一种能让权势者受到纠偏、又不致令街头燃起火焰的机制。"),
    ("[L10] Only + when 状语从句置于句首的部分倒装 + stop/begin 并列谓语",
     "Only when a unanimous vote is followed by an accountable administration does the grammar of power stop sounding like command and begin to resemble conversation.",
     "Only when a unanimous vote is followed by an accountable administration 为时间状语从句，Only 置于句首修饰该从句，主句用部分倒装 does the grammar of power stop... and begin...（正常语序为 the grammar of power stops... and begins...）；从句为被动语态；stop sounding like command 与 begin to resemble conversation 为并列谓语，sound like 与 resemble 均表示「像、 resembling」的语义递进。",
     "只有当一致通过的表决之后紧跟着一个须对民众负责的行政机构，权力的语法才会不再听上去像命令，而开始像一场对话。"),
]

BASE = {"signed": "sign", "waited": "wait", "mattered": "matter", "divided": "divide",
        "dared": "dare", "veto": "veto", "raised": "raise", "measured": "measure",
        "summon": "summon", "has given": "give", "are read": "read", "unpaid": "unpaid",
        "delayed": "delay", "judge": "judge", "fled": "flee", "catching": "catch"}


def norm(w):
    w = w.strip(" ,.;:!?\"'()“”").lower()
    return BASE.get(w, w)


IN_SENTENCE = {}
for en, zh, note in ENTRIES:
    for item in note.split("；"):
        if "=" in item:
            k, v = item.split("=", 1)
            IN_SENTENCE[norm(k)] = v.strip()
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        IN_SENTENCE.setdefault(norm(w), "见文中加粗处")

IPA = {
    "imperial": "/ɪmˈpɪəriəl/", "treaty": "/ˈtriːti/", "ministry": "/ˈmɪnɪstri/",
    "cabinet": "/ˈkæbɪnət/", "embassy": "/ˈembəsi/", "intrigue": "/ɪnˈtriːɡ/",
    "bail": "/beɪl/", "communism": "/ˈkɒmjunɪzəm/", "conquest": "/ˈkɒŋkwest/",
    "contingent": "/kənˈtɪndʒənt/", "equity": "/ˈekwəti/", "protocol": "/ˈprəʊtəkɒl/",
    "ballot": "/ˈbælət/", "clause": "/klɔːz/", "compact": "/ˈkɒmpækt/",
    "diplomatic": "/ˌdɪpləˈmætɪk/", "flee": "/fliː/", "naval": "/ˈneɪvl/",
    "statesman": "/ˈsteɪtsmən/", "fleet": "/fliːt/", "governor": "/ˈɡʌvənə(r)/",
    "tariff": "/ˈtærɪf/", "ethnic": "/ˈeθnɪk/", "invasion": "/ɪnˈveɪʒn/",
    "massacre": "/ˈmæsəkə(r)/", "oriental": "/ˌɔːriˈentl/", "proceeding": "/prəˈsiːdɪŋ/",
    "racial": "/ˈreɪʃl/", "rally": "/ˈræli/", "unanimous": "/juːˈnænɪməs/",
    "veto": "/ˈviːtəʊ/", "agitate": "/ˈædʒɪteɪt/", "defy": "/dɪˈfaɪ/",
    "hierarchy": "/ˈhaɪərɑːki/", "precedent": "/ˈpresɪdənt/", "prosperous": "/ˈprɒspərəs/",
    "endorse": "/ɪnˈdɔːs/", "mortgage": "/ˈmɔːɡɪdʒ/", "franchise": "/ˈfræntʃaɪz/",
    "transit": "/ˈtrænzɪt/",
    "fluent": "/ˈfluːənt/", "capable": "/ˈkeɪpəbl/", "format": "/ˈfɔːmæt/",
    "fibre": "/ˈfaɪbə(r)/", "forum": "/ˈfɔːrəm/", "fountain": "/ˈfaʊntən/",
    "forecast": "/ˈfɔːkɑːst/", "garage": "/ˈɡærɑːʒ/", "garlic": "/ˈɡɑːlɪk/",
    "gallon": "/ˈɡælən/", "humble": "/ˈhʌmbl/", "idiom": "/ˈɪdiəm/",
    "passive": "/ˈpæsɪv/", "apartment": "/əˈpɑːtmənt/", "ordinary": "/ˈɔːdnri/",
    "restaurant": "/ˈrestərɒnt/", "violent": "/ˈvaɪələnt/", "volunteer": "/ˌvɒlənˈtɪə(r)/",
    "vocabulary": "/vəˈkæbjələri/", "vacation": "/vəˈkeɪʃn/", "athlete": "/ˈæθliːt/",
    "organic": "/ɔːˈɡænɪk/", "physics": "/ˈfɪzɪks/", "visible": "/ˈvɪzəbl/",
    "episode": "/ˈepɪsəʊd/", "visual": "/ˈvɪʒuəl/", "waterproof": "/ˈwɔːtəpruːf/",
    "plural": "/ˈplʊərəl/", "plumber": "/ˈplʌmə(r)/", "equator": "/ɪˈkweɪtə(r)/",
    "chemistry": "/ˈkeməstri/", "poverty": "/ˈpɒvəti/", "dynamic": "/daɪˈnæmɪk/",
    "external": "/ɪkˈstɜːnl/", "ancestor": "/ˈænsestə(r)/", "capacity": "/kəˈpæsəti/",
    "ultimate": "/ˈʌltɪmət/", "moreover": "/mɔːˈrəʊvə(r)/", "entry": "/ˈentri/",
    "cereal": "/ˈsɪəriəl/",
}

EXAMPLE = {
    "imperial": "The imperial court issued a new decree.",
    "treaty": "The two states signed a peace treaty.",
    "ministry": "The ministry published the new guidelines.",
    "cabinet": "The cabinet met to discuss the budget.",
    "embassy": "The embassy closes at five on Fridays.",
    "intrigue": "The story's intrigue kept readers guessing.",
    "bail": "He was released on bail the next morning.",
    "communism": "The textbook traces the rise of communism.",
    "conquest": "The conquest of the island took two years.",
    "contingent": "Our plans are contingent on the weather.",
    "equity": "The court promised equity for all workers.",
    "protocol": "Diplomatic protocol requires a formal greeting.",
    "ballot": "Each member cast a secret ballot.",
    "clause": "One clause of the contract was disputed.",
    "compact": "The neighbours reached a compact over the fence.",
    "diplomatic": "She gave a diplomatic answer to the reporter.",
    "flee": "The villagers fled before the flood arrived.",
    "naval": "The naval base lies south of the harbour.",
    "statesman": "The statesman urged restraint on both sides.",
    "fleet": "A fleet of fishing boats returned at dawn.",
    "governor": "The governor signed the education bill.",
    "tariff": "The new tariff raised the price of imports.",
    "ethnic": "The city celebrates its ethnic festivals in May.",
    "invasion": "The invasion of the valley was quickly repelled.",
    "massacre": "The massacre was recorded in local archives.",
    "oriental": "The museum displays oriental ceramics.",
    "proceeding": "The committee published the meeting proceedings.",
    "racial": "The law forbids racial discrimination.",
    "rally": "A rally drew hundreds into the town square.",
    "unanimous": "The verdict was unanimous.",
    "veto": "The governor vetoed the proposed tax.",
    "agitate": "The speech agitated the crowd.",
    "defy": "The little boat seemed to defy the storm.",
    "hierarchy": "The firm has a remarkably flat hierarchy.",
    "precedent": "This ruling set an important precedent.",
    "prosperous": "The port became prosperous under the new treaty.",
    "endorse": "The board endorsed the reform plan.",
    "mortgage": "They took out a mortgage on a small flat.",
    "franchise": "The company sold a franchise in the city.",
    "transit": "The transit system ran smoothly during the storm.",
    "fluent": "She is fluent in three languages.",
    "capable": "The team is capable of finishing on time.",
    "format": "The report follows a strict format.",
    "fibre": "The coat is made of natural fibre.",
    "forum": "The town held a public forum on housing.",
    "fountain": "Children played beside the stone fountain.",
    "forecast": "The forecast predicts rain by evening.",
    "garage": "He parked the bicycle in the garage.",
    "garlic": "The soup needs a clove of garlic.",
    "gallon": "The tank holds ten gallons of water.",
    "humble": "The humble plumber fixed the leak in minutes.",
    "idiom": "“Break the ice” is a common idiom.",
    "passive": "The clause uses the passive voice.",
    "apartment": "They rent a small apartment near the park.",
    "ordinary": "An ordinary ticket costs half as much.",
    "restaurant": "The restaurant closes on Monday evenings.",
    "violent": "The storm was more violent than forecast.",
    "volunteer": "She volunteered to clean the riverbank.",
    "vocabulary": "Reading widely builds a wider vocabulary.",
    "vacation": "The family spent its vacation by the sea.",
    "athlete": "The athlete trained twice a day.",
    "organic": "The garden uses organic fertiliser.",
    "physics": "Physics explains how the bridge holds weight.",
    "visible": "The cracks became visible after the rain.",
    "episode": "That episode changed his view of the town.",
    "visual": "The charts give a clear visual summary.",
    "waterproof": "She bought a waterproof jacket for the hike.",
    "plural": "“Children” is the plural of “child”.",
    "plumber": "The plumber arrived within an hour.",
    "equator": "The islands lie just south of the equator.",
    "chemistry": "The chemistry between the two leaders was good.",
    "poverty": "The programme aims to reduce poverty.",
    "dynamic": "The city has a dynamic cultural scene.",
    "external": "External reviewers checked the accounts.",
    "ancestor": "His ancestors settled here in the 18th century.",
    "capacity": "The hall has a capacity of five hundred.",
    "ultimate": "The ultimate aim is a fairer system.",
    "moreover": "The plan is costly; moreover, it is unpopular.",
    "entry": "Entry to the museum is free on Sundays.",
    "cereal": "She ate cereal and fruit for breakfast.",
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
    assert "**" not in en
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        bold_words.add(norm(w))
    for part in note.split("；"):
        if "=" in part:
            bold_words.add(norm(part.split("=", 1)[0]))

word_set = {x["w"] for x in all_words}
outside = bold_words - word_set
assert not outside, f"加粗词越出当日80词表: {sorted(outside)}"
plain_en = re.sub(r"<[^>]+>", "", " ".join(e[0] for e in ENTRIES))
english_words = len(plain_en.split())
assert 270 <= english_words <= 330, f"词数越界: {english_words}"
assert 25 <= len(bold_words) <= 35, f"融入词数越界: {len(bold_words)}"
assert len(all_words) == 80, f"取词数错误: {len(all_words)}"
assert len(ENTRIES) == len(BREAKDOWNS) == 10
assert all(x["w"] in IPA and x["w"] in EXAMPLE for x in all_words), "缺少音标或例句"

sent_html = "\n".join(
    f'    <div class="entry"><div class="en"><span class="tag">[L{i}]</span>{en}</div>\n'
    f'      <div class="zh">{zh}</div>\n'
    f'      <div class="note">〔注：{note}〕</div></div>'
    for i, (en, zh, note) in enumerate(ENTRIES, 1)
)
break_html = "\n".join(
    f'    <div class="breakdown"><h3>{html.escape(title)}</h3>\n'
    f'      <p><span class="label">主干：</span>{html.escape(core)}</p>\n'
    f'      <p><span class="label">修饰：</span>{html.escape(mod)}</p>\n'
    f'      <p><span class="label">参考译文：</span>{html.escape(trans)}</p>\n'
    f'    </div>'
    for title, core, mod, trans in BREAKDOWNS
)
rest = [x for x in all_words if x["w"] not in bold_words]
card_rows = "\n".join(
    f'      <tr><td>{html.escape(x["w"])}</td><td>{IPA[x["w"]]}</td>'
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
    assert "{{" not in t, re.findall(r"\{\{(\w+)\}\}", t)
    return t


day_html = render("day-template.html", {
    "DATE": DATE, "ISSUE": str(ISSUE), "TOPIC": TOPIC,
    "COUNTS": f"取词：未学习 40 + 复习 40 = 80 ｜ {english_words} 词 / {len(ENTRIES)} 处长难句 ｜ 融入 {len(bold_words)} 词",
    "SENTENCES": sent_html, "BREAKDOWN": break_html,
    "VOCAB_CARDS": "<table><thead><tr><th>word</th><th>音标</th><th>词性/释义</th><th>自拟短例句</th></tr></thead><tbody>\n" + card_rows + "\n</tbody></table>",
    "WORD_TABLE": "<table><thead><tr><th>word</th><th>来源</th><th>句中义或释义</th><th>是否融入</th></tr></thead><tbody>\n" + word_rows + "\n</tbody></table>",
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-29.html">上一期（第 20 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2021 英语（一）Text 4 ----------------
# 原文与答案经新东方在线（2021-10-15 / 2021-06-28）、福州新东方、懒笔记三方核对：36C 37B 38B 39D 40A
YEAR = "2021"
QTYPE = "细节题 / 推理题"
SOURCE = "2021 考研英语（一）Text 4 · 第 36–40 题"
TITLE = "网络中立之争：宽带监管、上诉法院与国会的下一步"
PARAS = [
    ("From the early days of broadband, advocates for consumers and web-based companies worried that the cable and phone companies selling broadband connections had the power and incentive to favor affiliated websites over their rivals’. That’s why there has been such a strong demand for rules that would prevent broadband providers from picking winners and losers online, preserving the freedom and innovation that have been the lifeblood of the internet.",
     "从宽带发展早期起，消费者权益倡导者和网络公司就担心，销售宽带接入的有线电视和电话公司有能力也有动机偏袒关联网站，冷落竞争对手。这就是为什么人们强烈要求制定规则，防止宽带提供商在网上挑选赢家和输家，保护一直是互联网命脉的自由与创新。"),
    ("Yet that demand has been almost impossible to fill—in part because of pushback from broadband providers, anti-regulatory conservatives and the courts. A federal appeals court weighed in again Tuesday, but instead of providing a badly needed resolution, it only prolonged the fight. At issue before the U.S. Court of Appeals for the District of Columbia Circuit was the latest take of the Federal Communications Commission (FCC) on net neutrality, adopted on a party-line vote in 2017. The Republican-penned order not only eliminated the strict net neutrality rules the FCC had adopted when it had a Democratic majority in 2015, but rejected the commission’s authority to require broadband providers to do much of anything. The order also declared that state and local governments couldn’t regulate broadband providers either.",
     "然而，这一要求几乎不可能得到满足——部分原因在于宽带提供商、反监管的保守派和法院的抵制。周二，一家联邦上诉法院再次介入，但它非但没有给出亟需的裁决，反而延长了这场争斗。美国哥伦比亚特区巡回上诉法院审理的，是联邦通信委员会（FCC）2017 年以党派立场投票通过的关于网络中立的最新立场。这项由共和党执笔的命令不仅废除了 FCC 在 2015 年民主党占多数时通过的严格网络中立规则，还否认了该委员会要求宽带提供商做任何事情的权力。该命令还宣布，州和地方政府同样不得监管宽带提供商。"),
    ("The commission argued that the Federal Trade Commission and the U.S. Department of Justice would protect against anti-competitive behavior, such as a broadband-providing conglomerate like AT&T favoring its own video-streaming service at the expense of Netflix and Apple TV. Yet the FCC also ended the investigations of broadband providers that imposed data caps on their rivals’ streaming services but not their own.",
     "该委员会辩称，联邦贸易委员会与美国司法部将防范反竞争行为，例如像 AT&T 这样兼具宽带业务的集团，以牺牲 Netflix 和 Apple TV 为代价偏袒自家视频流媒体服务。然而，FCC 同时也终止了对某些宽带提供商的调查——这些提供商对竞争对手的流媒体服务设置流量上限，却对自家服务不设限。"),
    ("On Tuesday, the appeals court unanimously upheld the 2017 order deregulating broadband providers, citing a Supreme Court ruling from 2005 that upheld a similarly deregulatory move. But Judge Patricia Millett rightly argued in a concurring opinion that “the result is unhinged from the realities of modern broadband service,” and said Congress or the Supreme Court could intervene to “avoid trapping Internet regulation in technological anachronism.”",
     "周二，上诉法院一致维持了 2017 年放松宽带提供商监管的命令，并援引最高法院 2005 年支持类似放松监管举措的裁决。但 Patricia Millett 法官在协同意见中中肯地指出：「这一结果脱离了现代宽带服务的现实」，并表示国会或最高法院可以介入，以「避免把互联网监管困在技术上过时的框架里」。"),
    ("In the meantime, the court threw out the FCC’s attempt to block all state rules on net neutrality, while preserving the commission’s power to preempt individual state laws that undermine its order. That means more battles like the one now going on between the Justice Department and California, which enacted a tough net neutrality law in the wake of the FCC’s abdication.",
     "与此同时，法院推翻了 FCC 试图阻止所有州级网络中立规则的做法，同时保留了该委员会优先否决破坏其命令的个别州法律的权力。这意味着还会有更多类似司法部与加州之间正在进行的争斗：在 FCC 放弃职责之后，加州颁布了一项严格的网络中立法。"),
    ("The endless legal battles and back-and-forth at the FCC cry out for Congress to act. It needs to give the commission explicit authority once and for all to bar broadband providers from meddling in the traffic on their network and to create clear rules protecting openness and innovation online.",
     "FCC 无休止的法律战与反复摇摆迫切需要国会采取行动。国会需要一劳永逸地赋予该委员会明确权力，禁止宽带提供商干预其网络上的流量，并制定清晰规则，保护网络空间的开放与创新。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (36, "细节题", "There has long been concern that broadband providers would ______.",
     ["bring web-based firms under control",
      "slow down the traffic on their network",
      "show partiality in treating clients",
      "intensify competition with their rivals"], "C",
     "定位第一段第一句：“advocates for consumers and web-based companies worried that the cable and phone companies selling broadband connections had the power and incentive to favor affiliated websites over their rivals’”。题干中 long 对应 From the early days of broadband，concern 对应 worried，broadband providers 对应 the cable and phone companies selling broadband connections；favor affiliated websites over their rivals’（偏袒关联网站、冷落对手）与 C 项 show partiality in treating clients（对待客户有偏袒）构成同义替换；第二段 picking winners and losers online 进一步印证。",
     "A 项「把网络公司置于控制之下」偷换概念：原文中 web-based companies 是与消费者一同「担忧」的一方，且偏袒 ≠ 控制；B 项「放慢其网络流量」属无中生有，首段并未提及限速，data caps 是第三段的具体调查对象；D 项「加剧与对手的竞争」方向相反，原文担忧的是宽带商利用通道优势偏袒关联方、压制竞争。"),
    (37, "细节题", "Faced with the demand for net neutrality rules, the FCC ______.",
     ["sticks to an out-of-date order",
      "takes an anti-regulatory stance",
      "has issued a special resolution",
      "has allowed the states to intervene"], "B",
     "定位第二段：“A federal appeals court weighed in again Tuesday, but instead of providing a badly needed resolution, it only prolonged the fight... The Republican-penned order not only eliminated the strict net neutrality rules... but rejected the commission’s authority to require broadband providers to do much of anything. The order also declared that state and local governments couldn’t regulate broadband providers either.” 废除严格规则 + 否认自身监管权 + 禁止州与地方政府监管，三者共同表明 FCC 采取的是反监管立场，即 B 项 takes an anti-regulatory stance。第五段 the FCC’s attempt to block all state rules 亦可佐证。",
     "A 项「坚持一项过时的命令」把第四段 Millett 法官批评的 technological anachronism（技术过时）张冠李戴为 FCC 的主动立场，且 2017 年命令并非旧命令；C 项「发布了一项特别决议」无中生有，原文只说 adopted on a party-line vote 的 order；D 项「允许各州介入」与原文相反，命令明确宣布州和地方政府不得监管，法院只是后来驳回了 FCC 全面封杀州规则的做法。"),
    (38, "细节题", "What can be learned about AT&T from Paragraph 3?",
     ["It protects against unfair competition.",
      "It engages in anti-competitive practices.",
      "It is under the FCC’s investigation.",
      "It is in pursuit of quality service."], "B",
     "定位第三段第一句：“The commission argued that ... would protect against anti-competitive behavior, such as a broadband-providing conglomerate like AT&T favoring its own video-streaming service at the expense of Netflix and Apple TV.” such as 引出例证，AT&T 是 anti-competitive behavior（反竞争行为）的具体实例，favoring its own ... at the expense of ... 即 B 项 engages in anti-competitive practices 的同义改写。",
     "A 项正反混淆：防范反竞争行为的是 FTC 与司法部，AT&T 恰是被举例的反竞争一方；C 项张冠李戴：第二句被 FCC 终止调查的是「对竞争对手流媒体设置数据上限」的宽带提供商，原文并未说 AT&T 正受调查；D 项「追求优质服务」无中生有，原文强调的是偏袒自家服务而非提升质量。"),
    (39, "细节题", "Judge Patricia Millett argues that the appeals court’s decision ______.",
     ["focuses on trivialities",
      "conveys an ambiguous message",
      "is at odds with its earlier rulings",
      "is out of touch with reality"], "D",
     "定位第四段第二句：“But Judge Patricia Millett rightly argued in a concurring opinion that ‘the result is unhinged from the realities of modern broadband service’”。结合前一句可知 the result 即上诉法院维持 2017 年命令的裁决；be unhinged from the realities of...（与现实脱节）= D 项 is out of touch with reality。后半句 technological anachronism（技术上的时代错置）进一步呼应「脱离现实」。",
     "A 项「聚焦于琐事」曲解 unhinged 一词，原文批评的是脱离现实而非抓小放大；B 项「传递含糊信息」无中生有，Millett 的批评明确而尖锐；C 项「与早期裁决矛盾」张冠李戴，法院援引 2005 年最高法院裁决正是为了说明前后一致，而非自相矛盾。"),
    (40, "推理题", "What does the author argue in the last paragraph?",
     ["Congress needs to take action to ensure net neutrality.",
      "The FCC should be put under strict supervision.",
      "Rules need to be set to diversify online services.",
      "Broadband providers’ rights should be protected."], "A",
     "末段仅两句，为总分结构。首句 “The endless legal battles and back-and-forth at the FCC cry out for Congress to act.” 直接呼吁国会出手（cry out for 迫切要求）；第二句说明具体做法：赋予 FCC 明确权力，禁止宽带商干预网络流量、制定保护开放与创新的清晰规则——这正是确保网络中立的内容，故 A 项 Congress needs to take action to ensure net neutrality 为合理推断，且呼应全文主旨。",
     "B 项「应严格监管 FCC」对象错置，作者要求的是国会授权 FCC，而非给 FCC 套上枷锁；C 项「制定规则使在线服务多元化」偷换目的，规则旨在保护 openness and innovation（开放与创新），未提服务多样化；D 项「应保护宽带提供商的权利」与作者立场相反，作者要约束宽带商干预流量。"),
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
    ("advocate", "n./vt.", "倡导者；提倡", "advocates for consumers and web-based companies"),
    ("affiliated", "adj.", "有关联的，附属的", "favor affiliated websites over their rivals’"),
    ("lifeblood", "n.", "命脉，生命线", "the freedom and innovation that have been the lifeblood of the Internet"),
    ("pushback", "n.", "抵制，反对", "because of pushback from broadband providers"),
    ("anti-regulatory", "adj.", "反对监管的", "anti-regulatory conservatives"),
    ("weigh in", "phr.", "介入，发表意见", "A federal appeals court weighed in again Tuesday"),
    ("prolong", "vt.", "延长，拖延", "it only prolonged the fight"),
    ("at issue", "phr.", "争论中的，待裁决的", "At issue before the U.S. Court of Appeals..."),
    ("party-line vote", "n.", "按党派界线投票", "adopted on a party-line vote in 2017"),
    ("penned", "adj./v.", "撰写的（pen 的过去分词）", "The Republican-penned order"),
    ("eliminate", "vt.", "废除，消除", "eliminated the strict net neutrality rules"),
    ("conglomerate", "n.", "大集团，联合企业", "a broadband-providing conglomerate like AT&T"),
    ("at the expense of", "phr.", "以……为代价", "favoring its own video-streaming service at the expense of Netflix"),
    ("data cap", "n.", "流量上限", "imposed data caps on their rivals’ streaming services"),
    ("unanimously", "adv.", "一致地", "the appeals court unanimously upheld the 2017 order"),
    ("uphold", "vt.", "维持（原判），支持", "upheld the 2017 order deregulating broadband providers"),
    ("deregulatory", "adj.", "放松监管的", "a similarly deregulatory move"),
    ("concurring opinion", "n.", "协同意见（法官附议意见）", "argued in a concurring opinion"),
    ("unhinge from", "phr.", "使脱离，使脱节", "the result is unhinged from the realities of modern broadband service"),
    ("anachronism", "n.", "时代错置，过时事物", "trapping Internet regulation in technological anachronism"),
    ("throw out", "phr.", "驳回，否决", "the court threw out the FCC’s attempt"),
    ("preempt", "vt.", "优先于，先发制人地取代", "preempt individual state laws"),
    ("undermine", "vt.", "削弱，损害", "state laws that undermine its order"),
    ("in the wake of", "phr.", "紧随……之后", "in the wake of the FCC’s abdication"),
    ("abdication", "n.", "放弃（职责），退位", "after the FCC’s abdication"),
    ("cry out for", "phr.", "亟需，大声呼吁", "cry out for Congress to act"),
    ("once and for all", "phr.", "一劳永逸地", "give the commission explicit authority once and for all"),
    ("meddle in", "phr.", "干预，插手", "bar broadband providers from meddling in the traffic"),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 1 段", "That’s why there has been such a strong demand for rules that would prevent broadband providers from picking winners and losers online, preserving the freedom and innovation that have been the lifeblood of the internet.",
     "主干为 There has been such a strong demand for rules；That’s why 引导表语从句说明原因；that would prevent... 为定语从句修饰 rules，prevent sb from doing 为固定搭配；现在分词短语 preserving the freedom and innovation 作结果/伴随状语，其中 that have been the lifeblood of the internet 为定语从句修饰 the freedom and innovation。"),
    ("第 2 段", "At issue before the U.S. Court of Appeals for the District of Columbia Circuit was the latest take of the Federal Communications Commission (FCC) on net neutrality, adopted on a party-line vote in 2017.",
     "介词短语 At issue 作表语并置于句首，引起完全倒装：正常语序为 The latest take ... was at issue before...；of the Federal Communications Commission (FCC) 与 on net neutrality 均为后置定语修饰 take（此处 take 意为「立场、看法」）；adopted on a party-line vote in 2017 为过去分词短语作后置定语，修饰 the latest take。"),
    ("第 4 段", "On Tuesday, the appeals court unanimously upheld the 2017 order deregulating broadband providers, citing a Supreme Court ruling from 2005 that upheld a similarly deregulatory move.",
     "主干为 the appeals court unanimously upheld the 2017 order；deregulating broadband providers 为现在分词短语作后置定语修饰 order（= that deregulated...）；citing a Supreme Court ruling... 为现在分词短语作伴随状语，说明法院裁决的依据；that upheld a similarly deregulatory move 为定语从句修饰 ruling。"),
    ("第 5 段", "In the meantime, the court threw out the FCC’s attempt to block all state rules on net neutrality, while preserving the commission’s power to preempt individual state laws that undermine its order.",
     "主干为 the court threw out the FCC’s attempt；to block all state rules on net neutrality 为不定式作后置定语修饰 attempt；while preserving... 为「连词 + 现在分词」构成的省略状语，与主句动作同时发生；to preempt individual state laws 为不定式修饰 power；that undermine its order 为定语从句修饰 laws。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-29.html">上一篇真题（2021 Text 3）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
