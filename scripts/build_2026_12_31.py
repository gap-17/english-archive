#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-31（第 22 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEM = os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory")
DATE = "2026-12-31"
ISSUE = 22
VOCAB = json.load(open(os.path.join(MEM, "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(MEM, "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
assert ENTRY["date"] == DATE and ENTRY["issue"] == ISSUE
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Grammar of Measurement／度量单位的语法：标准如何塑造市场与信任"

ENTRIES = [
    ("Before a <strong>guild</strong> stamped its mark on a chunk of silver, a buyer could only trust the eye; the <strong>merchandise</strong> of a distant district was as uncertain as the <strong>freight</strong> that carried it.",
     "在区间行会把印记打在一块银料上之前，买家只能相信自己的眼睛；远方地区运来的商品，和运送它的货运一样难以捉摸。",
     "guild = n. 行会、协会；merchandise = n. 商品、货品；freight = n. 货运、货物"),
    ("What followed was not a clever invention but a quiet <strong>regulation</strong>: a <strong>metric</strong> <strong>cube</strong> or <strong>cylinder</strong>, a stated <strong>diameter</strong>, a <strong>centimetre</strong> marked on a rule, each of which turned a heap of suspicion into a <strong>stack</strong> of comparable facts.",
     "随之而来的并非什么巧妙的发明，而是一项不动声色的规章：一个公制立方体或圆柱体、一个明示的直径、尺上标出的一厘米——每一样都把一堆疑心变成了一叠可以彼此比较的事实。",
     "regulation = n. 规章、标准；metric = adj. 公制的、米制的；cube = n. 立方体；cylinder = n. 圆柱体、圆筒；diameter = n. 直径；centimetre = n. 厘米；stack = n. 整齐的一叠"),
    ("A <strong>pint</strong>, an <strong>ounce</strong> or a <strong>quart</strong>, once haggled over at a market stall, could now be <strong>bundled</strong> with a printed <strong>warranty</strong> and delivered without an argument.",
     "一品脱、一盎司或一夸脱，从前要在市场摊前讨价还价，如今却可以连同一份印好的保修单捆绑出售，一路送达而不起争执。",
     "pint = n. 品脱；ounce = n. 盎司；quart = n. 夸脱；bundled = vt. 捆绑销售（原形 bundle）；warranty = n. 保修单"),
    ("The practical gain was significant to strangers: <strong>postage</strong> could be calculated, a <strong>shipment</strong> insured, and a <strong>package</strong> traced from a terminal to a kitchen.",
     "对互不相识的人来说，实际收益相当可观：邮费可以算清，一批货物可以投保，一件包裹可以从终点站一路追到厨房。",
     "postage = n. 邮费；shipment = n.（一批）运输的货物；package = n. 包裹"),
    ("Yet the <strong>lofty</strong> promise of uniformity, <strong>regardless</strong> of its evident convenience, quietly narrowed the <strong>repertoire</strong> of local judgment.",
     "然而，这种高远划一的许诺，无论便利多么显而易见，却悄悄收窄了地方判断的全部手段。",
     "lofty = adj. 崇高而高远的；regardless = adv. 不管、无论（regardless of 不顾）；repertoire = n. 全部技能、手段"),
    ("Were a steward of an old <strong>banquet</strong> to serve an <strong>oval</strong> saucer by rule alone, the guest might still miss the unmeasured warmth of the table.",
     "倘若一场旧式宴会的管事只按规矩端上一只椭圆形茶碟，宾客仍会怀念那张桌上无法计量的温情。",
     "banquet = n. 宴会、宴席；oval = adj. 椭圆形的"),
    ("Only when a <strong>leaflet</strong> states how many <strong>watts</strong> a lamp consumes, how many <strong>volts</strong> it requires and what <strong>horsepower</strong> an engine delivers does the <strong>linear</strong> language of commerce become up-to-date rather than merely tidy.",
     "只有当一张小册子写明一盏灯耗多少瓦、需要多少伏，以及一台发动机输出多少马力时，商业那套线性的语言才算跟上了时代，而不只是显得整齐。",
     "leaflet = n. 小册子、传单；watts = n. 瓦特（复数，watt）；volts = n. 伏特（复数，volt）；horsepower = n. 马力；linear = adj. 线性的"),
    ("In a <strong>miniature</strong> marketplace of <strong>innumerable</strong> labels, the <strong>constant</strong> <strong>signal</strong> of reliability is not a single curve on a chart but the rectangle of a receipt that can be questioned.",
     "在一个由数不清的标签构成的微型市场里，可靠性的恒定信号并非图表上的一条曲线，而是一张可以被质询的矩形收据。",
     "miniature = adj. 微型的、很小的；innumerable = adj. 数不清的；constant = adj. 恒定的、不变的；signal = n. 信号、标志"),
    ("Standards fixed on paper, a <strong>cluster</strong> of familiar conveniences would still vanish if trust were withdrawn; no statute can dictate how much confidence a stranger is willing to extend.",
     "即便标准白纸黑字摆在那里，一旦信任被抽走，一串习以为常的便利仍会烟消云散；没有任何法条能规定一个陌生人愿意付出多少信心。",
     "cluster = n. 一群、一组、一串"),
    ("It is the <strong>beneficial</strong> discipline of measurement, exact yet never complete, that lets modern commerce quantify goods without pretending to quantify conscience.",
     "正是度量这项有益的纪律——精确却永不完备——让现代商业得以量化货物，而不必假装也能量化良知。",
     "beneficial = adj. 有益的、有利的"),
]

BREAKDOWNS = [
    ("[L1] Before 时间状语从句 + as...as 同级比较 + that 定语从句",
     "Before a guild stamped its mark on a chunk of silver, a buyer could only trust the eye; the merchandise of a distant district was as uncertain as the freight that carried it.",
     "Before 引导时间状语从句；分号连接两个并列分句，后一分句主干为 the merchandise ... was as uncertain as the freight，为 as...as 同级比较；that carried it 为限制性定语从句修饰 the freight，that 作主语不可省略。",
     "在区间行会把印记打在一块银料上之前，买家只能相信自己的眼睛；远方地区运来的商品，和运送它的货运一样难以捉摸。"),
    ("[L2] What 主语从句 + 冒号后同位列举 + each of which 非限定性定语从句 + 过去分词后置定语",
     "What followed was not a clever invention but a quiet regulation: a metric cube or cylinder, a stated diameter, a centimetre marked on a rule, each of which turned a heap of suspicion into a stack of comparable facts.",
     "What followed 为 What 引导的主语从句（= the thing that followed）；表语由 not...but... 连接；冒号后三个名词短语对 a quiet regulation 作同位说明，marked on a rule 为过去分词短语作后置定语修饰 a centimetre；each of which 引导非限定性定语从句，指代前面列举的各项，turn A into B 为固定搭配。",
     "随之而来的并非什么巧妙的发明，而是一项不动声色的规章：一个公制立方体或圆柱体、一个明示的直径、尺上标出的一厘米——每一样都把一堆疑心变成了一叠可以彼此比较的事实。"),
    ("[L3] 过去分词短语作插入状语 + 被动语态 + 并列不定式",
     "A pint, an ounce or a quart, once haggled over at a market stall, could now be bundled with a printed warranty and delivered without an argument.",
     "主语为 A pint, an ounce or a quart；once haggled over at a market stall 为「连词 + 过去分词」构成的省略状语（= once they were haggled over...），两逗号之间相当于插入成分；谓语为 could now be bundled ... and (be) delivered 的并列被动结构，with a printed warranty 作方式状语，printed 为过去分词作前置定语。",
     "一品脱、一盎司或一夸脱，从前要在市场摊前讨价还价，如今却可以连同一份印好的保修单捆绑出售，一路送达而不起争执。"),
    ("[L4] 冒号后三项并列分句（情态动词共享）+ 过去分词作宾语补足语",
     "The practical gain was significant to strangers: postage could be calculated, a shipment insured, and a package traced from a terminal to a kitchen.",
     "冒号后列举三项并列分句说明 gain 的具体内容，后两项省略了共享的 could be：a shipment (could be) insured 与 a package (could be) traced；insured / traced 均为过去分词，与 be 构成被动语态；from a terminal to a kitchen 为介词短语作范围状语。",
     "对互不相识的人来说，实际收益相当可观：邮费可以算清，一批货物可以投保，一件包裹可以从终点站一路追到厨房。"),
    ("[L5] 插入语 regardless of + 动名词短语 + 主谓宾",
     "Yet the lofty promise of uniformity, regardless of its evident convenience, quietly narrowed the repertoire of local judgment.",
     "主干为 Yet the lofty promise of uniformity quietly narrowed the repertoire of local judgment；of uniformity 为后置定语修饰 promise；regardless of its evident convenience 为介词短语作让步插入语，用逗号隔开，其中 of 后接名词短语（含动名词 convenience 的同位修饰）；quietly 为方式状语。",
     "然而，这种高远划一的许诺，无论便利多么显而易见，却悄悄收窄了地方判断的全部手段。"),
    ("[L6] Were...to do 省略 if 的虚拟条件倒装 + might + 名词性从句省略",
     "Were a steward of an old banquet to serve an oval saucer by rule alone, the guest might still miss the unmeasured warmth of the table.",
     "Were a steward ... to serve... 为省略 if 的虚拟条件倒装（= If a steward ... were to serve...），表示对将来的假设；主句 the guest might still miss... 用「might + 动词原形」；of an old banquet 为后置定语修饰 a steward，by rule alone 为方式状语，unmeasured 为过去分词转化形容词作前置定语。",
     "倘若一场旧式宴会的管事只按规矩端上一只椭圆形茶碟，宾客仍会怀念那张桌上无法计量的温情。"),
    ("[L7] Only + when 状语从句置于句首的部分倒装 + how many / what 并列宾语从句",
     "Only when a leaflet states how many watts a lamp consumes, how many volts it requires and what horsepower an engine delivers does the linear language of commerce become up-to-date rather than merely tidy.",
     "Only 与 when 引导的时间状语从句一并置于句首，主句用部分倒装 does the linear language of commerce become...（正常语序为 the linear language ... becomes...）；states 后接三个并列宾语从句：how many watts a lamp consumes、how many volts it requires、what horsepower an engine delivers，其中 what 作 horsepower 的定语；rather than merely tidy 为比较状语。",
     "只有当一张小册子写明一盏灯耗多少瓦、需要多少伏，以及一台发动机输出多少马力时，商业那套线性的语言才算跟上了时代，而不只是显得整齐。"),
    ("[L8] not...but... 并列表语 + that 定语从句 + 介词短语作定语",
     "In a miniature marketplace of innumerable labels, the constant signal of reliability is not a single curve on a chart but the rectangle of a receipt that can be questioned.",
     "句首 In a miniature marketplace of innumerable labels 作地点状语，其中 of innumerable labels 修饰 marketplace；主干为 the constant signal of reliability is not...but...，并列表语分别为 a single curve on a chart 与 the rectangle of a receipt；that can be questioned 为限制性定语从句修饰 the rectangle of a receipt（即收据），用被动语态。",
     "在一个由数不清的标签构成的微型市场里，可靠性的恒定信号并非图表上的一条曲线，而是一张可以被质询的矩形收据。"),
    ("[L9] 独立主格（名词 + 过去分词）+ if 虚拟条件句 + how much 宾语从句",
     "Standards fixed on paper, a cluster of familiar conveniences would still vanish if trust were withdrawn; no statute can dictate how much confidence a stranger is willing to extend.",
     "句首 Standards fixed on paper 为独立主格结构（名词 Standards + 过去分词 fixed），逻辑主语与主句主语 a cluster of familiar conveniences 不同，作让步/条件状语；主句 would still vanish 与 if trust were withdrawn 构成与现在事实相反的虚拟条件（were 体现虚拟）；分号后 no statute can dictate 接 how much confidence 引导的宾语从句，be willing to do 为固定搭配。",
     "即便标准白纸黑字摆在那里，一旦信任被抽走，一串习以为常的便利仍会烟消云散；没有任何法条能规定一个陌生人愿意付出多少信心。"),
    ("[L10] It is...that... 强调句 + 插入语 + without 动名词短语",
     "It is the beneficial discipline of measurement, exact yet never complete, that lets modern commerce quantify goods without pretending to quantify conscience.",
     "It is...that... 为强调句型，被强调部分为主语 the beneficial discipline of measurement；exact yet never complete 为形容词短语作插入语（补充说明 measurement 的性质）；去掉强调框架后为 The beneficial discipline of measurement lets modern commerce quantify goods...，let sb do sth 为省略 to 的不定式作宾补；without pretending to quantify conscience 为「介词 + 动名词」作伴随状语。",
     "正是度量这项有益的纪律——精确却永不完备——让现代商业得以量化货物，而不必假装也能量化良知。"),
]

BASE = {"bundled": "bundle", "watts": "watt", "volts": "volt", "stamped": "stamp"}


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
    "shipment": "/ˈʃɪpmənt/", "merchandise": "/ˈmɜːtʃəndaɪs/", "postage": "/ˈpəʊstɪdʒ/",
    "leaflet": "/ˈliːflət/", "banquet": "/ˈbæŋkwɪt/", "feast": "/fiːst/",
    "serial": "/ˈsɪəriəl/", "stereo": "/ˈsteriəʊ/", "warranty": "/ˈwɒrənti/",
    "freight": "/freɪt/", "repertoire": "/ˈrepətwɑː(r)/", "guild": "/ɡɪld/",
    "up-to-date": "/ˌʌp tə ˈdeɪt/", "oval": "/ˈəʊvl/", "linear": "/ˈlɪniə(r)/",
    "cylinder": "/ˈsɪlɪndə(r)/", "loop": "/luːp/", "curve": "/kɜːv/",
    "cube": "/kjuːb/", "rectangle": "/ˈrektæŋɡl/", "lofty": "/ˈlɒfti/",
    "sphere": "/sfɪə(r)/", "batch": "/bætʃ/", "heap": "/hiːp/",
    "stack": "/stæk/", "bundle": "/ˈbʌndl/", "gang": "/ɡæŋ/",
    "diameter": "/daɪˈæmɪtə(r)/", "centimetre": "/ˈsentɪmiːtə(r)/",
    "pint": "/paɪnt/", "ounce": "/aʊns/", "quart": "/kwɔːt/",
    "volt": "/vəʊlt/", "horsepower": "/ˈhɔːspaʊə(r)/", "miniature": "/ˈmɪnətʃə(r)/",
    "chunk": "/tʃʌŋk/", "innumerable": "/ɪˈnjuːmərəbl/", "cluster": "/ˈklʌstə(r)/",
    "watt": "/wɒt/", "metric": "/ˈmetrɪk/",
    "circus": "/ˈsɜːkəs/", "minus": "/ˈmaɪnəs/", "significant": "/sɪɡˈnɪfɪkənt/",
    "nephew": "/ˈnefjuː/", "signature": "/ˈsɪɡnətʃə(r)/", "oxygen": "/ˈɒksɪdʒən/",
    "religious": "/rɪˈlɪdʒəs/", "package": "/ˈpækɪdʒ/", "regulation": "/ˌreɡjuˈleɪʃn/",
    "stimulate": "/ˈstɪmjuleɪt/", "singular": "/ˈsɪŋɡjələ(r)/", "motion": "/ˈməʊʃn/",
    "saucer": "/ˈsɔːsə(r)/", "soldier": "/ˈsəʊldʒə(r)/", "regardless": "/rɪˈɡɑːdləs/",
    "constant": "/ˈkɒnstənt/", "muscle": "/ˈmʌsl/", "murder": "/ˈmɜːdə(r)/",
    "mushroom": "/ˈmʌʃrʊm/", "sausage": "/ˈsɒsɪdʒ/", "scissors": "/ˈsɪzəz/",
    "salesman": "/ˈseɪlzmən/", "sculpture": "/ˈskʌlptʃə(r)/", "brochure": "/ˈbrəʊʃə(r)/",
    "charity": "/ˈtʃærəti/", "paragraph": "/ˈpærəɡrɑːf/", "terminal": "/ˈtɜːmɪnl/",
    "splendid": "/ˈsplendɪd/", "signal": "/ˈsɪɡnəl/", "orbit": "/ˈɔːbɪt/",
    "district": "/ˈdɪstrɪkt/", "brilliant": "/ˈbrɪliənt/", "stadium": "/ˈsteɪdiəm/",
    "powder": "/ˈpaʊdə(r)/", "statue": "/ˈstætjuː/", "steward": "/ˈstjuːəd/",
    "beneficial": "/ˌbenɪˈfɪʃl/", "superior": "/suːˈpɪəriə(r)/", "premier": "/ˈpremiə(r)/",
    "racket": "/ˈrækɪt/",
}

EXAMPLE = {
    "shipment": "The shipment arrived two days late.",
    "merchandise": "The shop displayed its merchandise in the window.",
    "postage": "Postage is free for orders over fifty yuan.",
    "leaflet": "A leaflet explained the new recycling rules.",
    "banquet": "The city held a banquet for visiting scholars.",
    "feast": "The harvest feast drew the whole village.",
    "serial": "The novel was adapted as a television serial.",
    "stereo": "She turned on the stereo while cooking.",
    "warranty": "The laptop comes with a two-year warranty.",
    "freight": "Freight costs rose sharply last winter.",
    "repertoire": "The pianist expanded her repertoire this season.",
    "guild": "The weavers' guild set strict quality rules.",
    "up-to-date": "The map is fully up-to-date.",
    "oval": "The table has an oval top.",
    "linear": "The graph shows a linear rise in prices.",
    "cylinder": "The engine has six cylinders.",
    "loop": "The path forms a loop around the lake.",
    "curve": "The road takes a sharp curve near the bridge.",
    "cube": "Cut the cheese into small cubes.",
    "rectangle": "Fold the paper into a rectangle.",
    "lofty": "The lofty claims were met with scepticism.",
    "sphere": "This lies outside the sphere of public policy.",
    "batch": "The first batch of tablets passed inspection.",
    "heap": "A heap of old cables lay in the corner.",
    "stack": "There is a stack of reports on her desk.",
    "bundle": "The books were tied in a bundle.",
    "gang": "A gang of workmen repaired the wall.",
    "diameter": "The pipe has a diameter of ten centimetres.",
    "centimetre": "The margin is two centimetres wide.",
    "pint": "He ordered a pint of bitter.",
    "ounce": "Add an ounce of sugar to the mixture.",
    "quart": "The jug holds a quart of milk.",
    "volt": "The device runs on twelve volts.",
    "horsepower": "The old car had only forty horsepower.",
    "miniature": "She collected miniature railway models.",
    "chunk": "He cut a chunk of bread for breakfast.",
    "innumerable": "The archive contains innumerable letters.",
    "cluster": "A cluster of shops stands near the station.",
    "watt": "Replace it with a low-watt bulb.",
    "metric": "The country adopted the metric system in 1971.",
    "circus": "The circus pitched its tent on the common.",
    "minus": "The temperature fell to minus five.",
    "significant": "The study found a significant difference.",
    "nephew": "Her nephew studies architecture in Leeds.",
    "signature": "The painter's signature is in the lower corner.",
    "oxygen": "Fish take oxygen from the water.",
    "religious": "The town has several religious festivals.",
    "package": "The package was delivered this morning.",
    "regulation": "New safety regulation took effect in June.",
    "stimulate": "The grant was meant to stimulate research.",
    "singular": "“Mouse” is singular; “mice” is plural.",
    "motion": "The committee put forward a motion to adjourn.",
    "saucer": "She placed the cup on a saucer.",
    "soldier": "The soldier was stationed near the border.",
    "regardless": "The match went ahead regardless of the rain.",
    "constant": "The pump kept a constant pressure.",
    "muscle": "He strained a muscle while lifting boxes.",
    "murder": "The murder was investigated for months.",
    "mushroom": "Small clinics began to mushroom in the district.",
    "sausage": "The banquet began with grilled sausages.",
    "scissors": "She cut the ribbon with a pair of scissors.",
    "salesman": "The salesman demonstrated the new machine.",
    "sculpture": "The sculpture was carved from marble.",
    "brochure": "The brochure lists opening hours and fees.",
    "charity": "The proceeds went to a local charity.",
    "paragraph": "Rewrite the final paragraph more clearly.",
    "terminal": "The bus terminal stands beside the market.",
    "splendid": "The view from the hill is splendid.",
    "signal": "The signal faded as the train entered the tunnel.",
    "orbit": "The satellite completed one orbit in ninety minutes.",
    "district": "The old district is now a pedestrian zone.",
    "brilliant": "It was a brilliant solution to a difficult problem.",
    "stadium": "The stadium holds sixty thousand spectators.",
    "powder": "The chemist weighed a pinch of white powder.",
    "statue": "A bronze statue stands in the square.",
    "steward": "The steward showed us to our seats.",
    "beneficial": "Regular reading is beneficial to vocabulary growth.",
    "superior": "The newer model is superior in several respects.",
    "premier": "The premier addressed the nation last night.",
    "racket": "The noise from the building site was a racket.",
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
    "PREV_LINK": '<a href="2026-12-30.html">上一期（第 21 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2022 英语（一）Text 1 ----------------
# 原文经英语真题网、启航考研核对；答案经英语真题网、中公教育、高顿、新东方在线四方核对：21A 22C 23D 24D 25B
YEAR = "2022"
QTYPE = "细节题 / 推理题"
SOURCE = "2022 考研英语（一）Text 1 · 第 21–25 题"
TITLE = "塑料艺术品的保存难题：博物馆里的「定时炸弹」与时代记忆"
PARAS = [
    ("People often complain that plastics are too durable. Water bottles, shopping bags, and other trash litter the planet, from Mount Everest to the Mariana Trench, because plastics are everywhere and don’t break down easily. But some plastic materials change over time. They crack and frizzle. They “weep” out additives. They melt into sludge. All of which creates huge headaches for institutions, such as museums, trying to preserve culturally important objects. The variety of plastic objects at risk is dizzying: early radios, avant-garde sculptures, celluloid animation stills from Disney films, the first artificial heart.",
     "人们常常抱怨塑料太耐久。水瓶、购物袋和其他垃圾遍布全球，从珠穆朗玛峰到马里亚纳海沟，因为塑料无处不在且不易分解。但有些塑料材料会随时间变化：它们开裂、卷曲，渗出添加剂，融化成泥浆。凡此种种，给博物馆等试图保存重要文化物品的机构带来巨大麻烦。面临风险的塑料物件种类繁多，令人眼花缭乱：早期收音机、先锋派雕塑、迪士尼影片的赛璐珞动画定格、第一颗人造心脏。"),
    ("Certain artifacts are especially vulnerable because some pioneers in plastic art didn’t always know how to mix ingredients properly, says Thea van Oosten, a polymer chemist who, until retiring a few years ago, worked for decades at the Cultural Heritage Agency of the Netherlands (RCE). “It’s like baking a cake: If you don’t have exact amounts, it goes wrong,” she says. “The object you make is already a time bomb.”",
     "聚合物化学家西娅·范·奥斯滕说，某些手工艺品尤其脆弱，因为塑料艺术的一些先驱并不总能恰当地配比原料；她几年前退休前，在荷兰文化遗产局工作了数十年。她说：「这就像烤蛋糕：用量不精确，就会出问题。你做出来的物件本身就已经是一颗定时炸弹。」"),
    ("And sometimes, it’s not the artist’s fault. In the 1960s, the Italian artist Piero Gilardi began to create hundreds of bright, colorful foam pieces. Those pieces included small beds of roses and other items as well as a few dozen “nature carpets”—large rectangles decorated with foam pumpkins, cabbages, and watermelons. He wanted viewers to walk around on the carpets—which meant they had to be durable.",
     "有时这并非艺术家的过错。20 世纪 60 年代，意大利艺术家皮耶罗·吉拉尔迪开始创作数百件色彩鲜亮的泡沫作品，其中有小小的玫瑰花坛等物件，还有几十块「自然地毯」——饰以泡沫南瓜、卷心菜和西瓜的大矩形。他希望观众能在地毯上走动，这就意味着它们必须耐用。"),
    ("Unfortunately, the polyurethane foam he used is inherently unstable. It’s especially vulnerable to light damage, and by the mid-1990s, Gilardi’s pumpkins, roses, and other figures were splitting and crumbling. Museums locked some of them away in the dark.",
     "遗憾的是，他使用的聚氨酯泡沫本身就不稳定，尤其容易受光照损害。到 20 世纪 90 年代中期，吉拉尔迪的南瓜、玫瑰和其他造型已经开始开裂碎裂。博物馆把其中一些锁进暗处封存。"),
    ("So van Oosten and colleagues worked to preserve Gilardi’s sculptures. They infused some with stabilizing and consolidating chemicals. Van Oosten calls those chemicals “sunscreens” because their goal was to prevent further light damage and rebuild worn polymer fibers. She is proud that several sculptures have even gone on display again, albeit sometimes beneath protective cases.",
     "于是范·奥斯滕和同事着手保护吉拉尔迪的雕塑，为其中一些注入稳定与加固用化学品。范·奥斯滕称这些化学品为「防晒霜」，因为目标是防止进一步的光损伤并修复磨损的聚合物纤维。她自豪地说，已有几件雕塑重新展出，尽管有时被置于保护罩之下。"),
    ("Despite success stories like van Oosten’s, preservation of plastics will likely get harder. Old objects continue to deteriorate. Worse, biodegradable plastics, designed to disintegrate, are increasingly common.",
     "尽管有范·奥斯滕这样的成功案例，塑料的保存很可能变得更难。旧物件持续劣化；更糟的是，被设计成可分解的生物降解塑料正越来越普遍。"),
    ("And more is at stake here than individual objects. Joana Lia Ferreira, an assistant professor of conservation and restoration at the NOVA School of Science and Technology, notes that archaeologists first defined the great material ages of human history—Stone Age, Iron Age, and so on—after examining artifacts in museums. We now live in an age of plastic, she says, “and what we decide to collect today, what we decide to preserve...will have a strong impact on how in the future we’ll be seen.”",
     "而且，事关重大的远不止单件物品。新科技学院保护与修复学助理教授若阿娜·利亚·费雷拉指出，考古学家是在检视博物馆藏品之后，才首次划分出人类历史上伟大的物质时代——石器时代、铁器时代等等。她说，我们如今生活在塑料时代，「我们今天决定收藏什么、决定保存什么……将对我们未来如何被后人看待产生重大影响」。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (21, "细节题", "According to Paragraph 1, museums are faced with difficulties in ______.",
     ["maintaining their plastic items",
      "obtaining durable plastic artifacts",
      "handling outdated plastic exhibits",
      "classifying their plastic collections"], "A",
     "定位第一段：“But some plastic materials change over time. They crack and frizzle. They ‘weep’ out additives. They melt into sludge. All of which creates huge headaches for institutions, such as museums, trying to preserve culturally important objects.” 题干中 difficulties 对应 huge headaches，museums 对应 institutions such as museums，are faced with 对应 trying to preserve；preserve（保存、维护）与 A 项 maintaining 构成同义替换，their plastic items 概括上文的 plastic objects。",
     "B 项「获得耐久的塑料文物」偏离问题：原文说的是现有塑料藏品会降解，而非难以获取耐久品，且首段塑料太耐久只是人们对环境污染的抱怨；C 项「处理过时的展品」中 outdated 属无中生有；D 项「给塑料藏品分类」无中生有，首段只说种类多得令人眩晕（dizzying），并未说分类困难。"),
    (22, "细节题", "Van Oosten believes that certain plastic objects are ______.",
     ["immune to decay",
      "improperly shaped",
      "inherently flawed",
      "complex in structure"], "C",
     "定位第二段：“Certain artifacts are especially vulnerable because some pioneers in plastic art didn’t always know how to mix ingredients properly” 与 “The object you make is already a time bomb.” 原料配比失当、成品一开始就是「定时炸弹」，说明某些塑料制品在制作时就带有先天缺陷，正是 C 项 inherently flawed（天生有缺陷）的凝练同义替换。",
     "A 项「不会腐烂」与 especially vulnerable 及 time bomb 正好相反；B 项「形状不当」偷换概念，问题出在原料配比（mix ingredients），不是造型；D 项「结构复杂」无中生有，原文未讨论结构复杂度。"),
    (23, "推理题", "Museums stopped exhibiting some of Gilardi’s artworks to ______.",
     ["keep them from hurting visitors",
      "duplicate them for future display",
      "have their ingredients analyzed",
      "prevent them from further damage"], "D",
     "定位第三、四段：Gilardi 想让观众踩踏地毯，故要求作品耐用；但第四段指出 “the polyurethane foam he used is inherently unstable. It’s especially vulnerable to light damage, and by the mid-1990s ... were splitting and crumbling. Museums locked some of them away in the dark.” 把作品锁进暗处，目的正是避开光照、防止继续开裂碎裂，即 D 项 prevent them from further damage（避免进一步受损），第五段 prevent further light damage 亦可直接印证。",
     "A 项「防止伤及观众」无中生有，原文并未说作品有安全威胁；B 项「复制以备日后展出」未提及复制；C 项「分析其成分」张冠李戴，分析成分、注入稳定剂是第五段范·奥斯滕团队的修复工作，而非博物馆封存展品的目的。"),
    (24, "推理题", "The author thinks that preservation of plastics is ______.",
     ["costly",
      "unworthy",
      "unpopular",
      "challenging"], "D",
     "定位第六段首句：“Despite success stories like van Oosten’s, preservation of plastics will likely get harder.” 尽管有成功案例，保存工作仍将变得更难；随后给出两条原因——旧物持续劣化、可降解塑料日益增多。get harder 与 D 项 challenging（有挑战性的）构成同义替换，且 Despite 转折体现作者审慎、不乐观的整体判断。",
     "A 项「昂贵的」文中未谈成本；B 项「不值得的」与作者惋惜、呼吁重视的语气相反，末段更强调保存关乎时代记忆；C 项「不受欢迎的」无中生有。"),
    (25, "推理题", "In Ferreira’s opinion, preservation of plastic artifacts ______.",
     ["will inspire future scientific research",
      "has profound historical significance",
      "will help us separate the material ages",
      "has an impact on today’s cultural life"], "B",
     "定位第七段：“archaeologists first defined the great material ages of human history—Stone Age, Iron Age, and so on—after examining artifacts in museums. We now live in an age of plastic, she says, ‘and what we decide to collect today, what we decide to preserve...will have a strong impact on how in the future we’ll be seen.’” 博物馆藏品定义了历史物质时代，而今天保存什么将决定后人如何评价我们这个时代，故保存塑料文物具有深远的历史意义，B 项 has profound historical significance 是对「划分物质时代 + 影响未来形象」的概括升华。",
     "A 项「将激发未来科研」无中生有；C 项「有助于划分物质时代」偷换时态与主体，划分时代是考古学家已经做过的事（first defined... after examining），并非保存塑料文物的功能；D 项「影响当今文化生活」时间错位，原文强调的是对「未来如何看待我们」的影响。"),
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
    ("durable", "adj.", "耐久的，耐用的", "plastics are too durable"),
    ("litter", "vt.", "乱扔垃圾，使遍布", "trash litter the planet"),
    ("break down", "phr.", "分解，损坏", "don’t break down easily"),
    ("frizzle", "vi.", "卷曲，皱缩", "They crack and frizzle."),
    ("weep out", "phr.", "渗出，流出", "They “weep” out additives."),
    ("additive", "n.", "添加剂", "weep out additives"),
    ("sludge", "n.", "泥浆，污泥", "They melt into sludge."),
    ("avant-garde", "adj.", "先锋派的，前卫的", "avant-garde sculptures"),
    ("celluloid", "n.", "赛璐珞（早期胶片材料）", "celluloid animation stills"),
    ("artifact", "n.", "手工艺品，文物", "Certain artifacts are especially vulnerable"),
    ("vulnerable", "adj.", "易受损害的，脆弱的", "especially vulnerable to light damage"),
    ("ingredient", "n.", "成分，原料", "how to mix ingredients properly"),
    ("polymer", "n.", "聚合物", "a polymer chemist"),
    ("time bomb", "n.", "定时炸弹（喻潜在隐患）", "The object you make is already a time bomb."),
    ("foam", "n.", "泡沫材料", "hundreds of bright, colorfful foam pieces".replace("colorfful", "colorful")),
    ("polyurethane", "n.", "聚氨酯", "the polyurethane foam he used"),
    ("inherently", "adv.", "天生地，固有地", "is inherently unstable"),
    ("crumble", "vi.", "碎裂，崩解", "were splitting and crumbling"),
    ("infuse", "vt.", "注入，灌输", "infused some with stabilizing and consolidating chemicals"),
    ("consolidate", "vt.", "加固，巩固", "stabilizing and consolidating chemicals"),
    ("albeit", "conj.", "尽管，虽然", "albeit sometimes beneath protective cases"),
    ("deteriorate", "vi.", "恶化，劣化", "Old objects continue to deteriorate."),
    ("biodegradable", "adj.", "可生物降解的", "biodegradable plastics"),
    ("disintegrate", "vi.", "分解，碎裂", "designed to disintegrate"),
    ("at stake", "phr.", "处于危险中，事关重大", "more is at stake here than individual objects"),
    ("conservation", "n.", "保护，保存（文物等）", "a professor of conservation and restoration"),
    ("material age", "n.", "物质时代（如石器时代）", "defined the great material ages of human history"),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 1 段", "Water bottles, shopping bags, and other trash litter the planet, from Mount Everest to the Mariana Trench, because plastics are everywhere and don’t break down easily.",
     "主干为 Water bottles, shopping bags, and other trash litter the planet；from Mount Everest to the Mariana Trench 为介词短语作范围状语，强调污染之广；because 引导原因状语从句，内含 and 连接的两个并列谓语 are everywhere 与 don’t break down easily。"),
    ("第 2 段", "Certain artifacts are especially vulnerable because some pioneers in plastic art didn’t always know how to mix ingredients properly, says Thea van Oosten, a polymer chemist who, until retiring a few years ago, worked for decades at the Cultural Heritage Agency of the Netherlands (RCE).",
     "主句为 Certain artifacts are especially vulnerable，because 引导原因状语从句，其中 how to mix ingredients properly 为「疑问词 + 不定式」作 know 的宾语；says Thea van Oosten 为倒装引述语；a polymer chemist 作 Thea van Oosten 的同位语，who 引导定语从句修饰该同位语，until retiring a few years ago 为时间状语插入其中。"),
    ("第 4 段", "It’s especially vulnerable to light damage, and by the mid-1990s, Gilardi’s pumpkins, roses, and other figures were splitting and crumbling.",
     "and 连接两个并列分句；第二分句主干为 Gilardi’s pumpkins, roses, and other figures were splitting and crumbling，用过去进行时生动描写 20 世纪 90 年代中期持续发生的开裂碎裂过程；by the mid-1990s 为「到……时为止」的时间状语。"),
    ("第 7 段", "Joana Lia Ferreira, an assistant professor of conservation and restoration at the NOVA School of Science and Technology, notes that archaeologists first defined the great material ages of human history—Stone Age, Iron Age, and so on—after examining artifacts in museums.",
     "主干为 Joana Lia Ferreira notes that...；an assistant professor... 为同位语，其中 at the NOVA School... 为后置定语；that 引导宾语从句，主干为 archaeologists first defined the great material ages；破折号之间 Stone Age, Iron Age, and so on 为同位语举例；after examining artifacts in museums 为「介词 + 动名词」作时间状语。"),
    ("第 7 段", "“and what we decide to collect today, what we decide to preserve...will have a strong impact on how in the future we’ll be seen.”",
     "引语主干为 ...will have a strong impact on...；主语由两个并列的 what 从句构成：what we decide to collect today 与 what we decide to preserve；介词 on 后接 how 引导的宾语从句，其中 in the future 为插入的时间状语，从句用被动语态 we’ll be seen（后人将如何看待我们）。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-30.html">上一篇真题（2021 Text 4）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
