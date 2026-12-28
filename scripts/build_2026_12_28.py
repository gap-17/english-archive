#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-28（第 19 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-28"
ISSUE = 19
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
assert ENTRY["date"] == DATE and ENTRY["issue"] == ISSUE
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Quiet Politics of the Plate／餐桌背后不动声色的政策"

ENTRIES = [
    ("Food policy, a quiet instrument of state power, governs the <strong>flavour</strong> of everyday life, whose apparent modesty conceals a contested <strong>definition</strong> of <strong>nutrition</strong>, embedding assumptions about <strong>identity</strong> that no label states aloud and few regulators defend in public.",
     "食品政策是一件不动声色的国家权力工具，支配着日常生活的风味；它看似平易，却掩藏着一场关于营养界定的争论，并把有关身份的预设嵌入其中——任何标签都不会明说，也很少有监管者愿意在公开场合为之辩护。",
     "flavour = n. 风味、味道；definition = n. 定义、界定；nutrition = n. 营养；identity = n. 身份、特性"),
    ("What a <strong>crust</strong> of bread or a <strong>peanut</strong> quietly promises is that <strong>calcium</strong> and <strong>flesh</strong> can be measured, priced and corrected, a premise on which modern <strong>pharmacy</strong> relies.",
     "一片面包皮或一颗花生默默许诺的，是钙与肉都可以被计量、定价和校正；现代药物与保健体系正是依赖这一前提。",
     "crust = n. 面包皮；peanut = n. 花生；calcium = n. 钙；flesh = n. 肉；pharmacy = n. 药剂学、药房（此处指现代保健体系）"),
    ("Yet <strong>diabetes</strong> and <strong>fracture</strong>, long treated as private misfortunes rather than public signals, have climbed across the <strong>continent</strong> even where governments <strong>implement</strong> new rules with care and rank public health high on their agenda.",
     "然而，糖尿病与骨折长期被当作私人不幸而非公共信号，却仍在整个大陆攀升，即便各国政府已审慎实施新规，并将公共卫生置于议程要位。",
     "diabetes = n. 糖尿病；fracture = n. 骨折；continent = n. 洲、大陆；implement = vt. 实施、执行"),
    ("Rarely does a <strong>practitioner</strong> admit that a <strong>rash</strong> of dietary rules, however well intended, may <strong>generate</strong> more anxiety than clarity among households already short of time and money.",
     "医务工作者很少承认：一连串饮食规训，无论初衷多么良善，在本已缺钱少暇的家庭中催生的焦虑或许多于明晰。",
     "practitioner = n. 从业人员（此处指医务工作者）；rash = n. 大量、一连串（a rash of）；generate = vt. 引起、产生"),
    ("It is not a <strong>deficit</strong> of clinical evidence, but the <strong>duration</strong> of an <strong>instance</strong> of <strong>infectious</strong> <strong>quarantine</strong> that altered how citizens read official advice.",
     "改变公众如何解读官方建议的，并非临床证据的匮乏，而是一次传染性隔离持续的时间。",
     "deficit = n. 缺乏、不足；duration = n. 持续时间；instance = n. 事例、实例；infectious = adj. 传染性的；quarantine = n. 隔离期"),
    ("Were a <strong>syndrome</strong> of <strong>opposite</strong> complaints to be traced to a single supermarket aisle, a <strong>layoff</strong> of trust would follow within days, whatever the ministry later claimed.",
     "倘若一组彼此矛盾的症状被追溯到超市里的同一条货架，信任便会在数日之内骤然流失，无论主管部门日后如何辩解。",
     "syndrome = n. 综合征、典型表现；opposite = adj. 相反的；layoff = n. 裁员、解雇（a layoff of trust 喻指信任骤失）"),
    ("<strong>Meanwhile</strong>, households adapt in silence, their baskets shifting from <strong>poultry</strong> to <strong>pulse</strong> and from a <strong>spicy</strong> <strong>beverage</strong> to plain water, long before any committee pronounced a verdict.",
     "与此同时，各家各户默默调整：购物篮里禽肉换成了豆子，辛辣饮料换成了白水，远在任何委员会作出裁断之前。",
     "meanwhile = adv. 与此同时；poultry = n. 家禽、禽肉；pulse = n. 豆子；spicy = adj. 加香料的、辣的；beverage = n. 饮料"),
    ("There is <strong>literally</strong> no <strong>substance</strong> to the suspicion that such campaigns are designed merely to police the poor, for all the <strong>friction</strong> they provoke.",
     "说这类宣传运动意在管束穷人，实在毫无根据，尽管它们确实激起不少摩擦。",
     "literally = adv. 确实地、简直；substance = n. 实质、根据；friction = n. 摩擦、矛盾"),
    ("So sharply do prices and advice diverge that the <strong>gravity</strong> of the mismatch is felt in the kitchen rather than in the gallery of public debate.",
     "物价与建议背离得如此悬殊，以至于这种错位的严重性先被厨房感知，而非成为公共辩论廊上的议题。",
     "gravity = n. 严重性、分量"),
    ("To defend <strong>liberty</strong> in the kitchen is to admit that what citizens need is not another lecture but institutions capable of keeping their promises and of explaining their errors plainly.",
     "要捍卫厨房里的自由，就得承认：公民需要的不是又一番说教，而是既能兑现承诺、也能坦白解释失误的制度。",
     "liberty = n. 自由"),
]

BREAKDOWNS = [
    ("[L1] 同位语 + whose 非限定性定语从句 + that 限定性定语从句 + 现在分词作伴随状语",
     "Food policy, a quiet instrument of state power, governs the flavour of everyday life, whose apparent modesty conceals a contested definition of nutrition, embedding assumptions about identity that no label states aloud and few regulators defend in public.",
     "主干为 Food policy governs the flavour；a quiet instrument of state power 为插入的同位语，补充说明主语；whose apparent modesty conceals... 为 whose 引导的非限定性定语从句，修饰 the flavour；embedding assumptions... 为现在分词短语作伴随状语，其中 that no label states aloud and few regulators defend in public 为含并列谓语的限定性定语从句，修饰 assumptions。",
     "食品政策是一件不动声色的国家权力工具，支配着日常生活的风味；它看似平易，却掩藏着一场关于营养界定的争论，并把有关身份的预设嵌入其中——任何标签都不会明说，也很少有监管者愿意在公开场合为之辩护。"),
    ("[L2] What 主语从句 + that 表语从句 + 同位语 + on which 介词型非限定性定语从句",
     "What a crust of bread or a peanut quietly promises is that calcium and flesh can be measured, priced and corrected, a premise on which modern pharmacy relies.",
     "What a crust of bread or a peanut quietly promises 为 what 引导的主语从句；is 后 that calcium and flesh can be measured, priced and corrected 为表语从句，含三个并列过去分词构成的被动语态；a premise 为前面整句的同位语；on which modern pharmacy relies 为“介词 + 关系代词”引导的非限定性定语从句修饰 a premise（rely on）。",
     "一片面包皮或一颗花生默默许诺的，是钙与肉都可以被计量、定价和校正；现代药物与保健体系正是依赖这一前提。"),
    ("[L3] 过去分词短语作后置定语 + rather than 并列 + even where 让步状语从句",
     "Yet diabetes and fracture, long treated as private misfortunes rather than public signals, have climbed across the continent even where governments implement new rules with care and rank public health high on their agenda.",
     "主干为 diabetes and fracture have climbed across the continent；long treated as... rather than... 为过去分词短语作后置定语修饰主语，含 rather than 连接的并列宾补；even where 引导让步状语从句，其中 implement 与 rank 为并列谓语，with care 与 high on their agenda 分别作方式与宾补状语。",
     "然而，糖尿病与骨折长期被当作私人不幸而非公共信号，却仍在整个大陆攀升，即便各国政府已审慎实施新规，并将公共卫生置于议程要位。"),
    ("[L4] Rarely 置于句首的部分倒装 + however 让步插入语 + that 宾语从句 + 情态动词",
     "Rarely does a practitioner admit that a rash of dietary rules, however well intended, may generate more anxiety than clarity among households already short of time and money.",
     "否定副词 Rarely 置于句首，主句用部分倒装 does a practitioner admit（正常语序为 a practitioner rarely admits）；that 引导宾语从句；however well intended 为“however + 形容词”引导的让步插入语（= however well intended they are）；may generate 含情态动词，more...than... 为比较结构；among households... 作范围状语，short of time and money 为形容词短语作后置定语修饰 households。",
     "医务工作者很少承认：一连串饮食规训，无论初衷多么良善，在本已缺钱少暇的家庭中催生的焦虑或许多于明晰。"),
    ("[L5] It is not...but...that 强调句 + 名词性并列强调对象 + 介词短语作后置定语",
     "It is not a deficit of clinical evidence, but the duration of an instance of infectious quarantine that altered how citizens read official advice.",
     "It is...that... 为强调句型，强调由 not...but... 连接的并列主语，谓语 altered 与强调中心 the duration 保持主谓一致；of clinical evidence 与 of an instance of infectious quarantine 均为介词短语作后置定语；how citizens read official advice 为 altered 后的宾语从句。",
     "改变公众如何解读官方建议的，并非临床证据的匮乏，而是一次传染性隔离持续的时间。"),
    ("[L6] Were...to be traced 省略 if 的虚拟条件倒装（被动）+ 主句 would + whatever 让步状语从句",
     "Were a syndrome of opposite complaints to be traced to a single supermarket aisle, a layoff of trust would follow within days, whatever the ministry later claimed.",
     "Were a syndrome... to be traced... 为省略 if 的虚拟条件句倒装（= If a syndrome... were to be traced...），且条件从句为被动语态，表示对将来的假设；主句用 would follow；of opposite complaints 作后置定语修饰 a syndrome；whatever the ministry later claimed 为 whatever 引导的让步状语从句。",
     "倘若一组彼此矛盾的症状被追溯到超市里的同一条货架，信任便会在数日之内骤然流失，无论主管部门日后如何辩解。"),
    ("[L7] 独立主格（名词 + 现在分词）+ and 连接的并列介词短语 + before 时间状语从句",
     "Meanwhile, households adapt in silence, their baskets shifting from poultry to pulse and from a spicy beverage to plain water, long before any committee pronounced a verdict.",
     "主干为 households adapt in silence；their baskets shifting from... 为独立主格结构（名词 + 现在分词）作伴随状语，其逻辑主语 their baskets 与主句主语 households 不同；shifting 后接 and 连接的两个并列 from...to... 介词短语；long before any committee pronounced a verdict 为时间状语从句。",
     "与此同时，各家各户默默调整：购物篮里禽肉换成了豆子，辛辣饮料换成了白水，远在任何委员会作出裁断之前。"),
    ("[L8] there be 句型 + that 同位语从句 + for all 让步介词短语 + 省略关系词的定语从句",
     "There is literally no substance to the suspicion that such campaigns are designed merely to police the poor, for all the friction they provoke.",
     "主干为 There is no substance to the suspicion，literally 为插入的强调副词；that such campaigns are designed merely to police the poor 为同位语从句，说明 the suspicion 的内容；for all the friction they provoke 为让步介词短语，其中 they provoke 为省略关系代词 that/which 的限定性定语从句修饰 the friction。",
     "说这类宣传运动意在管束穷人，实在毫无根据，尽管它们确实激起不少摩擦。"),
    ("[L9] So...that 副词提前引起的部分倒装 + that 结果状语从句 + rather than 并列",
     "So sharply do prices and advice diverge that the gravity of the mismatch is felt in the kitchen rather than in the gallery of public debate.",
     "So sharply 置于句首，主句用部分倒装 do prices and advice diverge（正常语序为 prices and advice diverge so sharply）；that the gravity... is felt 为结果状语从句，含被动语态；in the kitchen rather than in the gallery of public debate 为 rather than 连接的并列地点状语。",
     "物价与建议背离得如此悬殊，以至于这种错位的严重性先被厨房感知，而非成为公共辩论廊上的议题。"),
    ("[L10] 不定式作主语 + 不定式作表语 + that 宾语从句内含 what 主语从句 + 形容词短语作后置定语",
     "To defend liberty in the kitchen is to admit that what citizens need is not another lecture but institutions capable of keeping their promises and of explaining their errors plainly.",
     "句首 To defend liberty in the kitchen 为不定式短语作主语，表语为 to admit...；that 引导宾语从句，其主语为 what citizens need（what 主语从句），谓语为 is，表语为 not...but... 并列结构；capable of keeping their promises and of explaining their errors plainly 为形容词短语作后置定语修饰 institutions，内含 and 连接的两个 of 介词短语。",
     "要捍卫厨房里的自由，就得承认：公民需要的不是又一番说教，而是既能兑现承诺、也能坦白解释失误的制度。"),
]

BASE = {}

def norm(w):
    w = w.strip(" ,.;:!?\"'()").lower()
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
    "carbohydrate": "/ˈkɑːbəʊhaɪdreɪt/", "crust": "/krʌst/", "peanut": "/ˈpiːnʌt/",
    "poultry": "/ˈpəʊltri/", "paste": "/peɪst/", "spicy": "/ˈspaɪsi/",
    "flavour": "/ˈfleɪvə(r)/", "beverage": "/ˈbevərɪdʒ/", "flesh": "/fleʃ/",
    "sip": "/sɪp/", "whisky": "/ˈwɪski/", "speciality": "/ˌspeʃiˈæləti/",
    "pulse": "/pʌls/", "bruise": "/bruːz/", "syndrome": "/ˈsɪndrəʊm/",
    "pneumonia": "/njuːˈməʊniə/", "fracture": "/ˈfræktʃə(r)/", "parasite": "/ˈpærəsaɪt/",
    "infectious": "/ɪnˈfekʃəs/", "contagious": "/kənˈteɪdʒəs/", "pharmacy": "/ˈfɑːməsi/",
    "bandage": "/ˈbændɪdʒ/", "rash": "/ræʃ/", "coronavirus": "/kəˈrəʊnəvaɪrəs/",
    "quarantine": "/ˈkwɒrəntiːn/", "calcium": "/ˈkælsiəm/", "diabetes": "/ˌdaɪəˈbiːtiːz/",
    "psychiatry": "/saɪˈkaɪətri/", "tumour": "/ˈtjuːmə(r)/", "handicap": "/ˈhændikæp/",
    "lame": "/leɪm/", "layoff": "/ˈleɪɒf/", "clergy": "/ˈklɜːdʒi/",
    "pope": "/pəʊp/", "missionary": "/ˈmɪʃənri/", "colonel": "/ˈkɜːnl/",
    "detective": "/dɪˈtektɪv/", "scout": "/skaʊt/", "magistrate": "/ˈmædʒɪstreɪt/",
    "practitioner": "/prækˈtɪʃənə(r)/",
    "continent": "/ˈkɒntɪnənt/", "geometry": "/dʒiˈɒmətri/", "deficit": "/ˈdefɪsɪt/",
    "definition": "/ˌdefɪˈnɪʃn/", "desperate": "/ˈdespərət/", "directory": "/dəˈrektəri/",
    "dictionary": "/ˈdɪkʃənri/", "dictation": "/dɪkˈteɪʃn/", "frequent": "/ˈfriːkwənt/",
    "duration": "/djuəˈreɪʃn/", "frontier": "/ˈfrʌntɪə(r)/", "fridge": "/frɪdʒ/",
    "generate": "/ˈdʒenəreɪt/", "friction": "/ˈfrɪkʃn/", "furniture": "/ˈfɜːnɪtʃə(r)/",
    "hammer": "/ˈhæmə(r)/", "gallery": "/ˈɡæləri/", "memorial": "/məˈmɔːriəl/",
    "gravity": "/ˈɡrævəti/", "handkerchief": "/ˈhæŋkətʃɪf/", "hurricane": "/ˈhʌrɪkən/",
    "hydrogen": "/ˈhaɪdrədʒən/", "identity": "/aɪˈdentəti/", "implement": "/ˈɪmplɪment/",
    "illegal": "/ɪˈliːɡl/", "impossible": "/ɪmˈpɒsəbl/", "independent": "/ˌɪndɪˈpendənt/",
    "international": "/ˌɪntəˈnæʃnəl/", "substance": "/ˈsʌbstəns/", "literary": "/ˈlɪtərəri/",
    "instance": "/ˈɪnstəns/", "liberty": "/ˈlɪbəti/", "literally": "/ˈlɪtərəli/",
    "marathon": "/ˈmærəθən/", "millimetre": "/ˈmɪlɪmiːtə(r)/", "meanwhile": "/ˈmiːnwaɪl/",
    "mosquito": "/məˈskiːtəʊ/", "roundabout": "/ˈraʊndəbaʊt/", "nutrition": "/njuˈtrɪʃn/",
    "opposite": "/ˈɒpəzɪt/",
}

EXAMPLE = {
    "carbohydrate": "Bread is a cheap source of carbohydrate.",
    "crust": "The crust of the loaf was crisp and dark.",
    "peanut": "She bought a small bag of peanut snacks.",
    "poultry": "The farm raises poultry for local markets.",
    "paste": "He spread a thin layer of tomato paste on the bread.",
    "spicy": "The soup was too spicy for the children.",
    "flavour": "The herb gives the dish a distinct flavour.",
    "beverage": "A hot beverage was served after the meeting.",
    "flesh": "The flesh of the fruit was firm and sweet.",
    "sip": "She took a slow sip of tea.",
    "whisky": "He poured a small glass of whisky.",
    "speciality": "Roast duck is the chef's speciality.",
    "pulse": "Lentils and other pulse crops are rich in protein.",
    "bruise": "A purple bruise appeared on his forearm.",
    "syndrome": "The doctor recognized the syndrome at once.",
    "pneumonia": "He was treated for pneumonia in hospital.",
    "fracture": "The X-ray showed a small fracture in the wrist.",
    "parasite": "The parasite lives inside the host's intestine.",
    "infectious": "The illness is highly infectious in crowded rooms.",
    "contagious": "Yawning can be surprisingly contagious.",
    "pharmacy": "The pharmacy closes at six in the evening.",
    "bandage": "The nurse wrapped a bandage around his ankle.",
    "rash": "A rash of complaints followed the fare rise.",
    "coronavirus": "The coronavirus changed how offices operated.",
    "quarantine": "The travellers spent two weeks in quarantine.",
    "calcium": "Milk is often recommended as a source of calcium.",
    "diabetes": "The clinic offers advice on managing diabetes.",
    "psychiatry": "She studied psychiatry before entering public health.",
    "tumour": "The scan revealed a small benign tumour.",
    "handicap": "Poor transport is a serious handicap to rural patients.",
    "lame": "The excuse sounded lame to the committee.",
    "layoff": "The factory announced a layoff of two hundred staff.",
    "clergy": "The clergy were invited to the civic ceremony.",
    "pope": "The pope addressed the crowd in the square.",
    "missionary": "The missionary worked in the region for decades.",
    "colonel": "The colonel gave the order to withdraw.",
    "detective": "The detective examined the records carefully.",
    "scout": "The scout reported the path ahead was clear.",
    "magistrate": "The magistrate fined the company for the breach.",
    "practitioner": "Every practitioner must keep accurate notes.",
    "continent": "The disease has spread across the continent.",
    "geometry": "The students revised geometry before the exam.",
    "deficit": "There is a deficit of trained nurses in rural areas.",
    "definition": "The dictionary gives a precise definition of the term.",
    "desperate": "The family became desperate after the layoff.",
    "directory": "The staff directory lists every department.",
    "dictionary": "She looked the word up in a dictionary.",
    "dictation": "The teacher gave the class a short dictation.",
    "frequent": "Frequent handwashing reduces infection rates.",
    "duration": "The duration of the treatment surprised the patient.",
    "frontier": "The frontier of medical research keeps shifting.",
    "fridge": "He left the milk in the fridge overnight.",
    "generate": "The new policy may generate unexpected costs.",
    "friction": "There was friction between the two departments.",
    "furniture": "The clinic bought new furniture for the waiting room.",
    "hammer": "The carpenter lifted a hammer from the bench.",
    "gallery": "The paintings were hung in a narrow gallery.",
    "memorial": "A memorial stood at the edge of the square.",
    "gravity": "The minister spoke of the gravity of the crisis.",
    "handkerchief": "He took a handkerchief from his coat pocket.",
    "hurricane": "The hurricane cut power to the coastal town.",
    "hydrogen": "Hydrogen is being tested as a clean fuel.",
    "identity": "The badge confirmed the visitor's identity.",
    "implement": "The council will implement the new rules in spring.",
    "illegal": "Selling the drug without a licence is illegal.",
    "impossible": "It is impossible to verify every claim at once.",
    "independent": "The panel remains independent of the ministry.",
    "international": "The study drew international attention.",
    "substance": "There is little substance in the rumour.",
    "literary": "Her literary essays appeared in a local magazine.",
    "instance": "This is a clear instance of policy failure.",
    "liberty": "The charter protects the liberty of every citizen.",
    "literally": "The hall was literally empty by midnight.",
    "marathon": "The negotiations turned into a marathon.",
    "millimetre": "The shell was only a millimetre thick.",
    "meanwhile": "Meanwhile, the shops began to raise their prices.",
    "mosquito": "A mosquito bite kept him awake all night.",
    "roundabout": "The bus took a roundabout route through the town.",
    "nutrition": "Good nutrition matters as much as clean water.",
    "opposite": "The two reports reached the opposite conclusion.",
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
    "PREV_LINK": '<a href="2026-12-27.html">上一期（第 18 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2021 英语（一）Text 2 ----------------
# 原文经英语真题网、懒笔记逐段核对；答案经新东方在线、长春新东方、高顿、懒笔记四方核对：26B 27D 28C 29C 30A
YEAR = "2021"
QTYPE = "细节题 / 例证题 / 主旨大意题"
SOURCE = "2021 考研英语（一）Text 2 · 第 26–30 题"
TITLE = "印尼有条件现金转移支付（CCT）与森林砍伐：扶贫与环保并非必然冲突"
PARAS = [
    ("Last year marked the third year in a row that Indonesia’s bleak rate of deforestation has slowed in pace. One reason for the turnaround may be the country’s antipoverty program.",
     "去年标志着印尼严峻的森林砍伐率连续第三年放缓。出现这一转变的一个原因，可能是该国的扶贫项目。"),
    ("In 2007, Indonesia started phasing in a program that gives money to its poorest residents under certain conditions, such as requiring people to keep kids in school or get regular medical care. Called conditional cash transfers or CCTs, these social assistance programs are designed to reduce inequality and break the cycle of poverty. They’re already used in dozens of countries worldwide. In Indonesia, the program has provided enough food and medicine to substantially reduce severe growth problems among children.",
     "2007 年，印尼开始逐步推行一项计划：在一定条件下向最贫困的居民发放现金，例如要求人们让孩子留在学校或定期接受医疗护理。这类社会援助项目被称为「有条件现金转移支付」（CCT），旨在减少不平等、打破贫困循环。全球已有数十个国家采用。在印尼，该项目提供了足够的食物与药品，大幅减少了儿童严重的发育问题。"),
    ("But CCT programs don’t generally consider effects on the environment. In fact, poverty alleviation and environmental protection are often viewed as conflicting goals, says Paul Ferraro, an economist at Johns Hopkins University.",
     "但 CCT 项目通常并不考虑对环境的影响。约翰斯·霍普金斯大学经济学家保罗·费拉罗说，事实上，扶贫与环境保护常被视为相互冲突的目标。"),
    ("That’s because economic growth can be correlated with environmental degradation, while protecting the environment is sometimes correlated with greater poverty. However, those correlations don’t prove cause and effect. The only previous study analyzing causality, based on an area in Mexico that had instituted CCTs, supported the traditional view. There, as people got more money, some of them may have more cleared land for cattle to raise for meat, Ferraro says.",
     "这是因为经济增长可能与环境退化相关，而保护环境有时又与更严重的贫困相关。然而，这些相关性并不能证明因果关系。此前唯一一项分析因果关系的研究，基于墨西哥一个已实施 CCT 的地区，支持了这种传统看法。费拉罗说，在那里，随着人们拿到更多的钱，其中一些人可能开垦了更多土地养牛产肉。"),
    ("Such programs do not have to negatively affect the environment, though. Ferraro wanted to see if Indonesia’s poverty-alleviation program was affecting deforestation. Indonesia has the third-largest area of tropical forest in the world and one of the highest deforestation rates.",
     "不过，这类项目未必一定对环境产生负面影响。费拉罗想弄清印尼的扶贫项目是否正在影响森林砍伐。印尼拥有世界第三大热带森林面积，同时也是森林砍伐率最高的国家之一。"),
    ("Ferraro analyzed satellite data showing annual forest loss from 2008 to 2012—including during Indonesia’s phase-in of the antipoverty program—in 7,468 forested villages across 15 provinces. “We see that the program is associated with a 30 percent reduction in deforestation,” Ferraro says.",
     "费拉罗分析了卫星数据，考察 2008 年至 2012 年间（包括印尼扶贫项目逐步推行期间）分布在 15 个省的 7,468 个林木覆盖村庄的年度森林损失。他说：「我们看到，该项目与森林砍伐减少 30% 相关。」"),
    ("That’s likely because the rural poor are using the money as makeshift insurance policies against inclement weather, Ferraro says. Typically, if rains are delayed, people may clear land to plant more rice to supplement their harvests. With the CCTs, individuals instead can use the money to supplement their harvests.",
     "费拉罗认为，这很可能是因为农村穷人把这笔钱当作应对恶劣天气的临时保险。通常，若雨季推迟，人们便可能开荒种更多水稻以补足收成；有了 CCT，个人反而可以直接用这笔钱来弥补收成不足。"),
    ("Whether this research translates elsewhere is anybody’s guess. Ferraro suggests the results may transfer to other parts of Asia, due to commonalities such as the importance of growing rice and market access. And regardless of transferability, the study shows that what’s good for people may also be good for the environment. Even if this program didn’t reduce poverty, Ferraro says, “the value of the avoided deforestation just for carbon dioxide emissions alone is more than the program costs.”",
     "这项研究能否推广到其他地方，谁也说不准。费拉罗认为，鉴于种植水稻的重要性和市场准入等共性，结果或许可以迁移到亚洲其他地区。且不论可迁移性如何，研究表明：对人有益的事，也可能对环境有益。费拉罗说，即便该项目没有减少贫困，「仅就避免森林砍伐带来的二氧化碳减排价值而言，就已超过项目本身的成本」。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (26, "细节题", "According to the first two paragraphs, CCT programs aim to ______.",
     ["facilitate health care reform.",
      "help poor families get better off.",
      "improve local education systems.",
      "lower deforestation rates."], "B",
     "定位第二段第二句 “Called conditional cash transfers or CCTs, these social assistance programs are designed to reduce inequality and break the cycle of poverty”。aim to 对应 are designed to；B 项 help poor families get better off（帮助贫困家庭改善生活）是对 reduce inequality and break the cycle of poverty 的同义概括。",
     "A 项「促进医疗改革」与 C 项「改善地方教育系统」均把原文中 get regular medical care 与 keep kids in school 这两个领取现金的附加条件偷换为项目目的；D 项「降低森林砍伐率」是后文研究意外的连带效果，并非 CCT 的设计目标，且不在前两段。"),
    (27, "例证题", "The study based on an area in Mexico is cited to show that ______.",
     ["cattle rearing has been a major means of livelihood for the poor",
      "CCT programs have helped preserve traditional lifestyles",
      "antipoverty efforts require the participation of local farmers",
      "economic growth tends to cause environmental degradation"], "D",
     "例证题须向前找论点。定位第四段首句 “That’s because economic growth can be correlated with environmental degradation, while protecting the environment is sometimes correlated with greater poverty”，随后「基于墨西哥地区的研究」以 supported the traditional view 佐证这一论点；D 项 economic growth tends to cause environmental degradation 为同义替换（can be correlated with → tends to cause）。",
     "A 项「养牛是穷人主要谋生手段」只截取例子内部细节且夸大程度（原文仅说 some of them may have more cleared land for cattle）；B 项利用 traditional view 中的 traditional 制造词形迷惑，preserve traditional lifestyles 无中生有；C 项「扶贫需当地农民参与」全文未提及。"),
    (28, "细节题", "In his study about Indonesia, Ferraro intends to find out ______.",
     ["its acceptance level of CCTs",
      "its annual rate of poverty alleviation",
      "the relation of CCTs to its forest loss",
      "the role of its forests in climate change"], "C",
     "定位第五段第二句 “Ferraro wanted to see if Indonesia’s poverty-alleviation program was affecting deforestation”。intends to find out 对应 wanted to see；CCTs 对应 poverty-alleviation program，forest loss 对应 deforestation，故 C 项为「CCT 与森林损失的关系」的准确改写。",
     "A 项「对 CCT 的接受程度」与 B 项「年均减贫率」均属无中生有，研究关心的是项目对毁林的影响；D 项「森林在气候变化中的作用」过度推断，climate change 一词并未出现，末段提及 carbon dioxide emissions 是价值评估而非研究目的。"),
    (29, "细节题", "According to Ferraro, the CCT program in Indonesia is most valuable in that ______.",
     ["it will benefit other Asian countries",
      "it will reduce regional inequality",
      "it can protect the environment",
      "it can boost grain production"], "C",
     "定位末段尾句 “Even if this program didn’t reduce poverty, he says, ‘the value of the avoided deforestation just for carbon dioxide emissions alone is more than the program costs.’” 排除减贫价值后仍强调避免毁林的碳减排价值超过成本，与前文 “what’s good for people may also be good for the environment” 呼应，故 C 项「能够保护环境」为其最有价值之处。",
     "A 项「将使其他亚洲国家受益」源自 may transfer，原文用 anybody’s guess 表明只是猜测，且属研究可迁移性而非项目价值；B 项把 reduce inequality 擅加 regional 且与本处评价角度不符；D 项与原文方向相反——没有 CCT 时人们才会开荒多种水稻，CCT 恰恰抑制了这一行为。"),
    (30, "主旨大意题", "What is the text centered on?",
     ["The effects of a program.",
      "The debates over a program.",
      "The process of a study.",
      "The transferability of a study."], "A",
     "全文以首段印尼毁林放缓引出 CCT 项目，第二至四段交代其扶贫宗旨与传统担忧（经济增长可能加剧毁林），第五至八段以费拉罗的卫星数据、机制解释与成本收益评估论证 CCT 反而减少毁林 30%。A 项 The effects of a program（一个项目的效果）完整覆盖主线。",
     "B 项「围绕项目的争论」无中生有，文中并未呈现正反双方对立辩论；C 项「一项研究的过程」以偏概全，前四段的项目背景与概念界定不属研究过程；D 项「研究的可迁移性」仅末段一句带过，且作者明言谁也说不准，不能充当全文中心。"),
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
    ("in a row", "phr.", "连续地", "Deforestation has slowed for three years in a row."),
    ("bleak", "adj.", "黯淡的，严峻的", "The report gave a bleak account of forest loss."),
    ("deforestation", "n.", "森林砍伐，毁林", "Deforestation slowed after the program began."),
    ("turnaround", "n.", "好转，转变", "The turnaround surprised many economists."),
    ("phase in", "phr.", "逐步推行，分阶段实施", "The scheme was phased in over five years."),
    ("conditional cash transfer", "n.", "有条件现金转移支付", "Conditional cash transfers require school attendance."),
    ("break the cycle of poverty", "phr.", "打破贫困循环", "Education can help break the cycle of poverty."),
    ("substantially", "adv.", "大幅地，实质上", "Child growth problems declined substantially."),
    ("poverty alleviation", "n.", "扶贫，减贫", "Poverty alleviation need not harm forests."),
    ("conflicting", "adj.", "相互冲突的", "The two goals are often seen as conflicting."),
    ("be correlated with", "phr.", "与…相关", "Growth can be correlated with degradation."),
    ("environmental degradation", "n.", "环境退化", "Environmental degradation followed the expansion."),
    ("prove cause and effect", "phr.", "证明因果关系", "Correlation alone does not prove cause and effect."),
    ("institute", "vt.", "设立，实施", "The district instituted a cash transfer scheme."),
    ("causality", "n.", "因果关系", "The earlier study analyzed causality."),
    ("third-largest", "adj.", "第三大的", "Indonesia has the third-largest tropical forest area."),
    ("satellite data", "n.", "卫星数据", "Satellite data showed annual forest loss."),
    ("be associated with", "phr.", "与…相关联", "The program is associated with a 30 percent reduction."),
    ("makeshift", "adj.", "临时的，权宜的", "The money served as a makeshift insurance policy."),
    ("inclement weather", "n.", "恶劣天气", "Delayed rains are a form of inclement weather."),
    ("supplement", "vt.", "补充，补足", "Families used cash to supplement their harvests."),
    ("anybody’s guess", "phr.", "谁也说不准", "Whether the results travel is anybody’s guess."),
    ("commonality", "n.", "共性，共同点", "Rice farming is a key commonality across the region."),
    ("market access", "n.", "市场准入，进入市场的条件", "Better market access encouraged stable farming."),
    ("regardless of", "phr.", "不论，尽管", "Regardless of cost, the scheme was extended."),
    ("avoided deforestation", "n.", "避免的森林砍伐", "Avoided deforestation brings carbon benefits."),
    ("carbon dioxide emissions", "n.", "二氧化碳排放", "Avoided emissions exceeded the program costs."),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 2 段", "In 2007, Indonesia started phasing in a program that gives money to its poorest residents under certain conditions, such as requiring people to keep kids in school or get regular medical care.",
     "主干为 Indonesia started phasing in a program；that gives money... 为限定性定语从句修饰 a program；under certain conditions 作条件状语；such as requiring... 为举例状语，其中 requiring 后接两个并列的动名词短语 keep kids in school 与 get regular medical care。"),
    ("第 4 段", "The only previous study analyzing causality, based on an area in Mexico that had instituted CCTs, supported the traditional view.",
     "主干为 The only previous study supported the traditional view；analyzing causality 为现在分词短语作后置定语修饰 study；based on an area in Mexico 为过去分词短语作后置定语，其中 that had instituted CCTs 为限定性定语从句修饰 an area（内含过去完成时）。"),
    ("第 6 段", "Ferraro analyzed satellite data showing annual forest loss from 2008 to 2012—including during Indonesia’s phase-in of the antipoverty program—in 7,468 forested villages across 15 provinces.",
     "主干为 Ferraro analyzed satellite data；showing annual forest loss... 为现在分词短语作后置定语修饰 data；破折号之间 including... 为插入的补充说明，解释时间范围涵盖项目逐步推行期；in 7,468 forested villages 与 across 15 provinces 为地点状语。"),
    ("第 8 段", "Even if this program didn’t reduce poverty, Ferraro says, “the value of the avoided deforestation just for carbon dioxide emissions alone is more than the program costs.”",
     "Even if 引导让步状语从句；Ferraro says 为插入语；主句主干为 the value is more than the program costs；of the avoided deforestation 为后置定语修饰 the value；just for carbon dioxide emissions alone 为介词短语作范围状语，alone 强调「仅此一项」。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-27.html">上一篇真题（2021 Text 1）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
