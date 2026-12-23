#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-23（第 15 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-23"
ISSUE = 15
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
assert ENTRY["date"] == DATE and ENTRY["issue"] == ISSUE
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Architecture of Civic Memory／公共记忆的建筑"
ENTRIES = [
    ("The way in which a town chooses to remember what it has lost reveals more about its <strong>temperament</strong> than any <strong>decree</strong> its <strong>government</strong> might issue, for a <strong>sober</strong> monument seldom lies as fluently as a speech.",
     "一座城镇选择如何铭记所失之物，比其政府可能颁布的任何法令更能显露它的性情，因为一座素净的纪念碑远不像一场演说那样善于编织谎言。",
     "temperament = n. 气质、性情；decree = n. 法令、政令；government = n. 政府；sober = adj. 冷静的、素净的"),
    ("On the <strong>outskirts</strong>, where a <strong>cathedral</strong> once overlooked an orchard, a cautious <strong>historian</strong> found a <strong>basement</strong> ledger, a plain record that no official survey had ever thought to exhibit, its margins annotated in a neat, almost apologetic hand.",
     "在市郊，一座大教堂曾俯瞰一片果园；一位谨慎的历史学家在地下室里发现了一本账册——一份从未被任何官方调查想到要展出的朴素记录，页边以工整而近乎抱歉的笔迹写着批注。",
     "outskirts = n. 市郊；cathedral = n. 大教堂；historian = n. 历史学家；basement = n. 地下室"),
    ("Not only did it list the <strong>casualty</strong> of a forgotten trench, but it also recorded the <strong>amiable</strong> labour of those who had come to cook and carry for the sick in a makeshift <strong>lodge</strong>.",
     "它不仅列出了某条被遗忘战壕中的伤亡人员，还记下了那些在临时小屋里为伤病者做饭、搬运物资的人们和蔼可亲的劳作。",
     "casualty = n. 伤亡人员；amiable = adj. 和蔼可亲的；lodge = n. 乡间小屋、门房"),
    ("Were the <strong>eminent</strong> architects of our own time to measure a city’s <strong>quality</strong> by its facades alone, they would mistake vanity for <strong>robust</strong> civic health.",
     "倘若我们这个时代杰出的建筑师仅凭外立面去衡量一座城市的品质，他们便会把虚荣误认作强健的公共生活。",
     "eminent = adj. 杰出的、著名的；quality = n. 品质、特质；robust = adj. 强健的、坚定的"),
    ("It is the <strong>absence</strong> of patient <strong>observation</strong>, rather than any savage rupture, that permits an arrogant rhetoric to <strong>mediate</strong> between power and memory in an age that rewards certainty over curiosity.",
     "正是耐心观察的缺席，而非任何猛烈的断裂，才让一种傲慢的辞令得以在这个推崇确定甚于好奇的时代，充当中介于权力与记忆之间。",
     "absence = n. 缺乏、不存在；observation = n. 观察；mediate = v. 调停、斡旋、中介"),
    ("The <strong>auditorium</strong> empty, the stairway dim, a <strong>shrewd</strong> <strong>judge</strong> rose, as it were, to ask what <strong>obligation</strong> the living owed to the dead.",
     "礼堂空荡，楼梯昏暗，一位精明的法官仿佛应声而起，要问生者对死者负有何种义务。",
     "auditorium = n. 礼堂、会堂；shrewd = adj. 精明的、敏锐的；judge = n. 法官；obligation = n. 义务、责任"),
    ("To <strong>imagine</strong> a <strong>benign</strong> past is a theoretical luxury, for <strong>imagination</strong> flatters where <strong>judgement</strong> ought to deduce a cause.",
     "想象一段和善宜人的过去，是理论上的奢侈品：在判断力本应推断缘由之处，想象力却只会阿谀奉承。",
     "imagine = v. 想象；benign = adj. 和善的、宜人的；imagination = n. 想象力；judgement = n. 判断力、评价"),
    ("A <strong>resolute</strong> community keeps its <strong>cemetery</strong> in repair, while a negligent one lets the <strong>enclosure</strong> decay when the annual rain comes, as though the weather and the weed were its only custodians.",
     "一个坚定的共同体修缮其墓地，而疏懒的共同体在每年雨季来临时却任由围场荒废，仿佛风雨与野草才是它唯一的看守。",
     "resolute = adj. 坚决的、坚定的；cemetery = n. 墓地、公墓；enclosure = n. 围场、圈占地"),
    ("What the <strong>courtyard</strong> teaches, if one lingers long enough on its stone bench, is that <strong>certainty</strong> is often the child of casual forgetting, not of patient inquiry.",
     "倘若有人在石凳上久坐，庭院所教给他的便是：确定性常常出自漫不经心的遗忘，而非耐心的追问。",
     "courtyard = n. 庭院、院子；certainty = n. 确实、确定性"),
    ("Only when we <strong>sit</strong> with such <strong>inherent</strong> contradictions, neither ruthless nor sarcastic, does the <strong>locality</strong> become a place we can honestly call our own.",
     "只有当我们与这些固有的矛盾安然相处，既不无情也不挖苦，这个地区才会成为一处我们可以坦然称为“自己家”的地方。",
     "sit = v. 坐（此处指静坐体察、安于）；inherent = adj. 内在的、固有的；locality = n. 地区、区域"),
]

BREAKDOWNS = [
    ("[L1] in which 定语从句 + what 名词性从句 + 省略关系词的定语从句 + 比较结构",
     "The way in which a town chooses to remember what it has lost reveals more about its temperament than any decree its government might issue.",
     "in which a town chooses to remember... 为介词 + 关系代词引导的定语从句修饰 way；what it has lost 为 what 引导的宾语从句，作 remember 的宾语；its government might issue 为省略关系代词 that/which 的定语从句修饰 decree；more...than... 构成比较结构；for 引导并列原因分句，as fluently as 为同级比较。",
     "一座城镇选择如何铭记所失之物，比其政府可能颁布的任何法令更能显露它的性情；因为素净的纪念碑远不像演说那样善于说谎。"),
    ("[L2] where 非限定性定语从句 + 同位语 + that 定语从句 + 不定式作宾语",
     "On the outskirts, where a cathedral once overlooked an orchard, a historian found a basement ledger, a plain record that no official survey had ever thought to exhibit.",
     "主干为 a historian found a basement ledger；where 引导非限定性定语从句补充 outskirts；a plain record 为 ledger 的同位语；that no official survey had ever thought to exhibit 为定语从句修饰 record；to exhibit 为 thought 的不定式宾语，关系代词 that 作 exhibit 的宾语。",
     "在市郊，一座大教堂曾俯瞰果园；一位谨慎的历史学家在地下室发现一本账册——一份从未被官方调查想到要展出的朴素记录。"),
    ("[L3] Not only 置于句首的部分倒装 + who 定语从句 + 不定式作目的状语",
     "Not only did it list the casualty of a forgotten trench, but it also recorded the amiable labour of those who had come to cook and carry for the sick.",
     "Not only 置于句首引起部分倒装（did it list），but it also recorded 为并列分句；of a forgotten trench 为介词短语作定语，forgotten 为过去分词作定语；who had come to cook and carry... 为定语从句修饰 those；to cook and carry 为不定式作目的状语；in a makeshift lodge 为地点状语。",
     "它不仅列出被遗忘战壕中的伤亡人员，也记下那些在临时小屋里为伤病者做饭、搬运物资者的和蔼劳作。"),
    ("[L4] Were...to 省略 if 的虚拟条件倒装 + 介词短语作状语 + mistake...for...",
     "Were the eminent architects of our own time to measure a city’s quality by its facades alone, they would mistake vanity for robust civic health.",
     "Were...to measure 为省略 if 的虚拟条件句倒装（与现在/将来事实相反），主句谓语用 would mistake；of our own time 为介词短语作后置定语修饰 architects；by its facades alone 为方式状语；mistake A for B 为固定搭配“把 A 误认为 B”。",
     "倘若当代杰出建筑师仅凭外立面衡量城市品质，便会错把虚荣当作强健的公共生活。"),
    ("[L5] It is...that... 强调句 + rather than 并列 + 不定式作宾补",
     "It is the absence of patient observation, rather than any savage rupture, that permits an arrogant rhetoric to mediate between power and memory.",
     "It is...that... 为强调句型，强调主语 the absence of patient observation；of patient observation 为介词短语作定语；rather than any savage rupture 为并列对比成分；permits A to do 为“允许 A 做某事”，to mediate 作宾语补足语；between A and B 为介词短语作状语。",
     "正是耐心观察的缺席，而非猛烈断裂，才使傲慢辞令得以在权力与记忆之间充当中介。"),
    ("[L6] 独立主格（名词 + 形容词）×2 + as it were 插入语 + what 宾语从句",
     "The auditorium empty, the stairway dim, a shrewd judge rose, as it were, to ask what obligation the living owed to the dead.",
     "The auditorium empty 与 The stairway dim 为两个独立主格结构作伴随状语；as it were 为插入语，意为“仿佛、可以说”；to ask 为不定式作目的状语；what obligation the living owed to the dead 为 what 引导的宾语从句，what 作 obligation 的定语；the living / the dead 为“the + 形容词”表示一类人。",
     "礼堂空荡、楼梯昏暗，一位精明的法官仿佛应声而起，追问生者对死者负有何种义务。"),
    ("[L7] 不定式作主语 + for 原因状语从句 + where 地点状语从句 + 并列名词化结构",
     "To imagine a benign past is a theoretical luxury, for imagination flatters where judgement ought to deduce a cause.",
     "To imagine a benign past 为不定式短语作主语；is a theoretical luxury 为系表结构；for 引导并列原因分句；where judgement ought to deduce a cause 为 where 引导的地点状语从句，引申为“在……之处”；imagination 与 judgement 形成对比。",
     "想象一段和善的过去是理论上的奢侈品：在判断力本应推断缘由之处，想象力只会讨好。"),
    ("[L8] while 对比并列 + as though 引导的虚拟方式状语从句 + 过去分词",
     "A resolute community keeps its cemetery in repair, while a negligent one lets the enclosure decay, as though the weather and the weed were its only custodians.",
     "while 连接两个对比并列分句；one 替代 community，避免重复；lets the enclosure decay 为 let + 宾语 + 动词原形作宾补；as though 引导方式状语从句，用 were 表示与现在事实相反的虚拟语气；in repair 为介词短语作补语。",
     "坚定的共同体修缮墓地，疏懒者却任围场荒废，仿佛风雨与野草才是它唯一的看守。"),
    ("[L9] What 主语从句 + if 条件状语从句 + that 表语从句 + 省略并列",
     "What the courtyard teaches, if one lingers long enough on its stone bench, is that certainty is often the child of casual forgetting, not of patient inquiry.",
     "What the courtyard teaches 为 what 引导的主语从句；if one lingers... 为插入主谓之间的条件状语从句；is 后为 that 引导的表语从句；the child of... 为隐喻性表语；not of patient inquiry 为与 of casual forgetting 并列的省略成分。",
     "若在石凳上久坐，庭院教给你的是：确定性往往出自漫不经心的遗忘，而非耐心的追问。"),
    ("[L10] Only when 置于句首的部分倒装 + neither...nor 并列结构 + 省略关系词的定语从句",
     "Only when we sit with such inherent contradictions, neither ruthless nor sarcastic, does the locality become a place we can honestly call our own.",
     "Only when 引导的时间状语从句置于句首，主句用部分倒装 does the locality become；neither ruthless nor sarcastic 为并列形容词短语作状语，说明主语态度；we can honestly call our own 为省略关系代词 that 的定语从句修饰 place；call + 宾语 + 宾补（our own）。",
     "只有当我们与这些固有矛盾安然相处，既不无情也不挖苦，这个地区才成为可以坦然称为“自己家”的地方。"),
]

BASE = {"sits": "sit"}
IN_SENTENCE = {}
for en, zh, note in ENTRIES:
    for item in note.split("；"):
        if "=" in item:
            k, v = item.split("=", 1)
            IN_SENTENCE[BASE.get(k.strip(), k.strip())] = v.strip()
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        IN_SENTENCE.setdefault(BASE.get(w, w), "见文中加粗处")

IPA = {
    "sober": "/ˈsəʊbə(r)/", "amiable": "/ˈeɪmiəbl/", "arrogant": "/ˈærəɡənt/",
    "benign": "/bɪˈnaɪn/", "eminent": "/ˈemɪnənt/", "notorious": "/nəʊˈtɔːriəs/",
    "reckless": "/ˈrekləs/", "resolute": "/ˈrezəluːt/", "robust": "/rəʊˈbʌst/",
    "ruthless": "/ˈruːθləs/", "sarcastic": "/sɑːˈkæstɪk/", "shrewd": "/ʃruːd/",
    "temperament": "/ˈtemprəmənt/", "vulgar": "/ˈvʌlɡə(r)/", "muscular": "/ˈmʌskjələ(r)/",
    "vanity": "/ˈvænəti/", "hut": "/hʌt/", "lodge": "/lɒdʒ/",
    "doorway": "/ˈdɔːweɪ/", "porch": "/pɔːtʃ/", "compartment": "/kəmˈpɑːtmənt/",
    "lavatory": "/ˈlævətri/", "courtyard": "/ˈkɔːtjɑːd/", "basement": "/ˈbeɪsmənt/",
    "cellar": "/ˈselə(r)/", "cathedral": "/kəˈθiːdrəl/", "deck": "/dek/",
    "pitch": "/pɪtʃ/", "vicinity": "/vɪˈsɪnəti/", "outskirts": "/ˈaʊtskɜːts/",
    "locality": "/ləʊˈkæləti/", "enclosure": "/ɪnˈkləʊʒə(r)/", "orchard": "/ˈɔːtʃəd/",
    "plantation": "/plɑːnˈteɪʃn/", "pasture": "/ˈpɑːstʃə(r)/", "trench": "/trentʃ/",
    "slope": "/sləʊp/", "cemetery": "/ˈsemətri/", "stairway": "/ˈsteəweɪ/",
    "auditorium": "/ˌɔːdɪˈtɔːriəm/",
    "insect": "/ˈɪnsekt/", "imagine": "/ɪˈmædʒɪn/", "imagination": "/ɪˌmædʒɪˈneɪʃn/",
    "historian": "/hɪˈstɔːriən/", "historical": "/hɪˈstɒrɪkl/", "inherent": "/ɪnˈhɪərənt/",
    "exhibit": "/ɪɡˈzɪbɪt/", "general": "/ˈdʒenrəl/", "government": "/ˈɡʌvənmənt/",
    "fashionable": "/ˈfæʃnəbl/", "decree": "/dɪˈkriː/", "elementary": "/ˌelɪˈmentri/",
    "situation": "/ˌsɪtʃuˈeɪʃn/", "absence": "/ˈæbsəns/", "deduct": "/dɪˈdʌkt/",
    "cater": "/ˈkeɪtə(r)/", "elaborate": "/ɪˈlæbərət/", "deduce": "/dɪˈdjuːs/",
    "meditation": "/ˌmedɪˈteɪʃn/", "captive": "/ˈkæptɪv/", "casualty": "/ˈkæʒuəlti/",
    "cause": "/kɔːz/", "cautious": "/ˈkɔːʃəs/", "mediate": "/ˈmiːdieɪt/",
    "sit": "/sɪt/", "situate": "/ˈsɪtʃueɪt/", "certainty": "/ˈsɜːtnti/",
    "casual": "/ˈkæʒuəl/", "scene": "/siːn/", "careful": "/ˈkeəfl/",
    "savage": "/ˈsævɪdʒ/", "observation": "/ˌɒbzəˈveɪʃn/", "quality": "/ˈkwɒləti/",
    "radiant": "/ˈreɪdiənt/", "judge": "/dʒʌdʒ/", "obligation": "/ˌɒblɪˈɡeɪʃn/",
    "identical": "/aɪˈdentɪkl/", "theoretical": "/ˌθɪəˈretɪkl/", "oblige": "/əˈblaɪdʒ/",
    "judgement": "/ˈdʒʌdʒmənt/",
}
EXAMPLE = {
    "sober": "The judge gave a sober assessment of the risk.",
    "amiable": "The amiable host made every guest feel at home.",
    "arrogant": "His arrogant tone alienated the committee.",
    "benign": "The tumour turned out to be benign.",
    "eminent": "An eminent physicist chaired the panel.",
    "notorious": "The street is notorious for its traffic jams.",
    "reckless": "Reckless lending triggered the crisis.",
    "resolute": "She remained resolute despite the pressure.",
    "robust": "The economy showed robust growth in spring.",
    "ruthless": "The competitor cut prices with ruthless efficiency.",
    "sarcastic": "He made a sarcastic remark about the delay.",
    "shrewd": "It was a shrewd investment in the long run.",
    "temperament": "A calm temperament helps in negotiations.",
    "vulgar": "They considered the advertisement vulgar.",
    "muscular": "The sculpture has a muscular, energetic form.",
    "vanity": "Vanity vanity may distort self-assessment.",
    "hut": "The fishermen repaired their wooden hut.",
    "lodge": "We rented a small lodge near the lake.",
    "doorway": "A child stood in the doorway watching us.",
    "porch": "They sat on the porch after dinner.",
    "compartment": "She put the papers in a separate compartment.",
    "lavatory": "The lavatory is at the end of the corridor.",
    "courtyard": "Children played quietly in the courtyard.",
    "basement": "The archive is stored in the basement.",
    "cellar": "They keep old wine in the cellar.",
    "cathedral": "The cathedral dominates the old town.",
    "deck": "Passengers gathered on the upper deck.",
    "pitch": "The band forgot to pitch the song correctly.",
    "vicinity": "There is no station in the immediate vicinity.",
    "outskirts": "The factory stands on the outskirts of town.",
    "locality": "Each locality has its own dialect.",
    "enclosure": "The enclosure protects the young trees.",
    "orchard": "The orchard yields apples every autumn.",
    "plantation": "The plantation once employed hundreds of workers.",
    "pasture": "Cattle grazed on the wide pasture.",
    "trench": "Workers dug a trench for the cables.",
    "slope": "The house stands on a gentle slope.",
    "cemetery": "The cemetery was restored last year.",
    "stairway": "A narrow stairway leads to the attic.",
    "auditorium": "The auditorium was filled with students.",
    "insect": "The insect hid beneath a fallen leaf.",
    "imagine": "Imagine living without a mobile phone.",
    "imagination": "The story shows remarkable imagination.",
    "historian": "The historian examined the ledger closely.",
    "historical": "The town is rich in historical buildings.",
    "inherent": "There is an inherent risk in any experiment.",
    "exhibit": "The museum will exhibit the old maps.",
    "general": "The general view is that the plan is workable.",
    "government": "The government announced a new policy.",
    "fashionable": "Cycling has become fashionable again.",
    "decree": "The king issued a decree in 1685.",
    "elementary": "This is an elementary mistake in logic.",
    "situation": "The situation improved after the talks.",
    "absence": "The absence of evidence troubled the jury.",
    "deduct": "They deducted the costs from his salary.",
    "cater": "The school caters for students with special needs.",
    "elaborate": "She gave an elaborate account of the trip.",
    "deduce": "We can deduce his motive from the letters.",
    "meditation": "A few minutes of meditation calms the mind.",
    "captive": "The captive bird was finally set free.",
    "casualty": "The report listed no casualties.",
    "cause": "Carelessness was the immediate cause of the fire.",
    "cautious": "Be cautious about unverified rumours.",
    "mediate": "A neutral teacher offered to mediate.",
    "sit": "Let us sit with the problem for a while.",
    "situate": "The college is situated on a hill.",
    "certainty": "There is little certainty about the outcome.",
    "casual": "He made a casual remark over coffee.",
    "scene": "The scene reminded her of childhood.",
    "careful": "A careful reading reveals the irony.",
    "savage": "The critic gave the play a savage review.",
    "observation": "Careful observation is the basis of science.",
    "quality": "The quality of the paper surprised the editor.",
    "radiant": "Her face was radiant with delight.",
    "judge": "The judge explained the verdict briefly.",
    "obligation": "We have an obligation to protect the archive.",
    "identical": "The two copies are virtually identical.",
    "theoretical": "The idea is theoretically possible but costly.",
    "oblige": "The contract obliges them to finish in May.",
    "judgement": "Time proved his judgement sound.",
}
EXAMPLE["vanity"] = "Vanity may distort a writer's self-assessment."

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
assert len(ENTRIES) == len(BREAKDOWNS) == 10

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
assert all(x["w"] in IPA and x["w"] in EXAMPLE for x in rest), "词汇卡缺少音标或例句"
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
    "PREV_LINK": '<a href="2026-12-15.html">上一期（第 13 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2020 英语（一）Text 2 ----------------
YEAR = "2020"
QTYPE = "细节题 ×3 / 态度题 / 推理题"
SOURCE = "2020 考研英语（一）Text 2 · 第 26–30 题"
TITLE = "科学出版的“印钞许可”：谁在为知识付费？"
PARAS = [
    ("Scientific publishing has long been a licence to print money. Scientists need journals in which to publish their research, so they will supply the articles without monetary reward. Other scientists perform the specialised work of peer review also for free, because it is a central element in the acquisition of status and the production of scientific knowledge.",
     "科学出版长期以来一直是一张印钞许可证。科学家需要期刊来发表研究成果，因此会无偿提供稿件；其他科学家承担同行评议这一专业工作也是无偿的，因为这是获取学术地位、生产科学知识的核心环节。"),
    ("With the content of papers secured for free, the publisher needs only find a market for its journal. Until this century, university libraries were not very price sensitive. Scientific publishers routinely report profit margins approaching 40% on their operations, at a time when the rest of the publishing industry is in an existential crisis.",
     "由于论文内容免费到手，出版商只需为期刊找到市场即可。直到本世纪，大学图书馆对价格都不太敏感。科学出版商通常报告其业务利润率接近 40%，而与此同时，出版业其他分支却正陷入生存危机。"),
    ("The Dutch giant Elsevier, which claims to publish 25% of the scientific papers produced in the world, made profits of more than £900m last year, while UK universities alone spent more than £210m in 2016 to enable researchers to access their own publicly funded research; both figures seem to rise unstoppably despite increasingly desperate efforts to change them.",
     "荷兰巨头爱思唯尔声称全球每四篇科学论文中就有一篇由其出版，去年利润超过 9 亿英镑；而仅英国大学在 2016 年就花费逾 2.1 亿英镑，好让研究人员能够读到自己由公共资金资助的研究成果。尽管各方越来越急切地试图改变这一局面，这两个数字似乎仍不可阻挡地攀升。"),
    ("The most drastic, and thoroughly illegal, reaction has been the emergence of Sci-Hub, a kind of global photocopier for scientific papers, set up in 2012, which now claims to offer access to every paywalled article published since 2015. The success of Sci-Hub, which relies on researchers passing on copies they have themselves legally accessed, shows the legal ecosystem has lost legitimacy among its users and must be transformed so that it works for all participants.",
     "最激烈、也完全非法的反应，是 Sci-Hub 的出现——它堪称一台全球科学论文复印机，2012 年建立，如今自称可提供 2015 年以来发表的每一篇付费墙论文。Sci-Hub 依靠研究者转发自己合法获取的副本而成功，这表明合法生态系统在用户心中已丧失正当性，必须加以改造，才能惠及所有参与者。"),
    ("In Britain the move towards open access publishing has been driven by funding bodies. In some ways it has been very successful. More than half of all British scientific research is now published under open access terms: either freely available from the moment of publication, or paywalled for a year or more so that the publishers can make a profit before being placed on general release.",
     "在英国，开放获取出版的运动由资助机构推动，在某种程度上颇为成功：如今逾半数英国科研成果按开放获取条款发表——要么自发表之初即可免费获取，要么设置一年或更久的付费墙，使出版商在面向公众全面开放前得以获利。"),
    ("Yet the new system has not worked out any cheaper for the universities. Publishers have responded to the demand that they make their product free to readers by charging their writers fees to cover the costs of preparing an article. These range from around £500 to $5,000. A report last year pointed out that the costs both of subscriptions and of these “article preparation costs” had been steadily rising at a rate above inflation. In some ways the scientific publishing model resembles the economy of the social internet: labour is provided free in exchange for the hope of status, while huge profits are made by a few big firms who run the market places. In both cases, we need a rebalancing of power.",
     "然而对大学而言，新制度并未更省钱。面对“向读者免费”的要求，出版商转而向作者收取文章准备费，从约 500 英镑到 5000 美元不等。去年的报告指出，订阅费与这类“文章准备费”均以高于通胀的速度持续上涨。在某种程度上，科学出版模式类似于社交互联网经济：人们免费提供劳动以换取对地位的追求，而经营交易平台的大公司却攫取巨额利润。两种情况都需要重新平衡权力。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (26, "细节题", "Scientific publishing is seen as “a licence to print money” partly because ______.",
     ["its funding has enjoyed a steady increase.",
      "its marketing strategy has been successful.",
      "its payment for peer review is reduced.",
      "its content acquisition costs nothing."], "D",
     "定位第一段：“supply the articles without monetary reward”（无偿供稿）与“perform the specialised work of peer review also for free”（同行评议亦无偿）。两段合起来说明出版商获取论文内容不付分文，故 D 项 “its content acquisition costs nothing” 是对 “without monetary reward / for free” 的概括同义替换；首段末的 acquisition 亦为原词复现。",
     "A 项“资金稳步增长”文中未提；B 项“营销策略成功”偷换为 “needs only find a market”（只需找市场），并非策略成功；C 项“减少同行评议报酬”与原文“本来就不付报酬”不符，不存在“减少”。"),
    (27, "细节题", "According to Paragraphs 2 and 3, scientific publishers Elsevier have ______.",
     ["thrived mainly on university libraries.",
      "gone through an existential crisis.",
      "revived the publishing industry.",
      "financed researchers generously."], "A",
     "定位第二、三段：“Until this century, university libraries were not very price sensitive” 与 Elsevier “made profits of more than £900m last year, while UK universities alone spent more than £210m in 2016”。由“图书馆价格不敏感 + 大学支出高达 2.1 亿英镑 + 出版商利润 9 亿英镑”可推出其兴旺主要依托大学图书馆，A 项 “thrived mainly on university libraries” 为同义归纳。",
     "B 项“经历生存危机”张冠李戴，原文说危机在 “the rest of the publishing industry”（出版业其他部分）；C 项“振兴出版业”无中生有；D 项“慷慨资助研究者”与原文相反，是大学付费供研究者访问，而非出版商出资。"),
    (28, "态度题", "How does the author feel about the success of Sci-Hub?",
     ["Relieved.", "Puzzled.", "Concerned.", "Encouraged."], "C",
     "定位第四段：“The most drastic, and thoroughly illegal, reaction”“shows the legal ecosystem has lost legitimacy among its users and must be transformed”。作者用 “thoroughly illegal”“lost legitimacy”“must be transformed” 描述 Sci-Hub 走红所暴露的制度危机，对其成功带来的失序表示担忧，故选 C（Concerned）。注意作者同情开放获取诉求，但不认可违法手段。",
     "A 项“欣慰”、D 项“受鼓舞”均为正向态度，与 “thoroughly illegal”“lost legitimacy” 的否定措辞相反；B 项“困惑”属态度题中通常不可选的迷惑类态度，且文中判断明确而非困惑。"),
    (29, "推理题", "It can be learned from Paragraphs 5 and 6 that open access terms ______.",
     ["allow publishers some room to make money.",
      "render publishing much easier for scientists.",
      "reduce the cost of publication substantially.",
      "free universities from financial burdens."], "A",
     "定位第五段末：“either freely available from the moment of publication, or paywalled for a year or more so that the publishers can make a profit before being placed on general release”；第六段又指出作者需付 “article preparation costs”。可见开放获取条款仍为出版商留出盈利空间，A 项 “allow publishers some room to make money” 为 “can make a profit” 的同义替换。",
     "B 项“让科学家发表容易得多”未提及；C 项“大幅降低成本”与第六段“订阅费与准备费均高于通胀上涨”直接矛盾；D 项“使大学摆脱财政负担”与首句 “has not worked out any cheaper for the universities” 相反。"),
    (30, "细节题", "Which of the following characterises the scientific publishing model?",
     ["Trial subscription is offered.",
      "Labour triumphs over status.",
      "Costs are well controlled.",
      "The few feed on the many."], "D",
     "定位末段：“labour is provided free in exchange for the hope of status, while huge profits are made by a few big firms who run the market places”。多数科研者无偿劳动，少数大公司攫取巨额利润，D 项 “The few feed on the many”（少数人以多数人为食）正是对这一分配格局的形象概括。",
     "A 项“提供试用订阅”无中生有；B 项“劳动战胜地位”与原文 “in exchange for the hope of status” 相反；C 项“成本得到良好控制”与“费用涨幅高于通胀”矛盾。"),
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
    ("licence to print money", "phr.", "印钞许可；轻松牟利的特权", "Scientific publishing has long been a licence to print money."),
    ("monetary reward", "n.", "金钱报酬", "The authors supply articles without monetary reward."),
    ("peer review", "n.", "同行评议", "Peer review is done free of charge."),
    ("acquisition", "n.", "获取；习得；收购", "Status is central to the acquisition of recognition."),
    ("price sensitive", "adj.", "对价格敏感的", "Libraries were not very price sensitive."),
    ("profit margin", "n.", "利润率", "Their profit margins approach 40%."),
    ("existential crisis", "n.", "生存危机", "The wider industry faces an existential crisis."),
    ("paywalled", "adj.", "设付费墙的", "Some articles remain paywalled for a year."),
    ("legitimacy", "n.", "合法性，正当性", "The system has lost legitimacy among users."),
    ("inflation", "n.", "通货膨胀", "Costs rose faster than inflation."),
    ("rebalancing of power", "n.", "权力再平衡", "The market needs a rebalancing of power."),
    ("general release", "n.", "全面公开发行", "Papers enter general release after one year."),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 4 段第 2 句", "The success of Sci-Hub, which relies on researchers passing on copies they have themselves legally accessed, shows the legal ecosystem has lost legitimacy among its users and must be transformed so that it works for all participants.",
     "主干为 The success of Sci-Hub shows (that) the legal ecosystem has lost legitimacy and must be transformed；which relies on... 为非限定性定语从句修饰 The success；researchers passing on copies 为动名词复合结构作 relies on 的宾语；they have themselves legally accessed 为省略关系词的定语从句修饰 copies；so that 引导目的状语从句。"),
    ("第 6 段末 2 句", "Labour is provided free in exchange for the hope of status, while huge profits are made by a few big firms who run the market places.",
     "while 连接两个对比并列分句；free 为形容词作主语补足语（labour is provided free）；in exchange for... 为介词短语作状语；who run the market places 为定语从句修饰 firms；被动语态 is provided / are made 突出劳动与利润的不对称分配。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-15.html">上一篇真题（2020 Text 1）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
