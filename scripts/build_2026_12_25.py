#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-25（第 17 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-25"
ISSUE = 17
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
assert ENTRY["date"] == DATE and ENTRY["issue"] == ISSUE
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Quiet Biography of Everyday Things／日常器物如何悄悄塑造公共生活"
ENTRIES = [
    ("Every kitchen drawer, a small museum of <strong>civilization</strong> in its own right, holds objects whose plainness conceals a long negotiation between <strong>convenience</strong> and <strong>integrity</strong>, accompanying households through generations without asking to be admired.",
     "每一只厨房抽屉，本身便是文明的一座小型博物馆，其中存放的寻常器物以朴素外表掩盖了便利与完好之间漫长的权衡，陪着一代又一代人家过日子，却不曾求人赞赏。",
     "civilization = n. 文明、文明社会；convenience = n. 便利、方便；integrity = n. 完整、完好"),
    ("What the <strong>thermometer</strong> and the <strong>compass</strong> quietly promise is that <strong>subjective</strong> impressions can be rendered into <strong>variable</strong> yet legible numbers, a conversion on which modern management has learned to rely.",
     "温度计与罗盘默默许诺的，是让主观印象转译为可变却可读的数字；正是这种转换，成了现代管理渐次倚赖的基础。",
     "thermometer = n. 温度计；compass = n. 罗盘、指南针；subjective = adj. 主观的；variable = adj. 可变的、多变的"),
    ("Yet the <strong>minimum</strong> required to make a <strong>ferry</strong> seaworthy is rarely the <strong>maximum</strong> that taxpayers are prepared to fund in advance, since every <strong>precaution</strong> looks like waste until the night it averts a disaster.",
     "然而让一艘渡船适航所需的最低投入，很少等于纳税人愿意预先拨付的最高额度；毕竟每一项预防措施，在它避免灾难的那个夜晚到来之前，看上去都像浪费。",
     "minimum = n. 最低限度；ferry = n. 渡船、渡轮；maximum = n. 最高限度；precaution = n. 预防措施"),
    ("Seldom does a <strong>pedestrian</strong> notice the <strong>tile</strong> underfoot or the <strong>hose</strong> coiled beside a municipal <strong>locker</strong>, for familiarity turns painstaking design into invisible background.",
     "行人很少留意脚下的瓷砖，或市政储物柜旁盘卷的水管，因为一旦熟视无睹，再费心的设计也会退为看不见的背景。",
     "pedestrian = n. 行人、步行者；tile = n. 瓷砖、地砖；hose = n. 软管、胶管；locker = n. 储物柜、寄物柜"),
    ("At the <strong>destination</strong> of a modest <strong>outing</strong>, even a <strong>motel</strong> <strong>knob</strong> can <strong>distinguish</strong> an establishment that respects its guests from one that merely processes them, so slight are the signals by which trust is judged.",
     "在一趟朴素短途旅行的目的地，哪怕汽车旅馆门上一枚旋钮，也足以把尊重客人的店家与只把客人当流程处理的店家区分开来；信任所凭的凭据，竟如此细微。",
     "destination = n. 目的地；outing = n. 远足、短途旅行；motel = n. 汽车旅馆；knob = n. 旋钮、球形把手；distinguish = v. 区分、辨别"),
    ("Were a <strong>liner</strong> or a <strong>tanker</strong> to lose its bearings, the <strong>revenue</strong> at stake would quickly exceed whatever its directors had dared to <strong>anticipate</strong> in their annual projections.",
     "倘若一艘客轮或油轮迷失方位，所涉收入损失便会迅速超出董事们在年度预测中敢设想的限度。",
     "liner = n. 邮轮、客轮；tanker = n. 油轮；revenue = n. 收入、收益；anticipate = vt. 预料、预计"),
    ("The <strong>porcelain</strong> cup and the <strong>linen</strong> <strong>quilt</strong> are treated as private comforts, yet their later display in a gallery suggests that domestic standards, too, are <strong>democratic</strong> achievements.",
     "瓷杯与亚麻被子被当作私人慰藉，可它们日后陈列于展馆，却提示我们：家常的尺度同样是一项民主的成就。",
     "porcelain = n. 瓷、瓷器；linen = n. 亚麻布；quilt = n. 被子；democratic = adj. 民主的"),
    ("It is not the <strong>magnet</strong> on a refrigerator door but the quiet <strong>discipline</strong> of an <strong>appointment</strong> ledger that prevents a city's public life from dissolving into favour.",
     "使一座城市的公共生活不致瓦解为人情偏袒的，不是冰箱门上的一块磁铁，而是一本预约登记簿所体现的静默纪律。",
     "magnet = n. 磁铁、有吸引力之物；discipline = n. 纪律、自制力；appointment = n. 约定、预约"),
    ("A comprehensive exhibition of such implements would pronounce no verdict on progress, their surfaces worn smooth by hands that <strong>calculate</strong> nothing beyond the day's immediate task.",
     "把这类器具办成一场全面展览，也未必会对进步下什么断语；经年累月的手把它们的表面磨得光亮，而那些手盘算的，从来只是眼前当天的活计。",
     "calculate = vt. 计算、盘算"),
    ("To anticipate the minimum of convenience that a democratic civilization owes its citizens is to admit that <strong>nowadays</strong> the grandest <strong>philosophy</strong> may lurk in a sponge or a strap.",
     "要预估一个民主文明亏欠其公民的最低便利，就等于承认：如今最宏大的哲学，也许就藏在一块海绵或一条带子之中。",
     "nowadays = adv. 如今、现今；philosophy = n. 哲学、信条"),
]

BREAKDOWNS = [
    ("[L1] 同位语 + whose 限定性定语从句 + 现在分词短语作伴随状语",
     "Every kitchen drawer, a small museum of civilization in its own right, holds objects whose plainness conceals a long negotiation between convenience and integrity, accompanying households through generations without asking to be admired.",
     "主干为 Every kitchen drawer holds objects；a small museum of civilization in its own right 为插入的同位语，补充说明主语；whose plainness conceals... 为限定性定语从句修饰 objects，其中 between A and B 作 negotiation 的后置定语；accompanying households... 为现在分词短语作伴随状语，without asking... 为介词短语作方式状语。",
     "每一只厨房抽屉，本身便是文明的一座小型博物馆，其中存放的寻常器物以朴素外表掩盖了便利与完好之间漫长的权衡，陪着一代又一代人家过日子，却不曾求人赞赏。"),
    ("[L2] What 主语从句 + that 表语从句 + 同位语 + on which 非限定性定语从句 + 被动语态",
     "What the thermometer and the compass quietly promise is that subjective impressions can be rendered into variable yet legible numbers, a conversion on which modern management has learned to rely.",
     "What the thermometer and the compass quietly promise 为 what 引导的主语从句；is 后 that subjective impressions can be rendered... 为表语从句，含情态动词被动语态 be rendered into；a conversion 为前面整句的同位语；on which modern management has learned to rely 为“介词 + 关系代词”引导的非限定性定语从句修饰 a conversion（rely on）。",
     "温度计与罗盘默默许诺的，是让主观印象转译为可变却可读的数字；正是这种转换，成了现代管理渐次倚赖的基础。"),
    ("[L3] 过去分词作后置定语 + that 定语从句 + since 原因状语从句 + until 时间状语从句",
     "Yet the minimum required to make a ferry seaworthy is rarely the maximum that taxpayers are prepared to fund in advance, since every precaution looks like waste until the night it averts a disaster.",
     "主干为 the minimum is rarely the maximum；required to make a ferry seaworthy 为过去分词短语作后置定语修饰 minimum（make + 宾语 + 宾补结构）；that taxpayers are prepared to fund 为限定性定语从句修饰 maximum；since 引导原因状语从句，其中 until the night 引导时间状语从句，the night 后省略关系副词 when/that 引导定语从句 it averts a disaster。",
     "然而让一艘渡船适航所需的最低投入，很少等于纳税人愿意预先拨付的最高额度；毕竟每一项预防措施，在它避免灾难的那个夜晚到来之前，看上去都像浪费。"),
    ("[L4] Seldom 置于句首的部分倒装 + 过去分词作后置定语 + for 并列原因分句",
     "Seldom does a pedestrian notice the tile underfoot or the hose coiled beside a municipal locker, for familiarity turns painstaking design into invisible background.",
     "否定副词 Seldom 置于句首，主句用部分倒装 does a pedestrian notice（正常语序为 a pedestrian seldom notices）；the tile underfoot 与 the hose coiled beside a municipal locker 为 or 连接的并列宾语，coiled... 为过去分词作后置定语修饰 hose；for 连接表补充说明原因的并列分句，turn A into B 为固定搭配。",
     "行人很少留意脚下的瓷砖，或市政储物柜旁盘卷的水管，因为一旦熟视无睹，再费心的设计也会退为看不见的背景。"),
    ("[L5] 并列 that 定语从句 + so... 表语提前倒装 + by which 介词型定语从句",
     "At the destination of a modest outing, even a motel knob can distinguish an establishment that respects its guests from one that merely processes them, so slight are the signals by which trust is judged.",
     "主干为 even a motel knob can distinguish A from B；that respects its guests 与 that merely processes them 为两个并列的限定性定语从句，分别修饰 an establishment 与 one；so slight are the signals 为表语提前引起的倒装（正常语序为 the signals are so slight）；by which trust is judged 为“介词 + 关系代词”引导的定语从句修饰 signals（judge by）。",
     "在一趟朴素短途旅行的目的地，哪怕汽车旅馆门上一枚旋钮，也足以把尊重客人的店家与只把客人当流程处理的店家区分开来；信任所凭的凭据，竟如此细微。"),
    ("[L6] Were...to 省略 if 的虚拟条件倒装 + whatever 宾语从句 + 过去完成时",
     "Were a liner or a tanker to lose its bearings, the revenue at stake would quickly exceed whatever its directors had dared to anticipate in their annual projections.",
     "Were a liner or a tanker to lose its bearings 为省略 if 的虚拟条件句倒装（= If a liner or a tanker were to lose...），表示对将来的假设，主句相应使用 would exceed；at stake 为介词短语作后置定语修饰 revenue；whatever its directors had dared to anticipate 为 whatever 引导的宾语从句，内含过去完成时；in their annual projections 作方式/范围状语。",
     "倘若一艘客轮或油轮迷失方位，所涉收入损失便会迅速超出董事们在年度预测中敢设想的限度。"),
    ("[L7] 被动语态 + yet 并列转折分句 + that 宾语从句 + 插入语 too",
     "The porcelain cup and the linen quilt are treated as private comforts, yet their later display in a gallery suggests that domestic standards, too, are democratic achievements.",
     "第一个分句主干为主语 + are treated as + 宾补（被动语态）；yet 连接并列转折分句，主干为 their later display suggests that...；that domestic standards are democratic achievements 为宾语从句，too 为插入语，意为“同样、也”；in a gallery 作后置定语修饰 display。",
     "瓷杯与亚麻被子被当作私人慰藉，可它们日后陈列于展馆，却提示我们：家常的尺度同样是一项民主的成就。"),
    ("[L8] It is not...but...that 强调句 + from doing 介词短语",
     "It is not the magnet on a refrigerator door but the quiet discipline of an appointment ledger that prevents a city's public life from dissolving into favour.",
     "It is...that... 为强调句型，强调并列主语 not the magnet... but the quiet discipline...，谓语 prevents 与强调部分保持主谓一致；on a refrigerator door 与 of an appointment ledger 均为介词短语作后置定语；prevent A from doing B 为固定搭配，from dissolving into favour 作补足说明。",
     "使一座城市的公共生活不致瓦解为人情偏袒的，不是冰箱门上的一块磁铁，而是一本预约登记簿所体现的静默纪律。"),
    ("[L9] 独立主格 + 过去分词作后置定语 + that 定语从句 + would 委婉推断",
     "A comprehensive exhibition of such implements would pronounce no verdict on progress, their surfaces worn smooth by hands that calculate nothing beyond the day's immediate task.",
     "主干为 A comprehensive exhibition would pronounce no verdict on progress，would 表示委婉推断；their surfaces worn smooth by hands... 为独立主格结构（名词 + 过去分词）作伴随状语，其逻辑主语 their surfaces 与主句主语不同；worn smooth 为“过去分词 + 形容词”构成的复合补足语；that calculate nothing... 为限定性定语从句修饰 hands；beyond the day's immediate task 作范围状语。",
     "把这类器具办成一场全面展览，也未必会对进步下什么断语；经年累月的手把它们的表面磨得光亮，而那些手盘算的，从来只是眼前当天的活计。"),
    ("[L10] 不定式作主语 + that 定语从句 + that 宾语从句 + 情态动词 may",
     "To anticipate the minimum of convenience that a democratic civilization owes its citizens is to admit that nowadays the grandest philosophy may lurk in a sponge or a strap.",
     "句首 To anticipate... 为不定式短语作主语，谓语为 is，表语为 to admit...；that a democratic civilization owes its citizens 为限定性定语从句修饰 the minimum of convenience（owe sb. sth. 双宾语结构）；that nowadays the grandest philosophy may lurk... 为 admit 后的宾语从句，nowadays 为时间状语，in a sponge or a strap 为介词短语作地点状语。",
     "要预估一个民主文明亏欠其公民的最低便利，就等于承认：如今最宏大的哲学，也许就藏在一块海绵或一条带子之中。"),
]

BASE = {"accompanying": "accompany"}
IN_SENTENCE = {}
for en, zh, note in ENTRIES:
    for item in note.split("；"):
        if "=" in item:
            k, v = item.split("=", 1)
            IN_SENTENCE[BASE.get(k.strip(), k.strip())] = v.strip()
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        IN_SENTENCE.setdefault(BASE.get(w, w), "见文中加粗处")

IPA = {
    "liner": "/ˈlaɪnə(r)/", "tanker": "/ˈtæŋkə(r)/", "gasoline": "/ˈɡæsəliːn/",
    "oar": "/ɔː(r)/", "paddle": "/ˈpædl/", "excursion": "/ɪkˈskɜːʃn/",
    "outing": "/ˈaʊtɪŋ/", "motel": "/məʊˈtel/", "compass": "/ˈkʌmpəs/",
    "pedestrian": "/pəˈdestriən/", "ferry": "/ˈferi/", "pickup": "/ˈpɪkʌp/",
    "tub": "/tʌb/", "bucket": "/ˈbʌkɪt/", "porcelain": "/ˈpɔːslɪn/",
    "oven": "/ˈʌvn/", "blade": "/bleɪd/", "axe": "/æks/",
    "brace": "/breɪs/", "thermometer": "/θəˈmɒmɪtə(r)/", "broom": "/bruːm/",
    "cord": "/kɔːd/", "linen": "/ˈlɪnɪn/", "quilt": "/kwɪlt/",
    "mat": "/mæt/", "locker": "/ˈlɒkə(r)/", "napkin": "/ˈnæpkɪn/",
    "sponge": "/spʌndʒ/", "razor": "/ˈreɪzə(r)/", "strap": "/stræp/",
    "zip": "/zɪp/", "spade": "/speɪd/", "hinge": "/hɪndʒ/",
    "hose": "/həʊz/", "rack": "/ræk/", "knob": "/nɒb/",
    "magnet": "/ˈmæɡnət/", "tile": "/taɪl/", "rod": "/rɒd/",
    "sack": "/sæk/",
    "subsequent": "/ˈsʌbsɪkwənt/", "intellectual": "/ˌɪntəˈlektʃuəl/",
    "variable": "/ˈveəriəbl/", "virtual": "/ˈvɜːtʃuəl/", "temperature": "/ˈtemprətʃə(r)/",
    "avenue": "/ˈævənjuː/", "nowadays": "/ˈnaʊədeɪz/", "revenue": "/ˈrevənjuː/",
    "stationery": "/ˈsteɪʃənri/", "subjective": "/səbˈdʒektɪv/", "destination": "/ˌdestɪˈneɪʃn/",
    "precaution": "/prɪˈkɔːʃn/", "appointment": "/əˈpɔɪntmənt/", "symphony": "/ˈsɪmfəni/",
    "association": "/əˌsəʊsiˈeɪʃn/", "accompany": "/əˈkʌmpəni/", "certificate": "/səˈtɪfɪkət/",
    "pronounce": "/prəˈnaʊns/", "ambulance": "/ˈæmbjələns/", "comprehensive": "/ˌkɒmprɪˈhensɪv/",
    "integrity": "/ɪnˈteɡrəti/", "civilization": "/ˌsɪvɪlaɪˈzeɪʃn/", "convenience": "/kənˈviːniəns/",
    "agriculture": "/ˈæɡrɪkʌltʃə(r)/", "immediate": "/ɪˈmiːdiət/", "correspond": "/ˌkɒrəˈspɒnd/",
    "accomplish": "/əˈkʌmplɪʃ/", "enterprise": "/ˈentəpraɪz/", "distinguish": "/dɪˈstɪŋɡwɪʃ/",
    "administration": "/ədˌmɪnɪˈstreɪʃn/", "corporation": "/ˌkɔːpəˈreɪʃn/",
    "discipline": "/ˈdɪsəplɪn/", "pessimistic": "/ˌpesɪˈmɪstɪk/",
    "anticipate": "/ænˈtɪsɪpeɪt/", "philosophy": "/fəˈlɒsəfi/", "democratic": "/ˌdeməˈkrætɪk/",
    "calculate": "/ˈkælkjuleɪt/", "exhibition": "/ˌeksɪˈbɪʃn/",
    "minimum": "/ˈmɪnɪməm/", "maximum": "/ˈmæksɪməm/",
}

EXAMPLE = {
    "liner": "The liner sailed from Southampton at dawn.",
    "tanker": "A tanker was repaired in the harbour.",
    "gasoline": "The price of gasoline rose sharply last month.",
    "oar": "He pulled gently on the oar.",
    "paddle": "They paddle across the lake every summer.",
    "excursion": "The class made a short excursion to the museum.",
    "outing": "The family planned an outing to the coast.",
    "motel": "We stopped at a small motel beside the highway.",
    "compass": "A compass is useless near a magnetic field.",
    "pedestrian": "The pedestrian waited at the crossing.",
    "ferry": "The ferry connects the island with the mainland.",
    "pickup": "She drove a small pickup to the farm.",
    "tub": "A wooden tub stood in the corner of the yard.",
    "bucket": "He carried a bucket of water upstairs.",
    "porcelain": "The porcelain bowl was made in Jingdezhen.",
    "oven": "Bread is baking in the oven.",
    "blade": "The blade of the knife needed sharpening.",
    "axe": "He split the log with a single blow of the axe.",
    "brace": "The wall was held by a metal brace.",
    "thermometer": "The thermometer read five degrees below zero.",
    "broom": "A broom leant against the kitchen door.",
    "cord": "The lamp cord was hidden behind the desk.",
    "linen": "She folded the clean linen into the cupboard.",
    "quilt": "The child pulled the quilt up to his chin.",
    "mat": "Visitors wipe their shoes on the mat.",
    "locker": "He left his coat in a station locker.",
    "napkin": "A clean napkin lay beside each plate.",
    "sponge": "A damp sponge will remove the marks.",
    "razor": "He bought a new razor before the trip.",
    "strap": "The strap on the bag began to fray.",
    "zip": "She pulled the zip of her jacket upwards.",
    "spade": "He dug the garden with an old spade.",
    "hinge": "The gate hinge needed a drop of oil.",
    "hose": "The gardener uncoiled the hose.",
    "rack": "A rack of spoons hung above the stove.",
    "knob": "Turn the knob to adjust the heat.",
    "magnet": "A magnet attracts iron filings.",
    "tile": "The bathroom tile was replaced last week.",
    "rod": "A curtain rod spanned the window.",
    "sack": "The flour was stored in a cloth sack.",
    "subsequent": "Subsequent studies confirmed the finding.",
    "intellectual": "The debate was strictly intellectual.",
    "variable": "Weather is the chief variable in the plan.",
    "virtual": "The team held a virtual meeting.",
    "temperature": "The temperature dropped overnight.",
    "avenue": "Education is a promising avenue for reform.",
    "nowadays": "Nowadays most tickets are bought online.",
    "revenue": "Tax revenue fell during the recession.",
    "stationery": "The office ordered pens and other stationery.",
    "subjective": "Judgements of taste are partly subjective.",
    "destination": "The train reached its destination on time.",
    "precaution": "Locking the door is a simple precaution.",
    "appointment": "She cancelled her appointment with the dentist.",
    "symphony": "The symphony ended with a quiet movement.",
    "association": "The association published an annual report.",
    "accompany": "Heavy rain accompanied the cold front.",
    "certificate": "He received a certificate of completion.",
    "pronounce": "The judge will pronounce the verdict tomorrow.",
    "ambulance": "An ambulance arrived within six minutes.",
    "comprehensive": "The report offers a comprehensive review.",
    "integrity": "The archival record retains its integrity.",
    "civilization": "Writing marked a turning point in civilization.",
    "convenience": "The new line offers convenience to commuters.",
    "agriculture": "Irrigation transformed local agriculture.",
    "immediate": "The minister faced an immediate dilemma.",
    "correspond": "The two accounts do not quite correspond.",
    "accomplish": "Little can be accomplished without trust.",
    "enterprise": "The enterprise expanded into three regions.",
    "distinguish": "Can you distinguish the two shades of blue?",
    "administration": "The administration announced a new rule.",
    "corporation": "The corporation employs thousands of staff.",
    "discipline": "Learning a language requires daily discipline.",
    "pessimistic": "Analysts remain pessimistic about the outlook.",
    "anticipate": "We anticipate a modest recovery next year.",
    "philosophy": "His philosophy of education is remarkably plain.",
    "democratic": "The union holds democratic elections each year.",
    "calculate": "Engineers calculated the load with care.",
    "exhibition": "The exhibition attracted record visitors.",
    "minimum": "The plan meets the minimum safety standard.",
    "maximum": "The tank holds a maximum of fifty litres.",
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
            k = part.split("=", 1)[0].strip()
            bold_words.add(BASE.get(k, k))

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
    f'    <div class="breakdown"><h3>{title}</h3>\n'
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
    "PREV_LINK": '<a href="2026-12-24.html">上一期（第 16 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2020 英语（一）Text 4 ----------------
# 原文与答案经考研帮（跨考版）、环球网校、新东方网三方核对：36C 37A 38B 39C 40B
YEAR = "2020"
QTYPE = "细节题 ×2 / 推理题 ×2 / 主旨大意题"
SOURCE = "2020 考研英语（一）Text 4 · 第 36–40 题"
TITLE = "法国数字服务税：单边征税与全球税制僵局"
PARAS = [
    ("Last Thursday, the French Senate passed a digital services tax, which would impose an entirely new tax on large multinationals that provide digital services to consumers or users in France. Digital services include everything from providing a platform for selling goods and services online to targeting advertising based on user data, and the tax applies to gross revenue from such services. Many French politicians and media outlets have referred to this as a \"GAFA tax,\" meaning that it is designed to apply primarily to companies such as Google, Apple, Facebook and Amazon — in other words, multinational tech companies based in the United States.",
     "上周四，法国参议院通过了一项数字服务税，将对在法国向消费者或用户提供数字服务的大型跨国公司征收一项全新税种。数字服务涵盖从提供线上商品与服务交易平台，到依据用户数据定向投放广告的方方面面，且该税以此类服务总收入为计税依据。许多法国政界人士与媒体把它称为“GAFA 税”，意即主要针对谷歌、苹果、脸书和亚马逊一类公司——换言之，总部位于美国的跨国科技公司。"),
    ("The digital services tax now awaits the signature of President Emmanuel Macron, who has expressed support for the measure, and it could go into effect within the next few weeks. But it has already sparked significant controversy, with the United States trade representative opening an investigation into whether the tax discriminates against American companies, which in turn could lead to trade sanctions against France.",
     "这项数字服务税目前正待总统马克龙签署，他已表态支持，法案可能在未来数周内生效。但它已引发重大争议：美国贸易代表启动调查，核查该税是否歧视美国企业，而这反过来可能导致针对法国的贸易制裁。"),
    ("The French tax is not just a unilateral move by one country in need of revenue. Instead, the digital services tax is part of a much larger trend, with countries over the past few years proposing or putting in place an alphabet soup of new international tax provisions. These have included Britain's DPT (diverted profits tax), Australia's MAAL (multinational anti-avoidance law), and India's SEP (significant economic presence) test, to name but a few. At the same time, the European Union, Spain, Britain and several other countries have all seriously contemplated digital services taxes.",
     "法国的税收并非一个急需收入的国家单方面的举动。相反，数字服务税属于一股更宏大的趋势：过去几年间，各国纷繁提出或实施了新的国际税收条款，如英国的 DPT（转移利润税）、澳大利亚的 MAAL（跨国反避税法）、印度的 SEP（显著经济存在）测试，不一而足。与此同时，欧盟、西班牙、英国及若干其他国家也都在认真考虑开征数字服务税。"),
    ("These unilateral developments differ in their specifics, but they are all designed to tax multinationals on income and revenue that countries believe they should have a right to tax, even if international tax rules do not grant them that right. In other words, they all share a view that the international tax system has failed to keep up with the current economy.",
     "这些单边举措在细节上各有不同，但共同目标都是对跨国公司的所得与收入征税——各国认为自己本有权对这部分收益征税，即便现行国际税收规则并未赋予其此项权利。换言之，它们都持同一看法：国际税收体系已未能跟上当前经济的步伐。"),
    ("In response to these many unilateral measures, the Organization for Economic Cooperation and Development (OECD) is currently working with 131 countries to reach a consensus by the end of 2020 on an international solution. Both France and the United States are involved in the organization's work, but France's digital services tax and the American response raise questions about what the future holds for the international tax system.",
     "为应对诸多单边措施，经济合作与发展组织（OECD）正与 131 个国家合作，力争在 2020 年底前就国际解决方案达成共识。法国与美国都参与了经合组织的工作，但法国开征数字服务税以及美方的回应，令国际税收体系的前景平添疑问。"),
    ("France's planned tax is a clear warning: Unless a broad consensus can be reached on reforming the international tax system, other nations are likely to follow suit, and American companies will face a cascade of different taxes from dozens of nations that will prove burdensome and costly.",
     "法国拟议中的税收是一个明确警示：除非就改革国际税收体系达成广泛共识，否则其他国家很可能纷起效仿，美国企业将面临数十个国家接踵而至、名目各异的税负，既繁琐又代价高昂。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (36, "细节题", "The French Senate has passed a bill to ____.",
     ["regulate digital services platforms.",
      "protect French companies' interests.",
      "impose a levy on tech multinationals.",
      "curb the influence of advertising."], "C",
     "定位首段首句 “passed a digital services tax, which would impose an entirely new tax on large multinationals that provide digital services...”，以及段末 “GAFA tax” 明确指出对象为 Google、Apple、Facebook、Amazon 等美国科技跨国公司。C 项 impose a levy on tech multinationals 中 levy 是 tax 的同义替换，tech multinationals 概括 large multinationals that provide digital services，属精准同义改写。",
     "A 项“监管数字服务平台”偷换动作，法案是征税而非监管；B 项“保护法国公司利益”与 “designed to apply primarily to... tech companies based in the United States” 方向相反；D 项“遏制广告影响”只截取 targeting advertising 这一服务类别，误作立法目的。"),
    (37, "推理题", "It can be learned from Paragraph 2 that the digital services tax ____.",
     ["may trigger countermeasures against France.",
      "is apt to arouse criticism at home and abroad.",
      "aims to ease international trade tensions.",
      "will prompt the tech giants to quit France."], "A",
     "定位第二段末 “with the United States trade representative opening an investigation into whether the tax discriminates against American companies, which in turn could lead to trade sanctions against France”。调查与贸易制裁即针对法国的反制措施，A 项 trigger 对应 could lead to，countermeasures 对应 investigation / trade sanctions，may 对应 could，推断有据。",
     "B 项“易引发国内外批评”无中生有，段中只提到马克龙支持与美方调查，并未说法国国内批评；C 项“旨在缓和国际贸易紧张”与引发调查、制裁的方向完全相反；D 项“将迫使科技巨头退出法国”属过度推断，原文只谈调查与制裁，未提企业撤离。"),
    (38, "细节题", "The countries adopting the unilateral measures share the opinion that ____.",
     ["redistribution of tech giants' revenue must be ensured.",
      "the current international tax system needs upgrading.",
      "tech multinationals' monopoly should be prevented.",
      "all countries ought to enjoy equal taxing rights."], "B",
     "定位第四段末 “they all share a view that the international tax system has failed to keep up with the current economy”。题干 share the opinion 与原句 share a view 完全对应，“未能跟上当前经济”即需要改革升级，B 项 the current international tax system needs upgrading 为反义同义替换。",
     "A 项“必须确保科技巨头收入再分配”偷换概念，各国要的是征税权而非再分配；C 项“应阻止科技公司垄断”未提及垄断问题；D 项“各国应享有平等征税权”偷换为权利平等诉求，原文强调现行规则未授予相应权利、各国自行主张，并非主张各国征税权一律平等。"),
    (39, "细节题", "It can be learned from Para 5 that the OECD's current work ____.",
     ["is being resisted by US companies.",
      "needs to be readjusted immediately.",
      "is faced with uncertain prospects.",
      "needs to involve more countries."], "C",
     "定位第五段末 “but France's digital services tax and the American response raise questions about what the future holds for the international tax system”。but 之后为语义重心，raise questions about what the future holds 直指前景未卜，C 项 uncertain prospects 对应 raise questions / future，is faced with 概括该处境。",
     "A 项“遭到美国公司抵制”张冠李戴，原文是法国税收与美方回应给谈判蒙上阴影，并非企业抵制 OECD；B 项“需立即重新调整”无中生有，原文未提出调整要求；D 项“需吸纳更多国家”与 “working with 131 countries” 相悖，参与国已众多，问题在能否达成共识。"),
    (40, "主旨大意题", "Which of the following might be the best title for this text?",
     ["France Is Confronted with Trade Sanctions",
      "France leads the charge on Digital Tax",
      "France Says \"NO\" to Tech Multinationals",
      "France Demands a Role in the Digital Economy"], "B",
     "全文以法国参议院通过数字服务税开篇（第一、二段），继而指出这并非孤立之举而是一股各国单边征税的更大趋势（第三、四段），再以 OECD 协调与法国这一“明确警示”收束（第五、六段）。法国是这场数字税变革的发起者与引线，B 项 France leads the charge on Digital Tax 既含贯穿全文的核心词 digital tax，又准确概括了法国的引领角色。",
     "A 项“法国面临贸易制裁”只对应第二段一处可能后果，以偏概全且把可能性说成既定事实；C 项“法国对科技跨国公司说不”偏离主旨，文章讨论的是税收规则冲突而非排斥企业，且感情色彩过重；D 项“法国要求在经济中扮演角色”偷换议题，法国诉求并非在数字经济中争席位，而是对跨国数字收入行使征税权。"),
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
    ("digital services tax", "n.", "数字服务税", "France passed a digital services tax."),
    ("multinational", "n./adj.", "跨国公司；跨国的", "The tax targets large multinationals."),
    ("gross revenue", "n.", "总收入（未扣成本）", "The levy applies to gross revenue."),
    ("targeted advertising", "n.", "定向广告", "Targeting advertising relies on user data."),
    ("media outlet", "n.", "媒体机构", "Media outlets called it a GAFA tax."),
    ("await one's signature", "phr.", "待某人签署", "The bill awaits the president's signature."),
    ("go into effect", "phr.", "生效，实施", "The measure could go into effect soon."),
    ("spark controversy", "v.", "引发争议", "The decision sparked significant controversy."),
    ("discriminate against", "v.", "歧视，区别对待", "Critics say the tax discriminates against US firms."),
    ("trade sanctions", "n.", "贸易制裁", "The dispute could lead to trade sanctions."),
    ("unilateral", "adj.", "单方面的", "It is not merely a unilateral move."),
    ("an alphabet soup of", "phr.", "名目繁杂的一堆（缩写词）", "An alphabet soup of new tax rules appeared."),
    ("to name but a few", "phr.", "仅举几例", "Britain, Australia and India, to name but a few."),
    ("contemplate", "vt.", "仔细考虑，思量", "Several states contemplated digital taxes."),
    ("specifics", "n.", "具体细节", "The measures differ in their specifics."),
    ("grant sb. a right", "phr.", "授予某人权利", "Existing rules do not grant them that right."),
    ("keep up with", "phr.", "跟上（变化）", "The tax system has failed to keep up with the economy."),
    ("reach a consensus", "phr.", "达成共识", "OECD aims to reach a consensus by 2020."),
    ("follow suit", "phr.", "效仿，跟着做", "Other nations are likely to follow suit."),
    ("a cascade of", "phr.", "接连不断的一连串", "Firms may face a cascade of different taxes."),
    ("burdensome", "adj.", "负担沉重的", "Multiple levies would prove burdensome."),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 1 段", "Digital services include everything from providing a platform for selling goods and services online to targeting advertising based on user data, and the tax applies to gross revenue from such services.",
     "主干为 and 连接的两个并列分句：Digital services include everything 与 the tax applies to gross revenue；from providing... to targeting... 为介词短语作 everything 的同位说明，两个动名词并列；based on user data 为过去分词短语作后置定语修饰 advertising；from such services 作 gross revenue 的后置定语。"),
    ("第 2 段", "But it has already sparked significant controversy, with the United States trade representative opening an investigation into whether the tax discriminates against American companies, which in turn could lead to trade sanctions against France.",
     "主干为 it has already sparked significant controversy；with + 宾语 + 现在分词（with the United States trade representative opening...）为 with 复合结构作伴随/结果状语；whether the tax discriminates against American companies 为介词 into 的宾语从句；which in turn could lead to... 为非限定性定语从句，which 指代前面整件事（启动调查）。"),
    ("第 4 段", "These unilateral developments differ in their specifics, but they are all designed to tax multinationals on income and revenue that countries believe they should have a right to tax, even if international tax rules do not grant them that right.",
     "but 连接两个并列分句；第二个分句主干为 they are all designed to tax multinationals on income and revenue；that countries believe (that) they should have a right to tax 为定语从句修饰 income and revenue，其中 countries believe 后省略宾语从句引导词 that，they 指 countries；even if 引导让步状语从句。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-24.html">上一篇真题（2020 Text 3）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
