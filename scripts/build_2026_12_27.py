#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-27（第 18 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-27"
ISSUE = 18
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
assert ENTRY["date"] == DATE and ENTRY["issue"] == ISSUE
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Quiet Etiquette of Public Things／公共器物如何编排我们的举止"
ENTRIES = [
    ("A municipal <strong>bench</strong>, a modest piece of civic furniture in its own right, encodes assumptions whose plainness conceals a precise <strong>psychology</strong> of public space, communicating a verdict that no <strong>handbook</strong> states aloud.",
     "一张市政长椅，本身不过是一件朴素的公共家具，却编码着种种预设；其平淡外表下藏着一套关于公共空间的精密心理，传达着任何手册都不会明说的裁断。",
     "bench = n. 长椅；psychology = n. 心理、心理机制；handbook = n. 手册、指南"),
    ("What a <strong>trolley</strong> or a <strong>bin</strong> quietly promises is that conduct can be <strong>composed</strong> by an <strong>architect</strong> more cheaply than by command, a premise on which municipal programmes rely.",
     "一辆手推车或一只垃圾箱默默许诺的，是人的行为可以由建筑师编排，而非靠命令约束，且成本更低；市政项目正是依循这一前提行事。",
     "trolley = n. 手推车；bin = n. 垃圾箱、储物箱；compose = vt. 编排、构成（此处为被动 be composed by）；architect = n. 建筑师、设计者"),
    ("Yet the <strong>quantity</strong> of <strong>electronic</strong> notices required to keep a room civil is rarely the commitment that a weary <strong>commission</strong> funds in advance, since every <strong>banner</strong> looks like decoration until it averts a quarrel.",
     "然而，要让一间屋子里的举止保持得体，所需的电子告示数量，很少是疲于应付的委员会愿意预先拨付的投入；毕竟每一面横幅在它平息一场争执之前，看上去都只是装饰。",
     "quantity = n. 数量；electronic = adj. 电子的；commission = n. 委员会；banner = n. 横幅、标语"),
    ("Seldom does a commuter notice the <strong>velvet</strong> <strong>cushion</strong> in a waiting room or the plaster patched beside a <strong>stool</strong>, for familiarity turns the most painstaking element of care into invisible background.",
     "通勤者很少留意候车室里的天鹅绒坐垫，或凳子旁补过的灰泥，因为一旦熟视无睹，最费心的照拂也会退为看不见的背景。",
     "velvet = n. 天鹅绒；cushion = n. 垫子、坐垫；stool = n. 凳子"),
    ("At a civic meeting, even a <strong>microphone</strong> can distinguish a <strong>campaign</strong> that welcomes argument from one that merely <strong>apologizes</strong> for its own delays, so slight are the <strong>components</strong> by which trust is judged.",
     "在一场公民会议上，哪怕一只麦克风，也能把欢迎辩论的活动与只为自身延误连连致歉的活动区分开来；信任所凭的凭据，竟如此细微。",
     "microphone = n. 麦克风；campaign = n. 运动、活动；apologize = vi. 致歉、辩解（apologizes for 为…致歉）；component = n. 组成部分、要素（components 复数）"),
    ("Were a <strong>fuse</strong> to blow in a crowded hall, or a <strong>siren</strong> to fail when <strong>electricity</strong> faltered, the <strong>insurance</strong> at stake would quickly exceed whatever its directors had dared to anticipate.",
     "倘若拥挤大厅里的一枚保险丝烧断，或电力不稳时警报器失灵，所牵涉的保险赔付便会迅速超出董事们敢设想的限度。",
     "fuse = n. 保险丝；siren = n. 警报器、汽笛；electricity = n. 电力；insurance = n. 保险、保障"),
    ("The <strong>shutter</strong> and the <strong>bolt</strong> are treated as private safeguards, yet their eventual display in a gallery suggests that the <strong>constitution</strong> of civic trust, too, is a public achievement.",
     "卷帘与门闩被当作私人防护，可它们日后陈列于展馆，却提示我们：公共信任的构成同样是一项公共成就。",
     "shutter = n. 百叶窗、卷帘；bolt = n. 门闩、螺栓；constitution = n. 构成、章程（the constitution of civic trust 公共信任的构成）"),
    ("It is not the champagne poured at a public reception but the plain <strong>ink</strong> of a <strong>pamphlet</strong> that persuades a wary public to tolerate an unwelcome <strong>consequence</strong>.",
     "让心存戒备的公众愿意忍受一项不受欢迎的后果的，不是招待会上倒出的香槟，而是一册小册子朴素的印刷文字。",
     "ink = n. 墨水（plain ink 借指印刷文字）；pamphlet = n. 小册子；consequence = n. 后果"),
    ("A modest display of such implements would pronounce no verdict on progress, their <strong>pedals</strong> and reins worn smooth by hands that distinguish the <strong>wholesome</strong> from the merely <strong>edible</strong>.",
     "把这类器具办成一场朴素展览，也未必会对进步下什么断语；经年累月的手把踏板与缰绳磨得光亮，而那些手分辨的，是何者有益身心、何者不过果腹而已。",
     "pedal = n. 踏板（pedals 复数）；wholesome = adj. 有益身心的、健康的；edible = adj. 可食用的"),
    ("To <strong>advocate</strong> the <strong>possession</strong> of less spectacular public goods is to admit that civic life may be quietly reshaped by a <strong>typewriter</strong>, a rug, or a pebble.",
     "主张拥有不那么耀眼的公共物品，就等于承认：公共生活也许正被一架打字机、一块地毯或一枚卵石悄悄重塑。",
     "advocate = vt. 提倡、主张；possession = n. 拥有、持有；typewriter = n. 打字机"),
]

BREAKDOWNS = [
    ("[L1] 同位语 + whose 限定性定语从句 + that 定语从句 + 现在分词短语作伴随状语",
     "A municipal bench, a modest piece of civic furniture in its own right, encodes assumptions whose plainness conceals a precise psychology of public space, communicating a verdict that no handbook states aloud.",
     "主干为 A municipal bench encodes assumptions；a modest piece of civic furniture in its own right 为插入的同位语，补充说明主语；whose plainness conceals... 为限定性定语从句修饰 assumptions；communicating a verdict... 为现在分词短语作伴随状语，其中 that no handbook states aloud 为限定性定语从句修饰 a verdict。",
     "一张市政长椅，本身不过是一件朴素的公共家具，却编码着种种预设；其平淡外表下藏着一套关于公共空间的精密心理，传达着任何手册都不会明说的裁断。"),
    ("[L2] What 主语从句 + that 表语从句 + 被动语态 + 同位语 + on which 非限定性定语从句",
     "What a trolley or a bin quietly promises is that conduct can be composed by an architect more cheaply than by command, a premise on which municipal programmes rely.",
     "What a trolley or a bin quietly promises 为 what 引导的主语从句；is 后 that conduct can be composed... 为表语从句，含情态动词被动语态 can be composed by 与 more cheaply than 比较状语；a premise 为前面整句的同位语；on which municipal programmes rely 为“介词 + 关系代词”引导的非限定性定语从句修饰 a premise（rely on）。",
     "一辆手推车或一只垃圾箱默默许诺的，是人的行为可以由建筑师编排，而非靠命令约束，且成本更低；市政项目正是依循这一前提行事。"),
    ("[L3] 过去分词作后置定语 + that 定语从句 + since 原因状语从句 + until 时间状语从句",
     "Yet the quantity of electronic notices required to keep a room civil is rarely the commitment that a weary commission funds in advance, since every banner looks like decoration until it averts a quarrel.",
     "主干为 the quantity is rarely the commitment；required to keep a room civil 为过去分词短语作后置定语修饰 notices（keep + 宾语 + 宾补结构）；that a weary commission funds in advance 为限定性定语从句修饰 the commitment；since 引导原因状语从句，其中 until it averts a quarrel 为时间状语从句。",
     "然而，要让一间屋子里的举止保持得体，所需的电子告示数量，很少是疲于应付的委员会愿意预先拨付的投入；毕竟每一面横幅在它平息一场争执之前，看上去都只是装饰。"),
    ("[L4] Seldom 置于句首的部分倒装 + 过去分词作后置定语 + for 并列原因分句",
     "Seldom does a commuter notice the velvet cushion in a waiting room or the plaster patched beside a stool, for familiarity turns the most painstaking element of care into invisible background.",
     "否定副词 Seldom 置于句首，主句用部分倒装 does a commuter notice（正常语序为 a commuter seldom notices）；the velvet cushion... 与 the plaster patched beside a stool 为 or 连接的并列宾语，patched... 为过去分词作后置定语修饰 plaster；for 连接表补充说明原因的并列分句，turn A into B 为固定搭配。",
     "通勤者很少留意候车室里的天鹅绒坐垫，或凳子旁补过的灰泥，因为一旦熟视无睹，最费心的照拂也会退为看不见的背景。"),
    ("[L5] 并列 that 定语从句 + so... 表语提前倒装 + by which 介词型定语从句",
     "At a civic meeting, even a microphone can distinguish a campaign that welcomes argument from one that merely apologizes for its own delays, so slight are the components by which trust is judged.",
     "主干为 even a microphone can distinguish A from B；that welcomes argument 与 that merely apologizes for its own delays 为两个并列的限定性定语从句，分别修饰 a campaign 与 one；so slight are the components 为表语提前引起的倒装（正常语序为 the components are so slight）；by which trust is judged 为“介词 + 关系代词”引导的定语从句修饰 components（judge by）。",
     "在一场公民会议上，哪怕一只麦克风，也能把欢迎辩论的活动与只为自身延误连连致歉的活动区分开来；信任所凭的凭据，竟如此细微。"),
    ("[L6] Were...to 省略 if 的虚拟条件倒装 + when 时间状语从句 + whatever 宾语从句 + 过去完成时",
     "Were a fuse to blow in a crowded hall, or a siren to fail when electricity faltered, the insurance at stake would quickly exceed whatever its directors had dared to anticipate.",
     "Were a fuse to blow..., or a siren to fail... 为省略 if 的虚拟条件句倒装（= If a fuse were to blow..., or a siren were to fail...），表示对将来的假设，主句用 would exceed；when electricity faltered 为时间状语从句；at stake 作后置定语修饰 the insurance；whatever its directors had dared to anticipate 为 whatever 引导的宾语从句，内含过去完成时。",
     "倘若拥挤大厅里的一枚保险丝烧断，或电力不稳时警报器失灵，所牵涉的保险赔付便会迅速超出董事们敢设想的限度。"),
    ("[L7] 被动语态 + yet 并列转折分句 + that 宾语从句 + 插入语 too",
     "The shutter and the bolt are treated as private safeguards, yet their eventual display in a gallery suggests that the constitution of civic trust, too, is a public achievement.",
     "第一个分句主干为主语 + are treated as + 宾补（被动语态）；yet 连接并列转折分句，主干为 their eventual display suggests that...；that the constitution of civic trust is a public achievement 为宾语从句，too 为插入语，意为“同样、也”；in a gallery 作后置定语修饰 display。",
     "卷帘与门闩被当作私人防护，可它们日后陈列于展馆，却提示我们：公共信任的构成同样是一项公共成就。"),
    ("[L8] It is not...but...that 强调句 + 过去分词作后置定语 + 不定式作目的状语",
     "It is not the champagne poured at a public reception but the plain ink of a pamphlet that persuades a wary public to tolerate an unwelcome consequence.",
     "It is...that... 为强调句型，强调并列主语 not the champagne... but the plain ink...，谓语 persuades 与强调中心 the plain ink 保持主谓一致；poured at a public reception 为过去分词短语作后置定语修饰 champagne；to tolerate an unwelcome consequence 为不定式短语作宾补，说明 persuade 的目标。",
     "让心存戒备的公众愿意忍受一项不受欢迎的后果的，不是招待会上倒出的香槟，而是一册小册子朴素的印刷文字。"),
    ("[L9] 独立主格 + 过去分词作后置定语 + that 定语从句 + would 委婉推断",
     "A modest display of such implements would pronounce no verdict on progress, their pedals and reins worn smooth by hands that distinguish the wholesome from the merely edible.",
     "主干为 A modest display would pronounce no verdict on progress，would 表示委婉推断；their pedals and reins worn smooth by hands... 为独立主格结构（名词 + 过去分词）作伴随状语，其逻辑主语与主句主语不同；worn smooth 为“过去分词 + 形容词”构成的复合补足语；that distinguish the wholesome from the merely edible 为限定性定语从句修饰 hands。",
     "把这类器具办成一场朴素展览，也未必会对进步下什么断语；经年累月的手把踏板与缰绳磨得光亮，而那些手分辨的，是何者有益身心、何者不过果腹而已。"),
    ("[L10] 不定式作主语 + that 宾语从句 + 情态动词 may + 介词短语作状语",
     "To advocate the possession of less spectacular public goods is to admit that civic life may be quietly reshaped by a typewriter, a rug, or a pebble.",
     "句首 To advocate... 为不定式短语作主语，谓语为 is，表语为 to admit...；that civic life may be quietly reshaped... 为 admit 后的宾语从句，含情态动词被动语态 may be reshaped；by a typewriter, a rug, or a pebble 为介词短语作方式状语。",
     "主张拥有不那么耀眼的公共物品，就等于承认：公共生活也许正被一架打字机、一块地毯或一枚卵石悄悄重塑。"),
]

BASE = {"composed": "compose", "apologizes": "apologize", "components": "component", "pedals": "pedal"}
IN_SENTENCE = {}
for en, zh, note in ENTRIES:
    for item in note.split("；"):
        if "=" in item:
            k, v = item.split("=", 1)
            IN_SENTENCE[BASE.get(k.strip(), k.strip())] = v.strip()
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        IN_SENTENCE.setdefault(BASE.get(w, w), "见文中加粗处")

IPA = {
    "trolley": "/ˈtrɒli/", "stool": "/stuːl/", "pedal": "/ˈpedl/", "pendulum": "/ˈpendjələm/",
    "shutter": "/ˈʃʌtə(r)/", "projector": "/prəˈdʒektə(r)/", "microphone": "/ˈmaɪkrəfəʊn/",
    "siren": "/ˈsaɪrən/", "fax": "/fæks/", "pebble": "/ˈpebl/", "trademark": "/ˈtreɪdmɑːk/",
    "bolt": "/bəʊlt/", "velvet": "/ˈvelvɪt/", "cushion": "/ˈkʊʃn/", "bin": "/bɪn/",
    "fuse": "/fjuːz/", "plaster": "/ˈplɑːstə(r)/", "plough": "/plaʊ/", "rein": "/reɪn/",
    "rug": "/rʌɡ/", "whip": "/wɪp/", "banner": "/ˈbænə(r)/", "bench": "/bentʃ/",
    "closet": "/ˈklɒzɪt/", "ink": "/ɪŋk/", "ribbon": "/ˈrɪbən/", "wax": "/wæks/",
    "harness": "/ˈhɑːnɪs/", "pamphlet": "/ˈpæmflət/", "typewriter": "/ˈtaɪpraɪtə(r)/",
    "wardrobe": "/ˈwɔːdrəʊb/", "handbook": "/ˈhændbʊk/", "rake": "/reɪk/",
    "aerial": "/ˈeəriəl/", "dye": "/daɪ/", "wholesome": "/ˈhəʊlsəm/", "edible": "/ˈedəbl/",
    "champagne": "/ʃæmˈpeɪn/", "brandy": "/ˈbrændi/", "liquor": "/ˈlɪkə(r)/",
    "psychology": "/saɪˈkɒlədʒi/", "compose": "/kəmˈpəʊz/", "conversation": "/ˌkɒnvəˈseɪʃn/",
    "military": "/ˈmɪlətri/", "acknowledge": "/əkˈnɒlɪdʒ/", "prejudice": "/ˈpredʒudɪs/",
    "consequence": "/ˈkɒnsɪkwəns/", "enthusiastic": "/ɪnˌθjuːziˈæstɪk/", "emergency": "/ɪˈmɜːdʒənsi/",
    "electricity": "/ˌɪlekˈtrɪsəti/", "entertainment": "/ˌentəˈteɪnmənt/", "geography": "/dʒiˈɒɡrəfi/",
    "architect": "/ˈɑːkɪtekt/", "element": "/ˈelɪmənt/", "persuade": "/pəˈsweɪd/",
    "tobacco": "/təˈbækəʊ/", "quantity": "/ˈkwɒntəti/", "resistance": "/rɪˈzɪstəns/",
    "campaign": "/kæmˈpeɪn/", "dimension": "/daɪˈmenʃn/", "electronic": "/ˌɪlekˈtrɒnɪk/",
    "insurance": "/ɪnˈʃʊərəns/", "appreciate": "/əˈpriːʃieɪt/", "convince": "/kənˈvɪns/",
    "advocate": "/ˈædvəkeɪt/", "emphasis": "/ˈemfəsɪs/", "possession": "/pəˈzeʃn/",
    "adventure": "/ədˈventʃə(r)/", "separate": "/ˈsepəreɪt/", "apologize": "/əˈpɒlədʒaɪz/",
    "communicate": "/kəˈmjuːnɪkeɪt/", "tolerate": "/ˈtɒləreɪt/", "programme": "/ˈprəʊɡræm/",
    "mindset": "/ˈmaɪndset/", "circumstance": "/ˈsɜːkəmstəns/", "subject": "/ˈsʌbdʒɪkt/",
    "component": "/kəmˈpəʊnənt/", "civilian": "/səˈvɪliən/", "commission": "/kəˈmɪʃn/",
    "constitution": "/ˌkɒnstɪˈtjuːʃn/",
}

EXAMPLE = {
    "trolley": "She pushed a trolley through the supermarket aisle.",
    "stool": "He sat on a wooden stool beside the workbench.",
    "pedal": "The pedal of the sewing machine stuck.",
    "pendulum": "The clock's pendulum swung slowly in the hall.",
    "shutter": "They closed the shutter before the storm arrived.",
    "projector": "The old projector cast a pale image on the wall.",
    "microphone": "The speaker tapped the microphone twice.",
    "siren": "A siren sounded near the fire station.",
    "fax": "The office sent the contract by fax.",
    "pebble": "A smooth pebble lay on the garden path.",
    "trademark": "The firm registered its trademark abroad.",
    "bolt": "He slid the bolt across the door.",
    "velvet": "The chair was covered in dark velvet.",
    "cushion": "She placed a cushion on the hard bench.",
    "bin": "Please drop the wrapper into the bin.",
    "fuse": "A blown fuse left the kitchen in darkness.",
    "plaster": "The worker smoothed the plaster on the wall.",
    "plough": "The farmer ploughs the field every spring.",
    "rein": "The rider pulled gently on the rein.",
    "rug": "A woven rug covered the cold floor.",
    "whip": "The whip hung beside the stable door.",
    "banner": "A protest banner stretched across the square.",
    "bench": "Two commuters shared the station bench.",
    "closet": "The broom was stored in a narrow closet.",
    "ink": "The ink of the old letter had faded.",
    "ribbon": "A red ribbon marked the entrance to the hall.",
    "wax": "She sealed the envelope with melted wax.",
    "harness": "The horse was led out in its harness.",
    "pamphlet": "A free pamphlet explained the new rules.",
    "typewriter": "The journalist still kept an old typewriter.",
    "wardrobe": "The costume was locked in a wooden wardrobe.",
    "handbook": "The handbook lists every safety procedure.",
    "rake": "He used a rake to clear the fallen leaves.",
    "aerial": "A television aerial stood on the roof.",
    "dye": "The cloth was dyed a deep blue.",
    "wholesome": "The school serves wholesome meals.",
    "edible": "Only the inner part of the plant is edible.",
    "champagne": "The guests raised glasses of champagne.",
    "brandy": "He poured a small glass of brandy.",
    "liquor": "The shop sells liquor only after noon.",
    "psychology": "Crowd psychology is difficult to predict.",
    "compose": "The committee composed a short statement.",
    "conversation": "Their conversation turned to local politics.",
    "military": "The military committee met behind closed doors.",
    "acknowledge": "The report acknowledges several limitations.",
    "prejudice": "The policy was shaped by an old prejudice.",
    "consequence": "Every delay carries a financial consequence.",
    "enthusiastic": "The volunteers were enthusiastic about the plan.",
    "emergency": "The lift stopped during an emergency.",
    "electricity": "The storm cut off electricity for hours.",
    "entertainment": "The square provided cheap entertainment.",
    "geography": "The region's geography explains its isolation.",
    "architect": "The architect drew up a modest design.",
    "element": "Trust is a vital element of public life.",
    "persuade": "Nothing could persuade him to change his mind.",
    "tobacco": "The shop stopped selling tobacco near schools.",
    "quantity": "The quantity of waste has risen sharply.",
    "resistance": "The proposal met quiet resistance from staff.",
    "campaign": "The council launched a campaign against litter.",
    "dimension": "The dispute acquired a legal dimension.",
    "electronic": "The library replaced its card catalogue with an electronic one.",
    "insurance": "The insurance covered damage from the flood.",
    "appreciate": "Residents appreciate the quiet evening service.",
    "convince": "The data convinced the board to act.",
    "advocate": "Many economists advocate a simpler tax code.",
    "emphasis": "The report placed emphasis on prevention.",
    "possession": "The possession of unmarked goods is prohibited.",
    "adventure": "The walk turned into a small adventure.",
    "separate": "Please separate the paper from the plastic.",
    "apologize": "The operator wrote to apologize for the delay.",
    "communicate": "The signs communicate rules without words.",
    "tolerate": "The neighbours will not tolerate constant noise.",
    "programme": "The council revised its housing programme.",
    "mindset": "A fixed mindset resists modest reform.",
    "circumstance": "Under the circumstances, the plan was sensible.",
    "subject": "The subject of the inquiry was the fare rise.",
    "component": "Timing is a key component of the scheme.",
    "civilian": "The bridge was reopened to civilian traffic.",
    "commission": "The commission published its findings in June.",
    "constitution": "The constitution of the new body was debated.",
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
    "PREV_LINK": '<a href="2026-12-25.html">上一期（第 17 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2021 英语（一）Text 1 ----------------
# 原文经石家庄新东方、长春新东方、英语真题网核对；答案经新东方在线、西安新东方、天任教育参考答案三方核对：21D 22B 23C 24D 25D
YEAR = "2021"
QTYPE = "细节题 / 例证题 / 推理题 / 主旨大意题"
SOURCE = "2021 考研英语（一）Text 1 · 第 21–25 题"
TITLE = "英国铁路票价年年上涨：成本、服务与可持续性质疑"
PARAS = [
    ("How can the train operators possibly justify yet another increase to rail passenger fares? It has become a grimly reliable annual ritual: every January the cost of travelling by train rises, imposing a significant extra burden on those who have no option but to use the rail network to get to work or otherwise. This year’s rise, an average of 2.7 per cent, may be a fraction lower than last year’s, but it is still well above the official Consumer Price Index (CPI) measure of inflation.",
     "铁路运营方究竟凭什么为又一次铁路客运票价上涨辩护？这已成了一项准时得令人丧气的年度惯例：每到一月，乘火车出行的费用便上涨，给那些别无选择、只能依赖铁路网通勤或办事的人加重了负担。今年平均 2.7% 的涨幅或许略低于去年，但仍远高于官方消费者价格指数（CPI）所衡量的通胀水平。"),
    ("Successive governments have permitted such increases on the grounds that the cost of investing in and running the rail network should be borne by those who use it, rather than the general taxpayer. Why, the argument goes, should a car-driving pensioner from Lincolnshire have to subsidise the daily commute of a stockbroker from Surrey? Equally, there is a sense that the travails of commuters in the South East, many of whom will face among the biggest rises, have received too much attention compared to those who must endure the relatively poor infrastructure of the Midlands and the North.",
     "历届政府之所以容忍这类涨价，理由是投资与运营铁路网的成本应由使用者而非普通纳税人承担。按此逻辑，为什么一位来自林肯郡、自驾出行的养老金领取者，非要补贴一位来自萨里郡、每日乘火车通勤的股票经纪人呢？同样，也有一种看法认为，英格兰东南部通勤者的苦境——他们中许多人将面临幅度最大的涨价——相对那些不得不忍受中部与北部地区较为简陋基础设施的人们，得到了过多的关注。"),
    ("However, over the past 12 months, those commuters have also experienced some of the worst rail strikes in years. It is all very well train operators trumpeting the improvements they are making to the network, but passengers should be able to expect a basic level of service for the substantial sums they are now paying to travel. The responsibility for the latest wave of strikes rests on the unions. However, there is a strong case that those who have been worst affected by industrial action should receive compensation for the disruption they have suffered.",
     "然而在过去十二个月里，这些通勤者也经历了多年来最严重的几轮铁路罢工。铁路运营方大肆宣扬自己对路网所作的改进固然无妨，但乘客如今为出行支付了高额费用，理应能期待起码的服务水准。最近这波罢工的责任在工会；不过，也有充分理由主张，受劳资行动冲击最重的人应就所遭受的出行中断获得补偿。"),
    ("The Government has pledged to change the law to introduce a minimum service requirement so that, even when strikes occur, services can continue to operate. This should form part of a wider package of measures to address the long-running problems on Britain’s railways. Yes, more investment is needed, but passengers will not be willing to pay more indefinitely if they must also endure cramped, unreliable services, punctuated by regular chaos when timetables are changed, or planned maintenance is managed incompetently. The threat of nationalisation may have been seen off for now, but it will return with a vengeance if the justified anger of passengers is not addressed in short order.",
     "政府已承诺修改法律，引入最低服务要求，以便即便发生罢工，列车仍可继续运行。这应成为应对英国铁路长期积弊的一揽子措施的一部分。诚然，需要更多投资，但如果乘客还得忍受拥挤且不可靠的服务，并时不时因时刻表调整或计划维护管理失当而陷入混乱，他们便不会无限期地继续掏更多钱。国有化的威胁眼下或许暂被化解，但若乘客的正当愤怒不能迅速得到回应，它便会以更猛烈的势头卷土重来。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (21, "细节题", "The author holds that this year’s increase in rail passengers fares ____.",
     ["will ease train operators’ burden.",
      "has kept pace with inflation.",
      "is a big surprise to commuters.",
      "remains an unreasonable measure."], "D",
     "定位首段首句 “How can the train operators possibly justify yet another increase to rail passenger fares?”（反诘质疑涨价的合理性）与末句 “still well above the official Consumer Price Index (CPI) measure of inflation”。justify 的反问与 well above inflation 共同表明作者认为涨价缺乏正当依据、并不合理，D 项 remains an unreasonable measure 为同义概括。",
     "A 项“减轻运营商负担”与原文 imposing a significant extra burden on those...（给乘客加重负担）方向相反；B 项“与通胀同步”与 well above（远高于）直接冲突；C 项“令通勤者大为意外”与 annual ritual（年年如此的惯例）矛盾，属无中生有。"),
    (22, "例证题", "The stockbroker in Paragraph 2 is used to stand for ____.",
     ["car drivers",
      "rail travellers",
      "local investors",
      "ordinary taxpayers"], "B",
     "例子服务于其前的论点句：首句 “the cost of investing in and running the rail network should be borne by those who use it, rather than the general taxpayer”。第二句反问为何自驾的养老金领取者要补贴股票经纪人的日常通勤，故 stockbroker 对应 those who use it（铁路使用者），即 B 项 rail travellers；这是“例证题向前找论点”的典型定位。",
     "A 项 car drivers 对应句中被拿来对比的 a car-driving pensioner，而非被补贴的通勤者；C 项 local investors 望文生义，仅因 stockbroker 的职业是证券经纪人而误选；D 项 ordinary taxpayers 正是原文 rather than 所排除的对象，与论点相反。"),
    (23, "推理题", "It is indicated in Paragraph 3 that train operators ____.",
     ["are offering compensation to commuters",
      "are trying to repair relations with the unions",
      "have failed to provide an adequate service",
      "have suffered huge losses owing to the strikes"], "C",
     "定位第三段第二句 “It is all very well train operators trumpeting the improvements... but passengers should be able to expect a basic level of service for the substantial sums they are now paying to travel”。but 之后为语义重心：付了高额车费却只应“期待基本水准的服务”，反推现状是服务不达标，C 项 have failed to provide an adequate service 与 basic level of service 形成反义同义替换。",
     "A 项“正在向通勤者提供补偿”与末句 should receive compensation（应当获得，尚未兑现）时态与对象皆不符；B 项“试图修复与工会关系”未提及，原文仅说罢工责任在工会；D 项“因罢工蒙受巨额损失”偷换主语，suffered disruption 的主语是受影响的乘客而非运营商。"),
    (24, "细节题", "If unable to calm down passengers, the railways may have to face ____.",
     ["the loss of investment",
      "the collapse of operations",
      "a reduction of revenue",
      "a change of ownership"], "D",
     "定位末段尾句 “The threat of nationalisation may have been seen off for now, but it will return with a vengeance if the justified anger of passengers is not addressed in short order”。题干 If unable to calm down passengers 正是 if the justified anger of passengers is not addressed 的同义改写；nationalisation（国有化）意味着由私营转为国有，即 D 项 a change of ownership（所有权变更）。",
     "A 项“投资流失”虽在段中提及 more investment is needed，但并非安抚失败的直接后果；B 项“运营崩溃”与原文 services can continue to operate 及国有化威胁不符；C 项“收入减少”属无中生有，原文谈的是乘客不愿继续多付钱而非铁路收入核算。"),
    (25, "主旨大意题", "Which of the following would be the best title for the text?",
     ["Who Are to Blame for the Strikes?",
      "Constant Complaining Doesn’t Work",
      "Can Nationalisation Bring Hope?",
      "Ever-Rising Fares Aren’t Sustainable"], "D",
     "全文以首段“票价再次上涨如何自圆其说”立论，第二段剖析涨价的成本分担理由，第三、四段指出高票价与低服务不对等、罢工与最低服务立法，并以“乘客不会无限期忍受、国有化威胁可能卷土重来”收束。D 项 Ever-Rising Fares（贯穿全文的核心议题）+ Aren’t Sustainable（作者结论：涨价与服务模式不可持续）完整概括主线。",
     "A 项“谁该为罢工负责”仅对应第三段一句，以偏概全；B 项“抱怨无用”无中生有，作者恰恰肯定乘客的正当愤怒；C 项“国有化能带来希望吗”把末段的一个警示当作全文中心，且原文并未讨论国有化的利弊。"),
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
    ("train operator", "n.", "铁路运营方", "Train operators raised fares again."),
    ("justify", "vt.", "为…辩护，证明…正当", "How can they justify the increase?"),
    ("grimly", "adv.", "冷酷地，令人沮丧地", "It has become a grimly reliable ritual."),
    ("annual ritual", "n.", "年度惯例", "The fare rise is an annual ritual."),
    ("impose a burden on", "phr.", "给…加重负担", "The levy imposes a burden on commuters."),
    ("have no option but to", "phr.", "别无选择只能", "They have no option but to pay."),
    ("a fraction lower", "phr.", "略低一点", "This year's rise is a fraction lower."),
    ("Consumer Price Index (CPI)", "n.", "消费者价格指数", "The rise exceeded the CPI measure."),
    ("on the grounds that", "phr.", "以…为理由", "They approved it on the grounds that costs should be shared."),
    ("bear the cost", "phr.", "承担费用", "Users should bear the cost of the network."),
    ("the general taxpayer", "n.", "普通纳税人", "The cost should not fall on the general taxpayer."),
    ("subsidise", "vt.", "补贴，资助", "Drivers should not subsidise rail commuters."),
    ("travails", "n.", "艰辛，苦境", "The travails of commuters drew attention."),
    ("infrastructure", "n.", "基础设施", "The region has poor infrastructure."),
    ("trumpet", "vt.", "大肆宣扬，吹嘘", "The firm trumpeted its improvements."),
    ("industrial action", "n.", "劳资行动，罢工", "Industrial action disrupted the service."),
    ("rest on", "phr.", "（责任）落在…身上", "Responsibility for the strike rests on the unions."),
    ("compensation", "n.", "补偿，赔偿", "Passengers asked for compensation."),
    ("pledge to do", "phr.", "承诺做某事", "The government pledged to change the law."),
    ("minimum service requirement", "n.", "最低服务要求", "A minimum service requirement limits strike disruption."),
    ("a package of measures", "phr.", "一揽子措施", "The plan forms part of a package of measures."),
    ("indefinitely", "adv.", "无限期地", "Passengers will not pay more indefinitely."),
    ("cramped", "adj.", "拥挤狭小的", "Commuters endure cramped carriages."),
    ("punctuate", "vt.", "不时打断，夹杂", "Delays were punctuated by sudden chaos."),
    ("incompetently", "adv.", "无能地，失当地", "Maintenance was managed incompetently."),
    ("see off", "phr.", "暂时摆脱，赶走", "The threat has been seen off for now."),
    ("with a vengeance", "phr.", "更猛烈地，变本加厉地", "The threat may return with a vengeance."),
    ("in short order", "phr.", "迅速，立即", "The anger must be addressed in short order."),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 1 段", "This year’s rise, an average of 2.7 per cent, may be a fraction lower than last year’s, but it is still well above the official Consumer Price Index (CPI) measure of inflation.",
     "主干为 but 连接的两个并列分句；an average of 2.7 per cent 为插入的同位语，补充说明 This year’s rise；well above 中 well 为程度副词，修饰介词 above；the official Consumer Price Index (CPI) measure of inflation 为介词 above 的宾语。"),
    ("第 2 段", "Equally, there is a sense that the travails of commuters in the South East, many of whom will face among the biggest rises, have received too much attention compared to those who must endure the relatively poor infrastructure of the Midlands and the North.",
     "主干为 there is a sense；that 引导同位语从句说明 a sense 的内容；many of whom will face among the biggest rises 为“代词 + of whom”引导的非限定性定语从句，修饰 commuters in the South East；compared to those... 为过去分词短语作比较状语，其中 who must endure... 为限定性定语从句修饰 those。"),
    ("第 4 段", "Yes, more investment is needed, but passengers will not be willing to pay more indefinitely if they must also endure cramped, unreliable services, punctuated by regular chaos when timetables are changed, or planned maintenance is managed incompetently.",
     "but 连接并列转折分句；if 引导条件状语从句，谓语为 must also endure，宾语为 cramped, unreliable services 与 or 连接的 planned maintenance；punctuated by regular chaos 为过去分词短语作后置定语修饰 services，其中 when timetables are changed 为时间状语从句；or planned maintenance is managed incompetently 与 when timetables are changed 并列，作 chaos 的具体说明。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-25.html">上一篇真题（2020 Text 4）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
