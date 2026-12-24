#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-24（第 16 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-24"
ISSUE = 16
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
assert ENTRY["date"] == DATE and ENTRY["issue"] == ISSUE
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "Dressed for the Part／着装、行话与权威的表演"
ENTRIES = [
    ("Few institutions rely as heavily on the <strong>outfit</strong> as the law, whose <strong>robe</strong> and <strong>jurisdiction</strong> are meant to persuade a stranger that <strong>objective</strong> judgement can be recognised at a glance.",
     "极少有机构像法律这样仰赖一整套装束：法袍与司法权仿佛要向陌生人保证，客观的裁判一眼便可辨认。",
     "outfit = n. 全套服装；robe = n. 长袍、法袍；jurisdiction = n. 司法权、管辖权；objective = adj. 客观的"),
    ("Yet what a <strong>briefcase</strong> quietly promises in an office corridor, where appearances are read faster than arguments, is often less a matter of merit than of <strong>maintenance</strong>: a crease pressed flat, a strap replaced before it frays.",
     "然而在办公室走廊里——那里人们读外表比读论据更快——一只公文包悄然许诺的，往往并非才具出众，而是打理得当：熨平的折痕、在磨破之前换掉的背带。",
     "briefcase = n. 公文包；maintenance = n. 维护、养护"),
    ("In the <strong>skyscraper</strong> <strong>arena</strong> where contracts are negotiated, the same grammar of credibility reappears in <strong>jargon</strong> that <strong>obscures</strong> as efficiently as any official seal, and the fluent speaker is readily taken for the competent one.",
     "在谈判合同的摩天大楼竞技场里，同一套可信度语法又化作行话重现，其遮掩之效不亚于任何一枚官印，而口齿流利者便轻易被当作胜任之人。",
     "skyscraper = n. 摩天大楼；arena = n. 活动场地、竞技场；jargon = n. 行话、行业术语；obscure = vt. 掩盖、使隐晦"),
    ("Should a <strong>journalist</strong> <strong>enquire</strong> into the <strong>pretext</strong> for a new <strong>procedure</strong>, the answer, more often than not, arrives as a memorandum no outsider can parse.",
     "倘若记者追问一项新程序所借口的正当理由，得到的答复十有八九是一份外人无从解读的备忘录。",
     "journalist = n. 记者；enquire = v. 询问、打听；pretext = n. 借口、托辞；procedure = n. 步骤、程序"),
    ("Their <strong>pronunciation</strong> and <strong>dialect</strong> matter, too, for a particular cadence can <strong>identify</strong> an insider within the first minute of a conversation, long before any badge is shown.",
     "他们的发音与方言同样要紧，因为某种特定的语调往往在交谈的第一分钟里、远在徽章亮出之前，就泄露了内部人的身份。",
     "pronunciation = n. 发音；dialect = n. 方言、地方话；identify = vt. 认出、确认身份"),
    ("From a <strong>dock</strong> at dusk, the light failing over the water, the <strong>panorama</strong> of warehouses and cranes <strong>radiates</strong> a quiet authority, <strong>provided</strong> that the observer knows which permits belong to which trade.",
     "黄昏时分从码头望去，水面上光线渐暗，仓库与吊机的全景自有一股沉静的威严——前提是观者懂得哪一类许可属于哪一行当。",
     "dock = n. 码头；panorama = n. 全景、全貌；radiate = v. 散发、流露；provided = conj. 如果、只要"),
    ("What such codes conceal is an <strong>ideology</strong> that <strong>magnifies</strong> the <strong>magnitude</strong> of office while treating the human labour behind it as beneath notice, as though a title were itself a substitute for work.",
     "这类密码所掩盖的，是一种把职位的分量刻意放大、却对职位背后的人力劳动不屑一顾的意识形态，仿佛一个头衔本身便可代替实际工作。",
     "ideology = n. 思想体系、意识形态；magnify = vt. 放大、夸大；magnitude = n. 巨大、重要性"),
    ("These <strong>respective</strong> professions demand a <strong>sacrifice</strong> of plain speech, and he who <strong>objects</strong> too loudly risks a <strong>lawsuit</strong> rather than a reply.",
     "这些各自的行业都要求牺牲平实语言；谁若反对得太响亮，招来的多半是一纸诉状而非一句答复。",
     "respective = adj. 分别的、各自的；sacrifice = n. 牺牲、舍弃；object = vi. 反对；lawsuit = n. 诉讼、官司"),
    ("Were the <strong>reservoir</strong> of public trust to be drained by <strong>gossip</strong> and <strong>satire</strong>, no amount of ceremony could restore what had been quietly spent.",
     "倘若公共信任的储备被流言与讽刺耗尽，再多的仪式也补不回那些悄然花掉的东西。",
     "reservoir = n. 大量储备、水库；gossip = n. 流言蜚语、闲聊；satire = n. 讽刺、讽刺作品"),
    ("It is only when we <strong>observe</strong> the <strong>judicial</strong> <strong>summary</strong> and the clerk's counter with an equally <strong>objective</strong> eye that public life can be rescued from becoming a rehearsal of its own authority.",
     "唯有当我们以同样客观的目光审视司法概要与书记员柜台，公共生活才不致沦为自身权威的一场排练。",
     "observe = vt. 观察、注视；judicial = adj. 司法的、审判的；summary = n. 总结、概要；objective = adj. 客观的"),
]

BREAKDOWNS = [
    ("[L1] whose 引导的非限定性定语从句 + that 宾语从句 + as...as 同级比较",
     "Few institutions rely as heavily on the outfit as the law, whose robe and jurisdiction are meant to persuade a stranger that objective judgement can be recognised at a glance.",
     "主句为 Few institutions rely as heavily on the outfit as the law，含 as...as 同级比较；whose robe and jurisdiction... 为非限定性定语从句补充说明 the law；are meant to persuade 为被动结构；that objective judgement can be recognised 为 persuade 后的宾语从句，本身又用被动语态；at a glance 为介词短语作方式状语。",
     "极少有机构像法律这样仰赖一整套装束：法袍与司法权仿佛要向陌生人保证，客观的裁判一眼便可辨认。"),
    ("[L2] What 主语从句 + where 非限定性定语从句 + less...than 比较结构 + 冒号后举例性同位成分",
     "Yet what a briefcase quietly promises in an office corridor, where appearances are read faster than arguments, is often less a matter of merit than of maintenance: a crease pressed flat, a strap replaced before it frays.",
     "what a briefcase quietly promises... 为 what 引导的主语从句；where appearances are read faster than arguments 为非限定性定语从句修饰 an office corridor，内含 than 比较结构；主句 is 后为 less A than B 比较结构，of merit 与 of maintenance 并列；冒号后 a crease pressed flat 与 a strap replaced... 为说明 maintenance 的同位性举例；pressed / replaced 为过去分词作后置定语；before it frays 为时间状语从句。",
     "然而在办公室走廊里——那里人们读外表比读论据更快——一只公文包悄然许诺的，往往并非才具出众，而是打理得当：熨平的折痕、在磨破之前换掉的背带。"),
    ("[L3] where 定语从句 + that 定语从句 + as...as 比较结构 + 并列分句",
     "In the skyscraper arena where contracts are negotiated, the same grammar of credibility reappears in jargon that obscures as efficiently as any official seal, and the fluent speaker is readily taken for the competent one.",
     "主干由 and 连接两个并列分句：the same grammar of credibility reappears in jargon 与 the fluent speaker is readily taken for the competent one；where contracts are negotiated 为限定性定语从句修饰 arena；that obscures 为限定性定语从句修饰 jargon；as efficiently as any official seal 为同级比较状语；be taken for 为“被误认为/被当作”的被动搭配。",
     "在谈判合同的摩天大楼竞技场里，同一套可信度语法又化作行话重现，其遮掩之效不亚于任何一枚官印，而口齿流利者便轻易被当作胜任之人。"),
    ("[L4] Should 省略 if 的虚拟条件倒装 + 插入语 + 省略关系词的定语从句",
     "Should a journalist enquire into the pretext for a new procedure, the answer, more often than not, arrives as a memorandum no outsider can parse.",
     "Should a journalist enquire... 为省略 if 的虚拟条件句倒装（= If a journalist should enquire...），表示对将来的假设；more often than not 为插入语，意为“往往、多半”；主句为 the answer arrives as a memorandum；no outsider can parse 为省略关系代词 that/which 的定语从句修饰 memorandum；for a new procedure 作 pretext 的后置定语。",
     "倘若记者追问一项新程序所借口的正当理由，得到的答复十有八九是一份外人无从解读的备忘录。"),
    ("[L5] for 引导的并列原因分句 + before 时间状语从句 + 主谓宾结构",
     "Their pronunciation and dialect matter, too, for a particular cadence can identify an insider within the first minute of a conversation, long before any badge is shown.",
     "for 连接两个并列分句，表示补充说明原因（而非 because 的直接原因）；第二个分句主干为 a particular cadence can identify an insider；within the first minute of a conversation 为介词短语作时间状语；long before any badge is shown 为 before 引导的时间状语从句，long 修饰 before；a badge is shown 为被动语态。",
     "他们的发音与方言同样要紧，因为某种特定的语调往往在交谈的第一分钟里、远在徽章亮出之前，就泄露了内部人的身份。"),
    ("[L6] 独立主格 + provided that 条件状语从句 + which 引导的宾语从句 + 介词短语作状语",
     "From a dock at dusk, the light failing over the water, the panorama of warehouses and cranes radiates a quiet authority, provided that the observer knows which permits belong to which trade.",
     "the light failing over the water 为独立主格结构（名词 + 现在分词）作伴随状语；主干为 the panorama radiates a quiet authority；of warehouses and cranes 为介词短语作后置定语；provided that... 引导条件状语从句，意为“只要、前提是”；which permits belong to which trade 为 knows 后的宾语从句，两个 which 分别作定语。",
     "黄昏时分从码头望去，水面上光线渐暗，仓库与吊机的全景自有一股沉静的威严——前提是观者懂得哪一类许可属于哪一行当。"),
    ("[L7] What 主语从句 + that 定语从句 + while 对比分词结构 + as though 虚拟方式状语从句",
     "What such codes conceal is an ideology that magnifies the magnitude of office while treating the human labour behind it as beneath notice, as though a title were itself a substitute for work.",
     "What such codes conceal 为 what 引导的主语从句；is 后为表语 an ideology；that magnifies... 为定语从句修饰 ideology；while treating... 为 while + 现在分词构成的对比状语；treat A as B 为固定搭配，as beneath notice 作补语；as though a title were... 为方式状语从句，用 were 表示与现在事实相反的虚拟语气。",
     "这类密码所掩盖的，是一种把职位的分量刻意放大、却对职位背后的人力劳动不屑一顾的意识形态，仿佛一个头衔本身便可代替实际工作。"),
    ("[L8] and 连接并列分句 + who 定语从句 + rather than 并列对比",
     "These respective professions demand a sacrifice of plain speech, and he who objects too loudly risks a lawsuit rather than a reply.",
     "and 连接两个并列分句；第二个分句主语为 he，who objects too loudly 为定语从句修饰 he；risks 为谓语，a lawsuit 为宾语；rather than a reply 为并列对比成分，否定“得到答复”而肯定“招来诉讼”；of plain speech 为介词短语作 sacrifice 的后置定语。",
     "这些各自的行业都要求牺牲平实语言；谁若反对得太响亮，招来的多半是一纸诉状而非一句答复。"),
    ("[L9] Were...to 省略 if 的虚拟条件倒装 + 被动语态 + what 名词性从句作宾语",
     "Were the reservoir of public trust to be drained by gossip and satire, no amount of ceremony could restore what had been quietly spent.",
     "Were the reservoir... to be drained 为省略 if 的虚拟条件倒装（= If the reservoir were to be drained...），主句用 could restore；to be drained 为不定式被动式；of public trust 作 reservoir 的后置定语；by gossip and satire 为动作发出者；what had been quietly spent 为 what 引导的宾语从句，内含过去完成时的被动语态。",
     "倘若公共信任的储备被流言与讽刺耗尽，再多的仪式也补不回那些悄然花掉的东西。"),
    ("[L10] It is...that 强调句 + only when 时间状语从句 + with 复合结构 + 被动不定式",
     "It is only when we observe the judicial summary and the clerk's counter with an equally objective eye that public life can be rescued from becoming a rehearsal of its own authority.",
     "It is...that... 为强调句型，强调only when 引导的时间状语从句；with an equally objective eye 为 with 复合结构作方式状语；主句为 public life can be rescued，含情态动词被动语态；from becoming... 为介词短语作补足说明，becoming 为动名词；of its own authority 作 rehearsal 的后置定语。",
     "唯有当我们以同样客观的目光审视司法概要与书记员柜台，公共生活才不致沦为自身权威的一场排练。"),
]

BASE = {"obscures": "obscure", "radiates": "radiate", "objects": "object", "magnifies": "magnify"}
IN_SENTENCE = {}
for en, zh, note in ENTRIES:
    for item in note.split("；"):
        if "=" in item:
            k, v = item.split("=", 1)
            IN_SENTENCE[BASE.get(k.strip(), k.strip())] = v.strip()
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        IN_SENTENCE.setdefault(BASE.get(w, w), "见文中加粗处")

IPA = {
    "arena": "/əˈriːnə/", "booth": "/buːθ/", "dock": "/dɒk/", "skyscraper": "/ˈskaɪskreɪpə(r)/",
    "reservoir": "/ˈrezəvwɑː(r)/", "intersection": "/ˌɪntəˈsekʃn/", "junction": "/ˈdʒʌŋkʃn/",
    "pavement": "/ˈpeɪvmənt/", "enquire": "/ɪnˈkwaɪə(r)/", "pronunciation": "/prəˌnʌnsiˈeɪʃn/",
    "jargon": "/ˈdʒɑːɡən/", "pretext": "/ˈpriːtekst/", "aural": "/ˈɔːrəl/", "gossip": "/ˈɡɒsɪp/",
    "dialect": "/ˈdaɪəlekt/", "satire": "/ˈsætaɪə(r)/", "summary": "/ˈsʌməri/", "offensive": "/əˈfensɪv/",
    "veil": "/veɪl/", "vest": "/vest/", "overcoat": "/ˈəʊvəkəʊt/", "robe": "/rəʊb/",
    "slipper": "/ˈslɪpə(r)/", "accessory": "/əkˈsesəri/", "briefcase": "/ˈbriːfkeɪs/",
    "stocking": "/ˈstɒkɪŋ/", "nylon": "/ˈnaɪlɒn/", "lace": "/leɪs/", "crystal": "/ˈkrɪstl/",
    "jewel": "/ˈdʒuːəl/", "portfolio": "/pɔːtˈfəʊliəʊ/", "cloak": "/kləʊk/", "cape": "/keɪp/",
    "knit": "/nɪt/", "outfit": "/ˈaʊtfɪt/", "lorry": "/ˈlɒri/", "carriage": "/ˈkærɪdʒ/",
    "locomotive": "/ˌləʊkəˈməʊtɪv/", "canoe": "/kəˈnuː/", "submarine": "/ˌsʌbməˈriːn/",
    "identify": "/aɪˈdentɪfaɪ/", "radiate": "/ˈreɪdieɪt/", "provided": "/prəˈvaɪdɪd/", "save": "/seɪv/",
    "objective": "/əbˈdʒektɪv/", "magnificent": "/mæɡˈnɪfɪsnt/", "obscure": "/əbˈskjʊə(r)/",
    "ideology": "/ˌaɪdiˈɒlədʒi/", "obsession": "/əbˈseʃn/", "qualitative": "/ˈkwɒlɪtətɪv/",
    "maintenance": "/ˈmeɪntənəns/", "magnify": "/ˈmæɡnɪfaɪ/", "lateral": "/ˈlætərəl/",
    "provide": "/prəˈvaɪd/", "object": "/əbˈdʒekt/", "jurisdiction": "/ˌdʒʊərɪsˈdɪkʃn/",
    "magnitude": "/ˈmæɡnɪtjuːd/", "judicial": "/dʒuˈdɪʃl/", "identification": "/aɪˌdentɪfɪˈkeɪʃn/",
    "objection": "/əbˈdʒekʃn/", "observe": "/əbˈzɜːv/", "obsolete": "/ˈɒbsəliːt/", "radical": "/ˈrædɪkl/",
    "lawsuit": "/ˈlɔːsuːt/", "panorama": "/ˌpænəˈrɑːmə/", "journalist": "/ˈdʒɜːnəlɪst/",
    "alphabet": "/ˈælfəbet/", "sacrifice": "/ˈsækrɪfaɪs/", "kindergarten": "/ˈkɪndəɡɑːtn/",
    "occupation": "/ˌɒkjʊˈpeɪʃn/", "cafeteria": "/ˌkæfəˈtɪəriə/", "capsule": "/ˈkæpsjuːl/",
    "celebrity": "/səˈlebrəti/", "primitive": "/ˈprɪmətɪv/", "Christmas": "/ˈkrɪsməs/",
    "procedure": "/prəˈsiːdʒə(r)/", "scholarship": "/ˈskɒləʃɪp/", "scholar": "/ˈskɒlə(r)/",
    "symptom": "/ˈsɪmptəm/", "respective": "/rɪˈspektɪv/",
}
EXAMPLE = {
    "arena": "The debate became a public arena for competing values.",
    "booth": "Voters cast their ballots in a private booth.",
    "dock": "The ferry pulled slowly into the dock.",
    "skyscraper": "A new skyscraper has changed the city skyline.",
    "reservoir": "The town draws its water from a mountain reservoir.",
    "intersection": "Traffic slowed at the busy intersection.",
    "junction": "The railway junction was rebuilt last summer.",
    "pavement": "Children drew chalk lines on the pavement.",
    "enquire": "She wrote to enquire about the admission rules.",
    "pronunciation": "His pronunciation improved after a year abroad.",
    "jargon": "Legal jargon often baffles ordinary readers.",
    "pretext": "The inspection was only a pretext for tightening control.",
    "aural": "The course combines aural and written practice.",
    "gossip": "Office gossip spread faster than the official notice.",
    "dialect": "The old dialect survives in a few mountain villages.",
    "satire": "The novel is a sharp satire of bureaucratic vanity.",
    "summary": "The report ends with a two-page summary.",
    "offensive": "Some viewers found the advertisement offensive.",
    "veil": "A veil of secrecy surrounds the negotiations.",
    "vest": "He wore a warm vest beneath his jacket.",
    "overcoat": "She buttoned her overcoat against the wind.",
    "robe": "The judge entered the courtroom in a black robe.",
    "slipper": "A single slipper lay beside the doorway.",
    "accessory": "The scarf was her favourite winter accessory.",
    "briefcase": "He carried the contracts in a leather briefcase.",
    "stocking": "She hung a stocking by the fireplace.",
    "nylon": "The bag is made of lightweight nylon.",
    "lace": "The tablecloth was trimmed with fine lace.",
    "crystal": "The chandelier hung from a crystal chain.",
    "jewel": "The crown jewel was kept under tight guard.",
    "portfolio": "She presented her portfolio at the interview.",
    "cloak": "A dark cloak concealed the figure from view.",
    "cape": "The traveller pulled his cape tighter in the rain.",
    "knit": "Her grandmother taught her to knit a scarf.",
    "outfit": "He chose a formal outfit for the ceremony.",
    "lorry": "A lorry blocked the narrow entrance to the yard.",
    "carriage": "The horse-drawn carriage crossed the square.",
    "locomotive": "The steam locomotive is now kept in a museum.",
    "canoe": "They paddled a canoe across the quiet lake.",
    "submarine": "The submarine surfaced at dawn.",
    "identify": "Witnesses helped police identify the driver.",
    "radiate": "The stove radiated a gentle warmth.",
    "provided": "You may borrow the book, provided that you return it.",
    "save": "Careful maintenance will save both time and money.",
    "objective": "The committee aims for an objective assessment.",
    "magnificent": "The magnificent hall was built in 1890.",
    "obscure": "The footnote obscures rather than clarifies the point.",
    "ideology": "The party's ideology shifted after the election.",
    "obsession": "His obsession with punctuality amused his friends.",
    "qualitative": "The study offers a qualitative account of daily life.",
    "maintenance": "Regular maintenance keeps the bridge safe.",
    "magnify": "The lens magnifies the detail tenfold.",
    "lateral": "The firm hired him for a lateral move, not a promotion.",
    "provide": "The charity provides meals for the elderly.",
    "object": "Several members objected to the proposed timetable.",
    "jurisdiction": "The case falls outside the court's jurisdiction.",
    "magnitude": "Few grasped the magnitude of the financial loss.",
    "judicial": "The judicial review will begin next month.",
    "identification": "The identification of the manuscript took years.",
    "objection": "The editor raised a firm objection to the ending.",
    "observe": "Researchers observe the birds at dawn.",
    "obsolete": "The old telegraph system is now obsolete.",
    "radical": "The proposal called for a radical change in policy.",
    "lawsuit": "The company filed a lawsuit over the contract.",
    "panorama": "From the hill, a panorama of rooftops unfolded.",
    "journalist": "The journalist interviewed residents of the town.",
    "alphabet": "Children learn the alphabet before they read.",
    "sacrifice": "The job required the sacrifice of family time.",
    "kindergarten": "Her daughter starts kindergarten in September.",
    "occupation": "Please state your occupation on the form.",
    "cafeteria": "Students gathered in the cafeteria at noon.",
    "capsule": "The time capsule was buried beneath the square.",
    "celebrity": "The celebrity avoided the reporters at the exit.",
    "primitive": "The museum displays primitive tools from the valley.",
    "Christmas": "The library closes early on Christmas Eve.",
    "procedure": "Follow the standard procedure before filing a claim.",
    "scholarship": "She won a scholarship to study abroad.",
    "scholar": "The scholar spent a decade editing the letters.",
    "symptom": "A persistent cough can be a symptom of illness.",
    "respective": "The two departments returned to their respective offices.",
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
            bold_words.add(BASE.get(part.split("=", 1)[0].strip(), part.split("=", 1)[0].strip()))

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
    "PREV_LINK": '<a href="2026-12-23.html">上一期（第 15 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2020 英语（一）Text 3 ----------------
# 原文与答案经环球网校、新东方网、懒笔记三方核对：31A 32C 33D 34C 35B
YEAR = "2020"
QTYPE = "细节题 ×3 / 写作方法题 / 推理题"
SOURCE = "2020 考研英语（一）Text 3 · 第 31–35 题"
TITLE = "董事会性别配额：美德信号还是特权加固？"
PARAS = [
    ("Progressives often support diversity mandates as a path to equality and a way to level the playing field. But all too often such policies are an insincere form of virtue-signaling that benefits only the most privileged and does little to help average people.",
     "进步人士常常支持多元化强制措施，将其视为通往平等的途径和创造公平竞争环境的方式。但这类政策往往是一种不真诚的美德信号，只让最有特权的人受益，对普通人却帮助甚微。"),
    ("A pair of bills sponsored by Massachusetts state Senator Jason Lewis and House Speaker Pro Tempore Patricia Haddad, to ensure \"gender parity\" on boards and commissions, provides a case in point.",
     "由马萨诸塞州参议员杰森·刘易斯与众议院临时议长帕特里夏·哈达德提案的两项法案，旨在确保董事会和委员会实现“性别均等”，便是一个典型例证。"),
    ("Haddad and Lewis are concerned that more than half the state-government boards are less than 40 percent female. In order to ensure that elite women have more such opportunities, they have proposed imposing government quotas. If the bills become law, state boards and commissions will be required to set aside 50 percent of board seats for women by 2022.",
     "哈达德和刘易斯担心，州政府半数以上的董事会女性比例不足 40%。为确保精英女性获得更多此类机会，他们提议实施政府配额。若法案成为法律，州董事会和委员会须在 2022 年前为女性留出 50% 的董事席位。"),
    ("The bills are similar to a measure recently adopted in California, which last year became the first state to require gender quotas for private companies. In signing the measure, California Governor Jerry Brown admitted that the law, which expressly classifies people on the basis of sex, is probably unconstitutional.",
     "这些法案类似于加州最近通过的一项措施；加州去年成为首个要求私营公司实行性别配额的州。签署该措施时，加州州长杰里·布朗承认，这部明确按性别对人进行分类的法律可能违宪。"),
    ("The US Supreme Court frowns on sex-based classifications unless they are designed to address an \"important\" policy interest. Because the California law applies to all boards, even where there is no history of prior discrimination, courts are likely to rule that the law violates the constitutional guarantee of \"equal protection\".",
     "美国最高法院不赞成基于性别的分类，除非其旨在解决“重要的”政策利益。由于加州法律适用于所有董事会，即便是在没有既往歧视史的场合，法院也可能裁定该法违反了宪法对“平等保护”的保障。"),
    ("But are such government mandates even necessary? Female participation on corporate boards may not currently mirror the percentage of women in the general population, but so what?",
     "但这种政府强制措施究竟有无必要？企业董事会中的女性参与率目前或许并未反映女性在总人口中的比例，可那又如何？"),
    ("The number of women on corporate boards has been steadily increasing without government interference. According to a study by Catalyst, between 2010 and 2015 the share of women on the boards of global corporations increased by 54 percent.",
     "在没有政府干预的情况下，企业董事会中的女性人数一直在稳步增加。根据 Catalyst 的一项研究，2010 至 2015 年间，全球企业董事会中女性的占比增长了 54%。"),
    ("Requiring companies to make gender the primary qualification for board membership will inevitably lead to less experienced private sector boards. That is exactly what happened when Norway adopted a nationwide corporate gender quota.",
     "要求公司把性别作为进入董事会的首要资格，必然导致私营部门董事会经验不足。挪威推行全国性企业性别配额时，发生的正是这种情况。"),
    ("Writing in The New Republic, Alice Lee notes that increasing the number of opportunities for board membership without increasing the pool of qualified women to serve on such boards has led to a \"golden skirt\" phenomenon, where the same elite women scoop up multiple seats on a variety of boards.",
     "爱丽丝·李在《新共和》撰文指出，在不扩大合格女性人才储备的情况下增加董事席位机会，导致了“金裙子”现象：同一批精英女性在各类董事会中一口气占据多个席位。"),
    ("Next time somebody pushes corporate quotas as a way to promote gender equity, remember that such policies are largely self-serving measures that make their sponsors feel good but do little to help average women.",
     "下次再有人把企业配额当作促进性别平等的手段来推销时，请记住：这类政策多半是自利之举，让提案者自我感觉良好，却几乎帮不到普通女性。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (31, "细节题", "The author believes that the bills sponsored by Lewis and Haddad will ____.",
     ["help little to reduce gender bias.",
      "pose a threat to the state government.",
      "raise women's position in politics.",
      "greatly broaden career options."], "A",
     "定位首段末句 “such policies are an insincere form of virtue-signaling that benefits only the most privileged and does little to help average people”，第二段又以这两项法案为 “a case in point”（典型例证）；末段再次强调 “do little to help average women”。A 项 “help little to reduce gender bias” 中 help little 与原句 do little to help 对应，reduce gender bias 概括 “ensure gender parity / help average people” 的立法意图，属同义替换。",
     "B 项“威胁州政府”无中生有，全文从未把州政府当作受害主体；C 项“提高女性政治地位”偷换概念，state-government boards 只是任职席位机会，且作者总评为无效、方向相反；D 项“大幅拓宽职业选择”与 does little to help average people 直接矛盾，且原文讨论的是董事席位而非整体职业选择。"),
    (32, "细节题", "Which of the following is true of the California measure?",
     ["It has irritated private business owners.",
      "It is welcomed by the Supreme Court.",
      "It may go against the Constitution.",
      "It will settle the prior controversies."], "C",
     "定位第四段末 “California Governor Jerry Brown admitted that the law... is probably unconstitutional” 及第五段末 “courts are likely to rule that the law violates the constitutional guarantee of 'equal protection'”。C 项 “may go against the Constitution” 中 may 对应 probably / are likely to，go against 对应 violates / unconstitutional，为精准同义替换。",
     "A 项“激怒私营企业主”无中生有，加州部分只谈合宪性；B 项“受最高法院欢迎”与 “The US Supreme Court frowns on sex-based classifications” 方向相反；D 项“解决先前争议”偷换概念，原文 “no history of prior discrimination” 只是论证违宪的事实前提，并非说法案能平息争议。"),
    (33, "写作方法题", "The author mentions the study by Catalyst to illustrate ____.",
     ["the harm from arbitrary board decision.",
      "the importance of constitutional guarantees.",
      "the pressure on women in global corporations.",
      "the needlessness of government interventions."], "D",
     "例证目的题须向前找论点。第七段首句 “The number of women on corporate boards has been steadily increasing without government interference” 即论点，Catalyst 的 54% 增长数据是支撑该论点的例证；第六段设问 “But are such government mandates even necessary?” 已点明论证方向。D 项 “the needlessness of government interventions” 与 without government interference 及设问完全对应。",
     "A 项“武断董事会决策的危害”无中生有，数据只说明比例上升；B 项“宪法保障的重要性”属于第五段论证链，与 Catalyst 例证无关；C 项“女性承受的压力”与 steadily increasing 的客观正面陈述相反。"),
    (34, "细节题", "Norway's adoption of a nationwide corporate gender quota has led to ____.",
     ["the underestimation of elite women's role.",
      "the objection to female participation on boards.",
      "the entry of unqualified candidates into the board.",
      "the growing tension between labor and management."], "C",
     "定位第八段：“Requiring companies to make gender the primary qualification for board membership will inevitably lead to less experienced private sector boards. That is exactly what happened when Norway adopted a nationwide corporate gender quota.” 挪威是“把性别当首要资格→董事会经验下降”的实证；第九段又指出合格女性人才池并未同步扩大。C 项 “the entry of unqualified candidates into the board” 是对 less experienced / without increasing the pool of qualified women 的合理概括。",
     "A 项“低估精英女性作用”与 “the same elite women scoop up multiple seats” 相反；B 项“反对女性参与董事会”偷换概念，作者反对的是配额手段而非女性任职本身；D 项“劳资关系紧张”全文未提。"),
    (35, "推理题", "Which of the following can be inferred from the text?",
     ["Women's need in employment should be considered.",
      "Feasibility should be a prime concern in policymaking.",
      "Everyone should try hard to promote social justice.",
      "Major social issues should be the focus of legislation."], "B",
     "串联全文论据：配额可能违宪（第四、五段）、无政府干预时女性董事比例已在增长（第六、七段）、强行配额反致经验不足与“金裙子”现象（第八、九段）、末段总结 “make their sponsors feel good but do little to help average women”。作者反复以“是否真能奏效、是否带来反效果”评判政策，故可推出制定政策应把可行性/实效放在首位，B 项正确。",
     "A 项“应考虑女性就业需求”答非所问，全文聚焦董事配额而非一般就业需求；C 项“人人都应促进社会公正”过度推断且偏离作者对齐次政策的怀疑态度；D 项“重大社会问题应成为立法重点”偷换议题，作者反对的是该配额的无效，而非认为性别平等不够重大。"),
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
    ("diversity mandate", "n.", "多元化强制规定", "Progressives often support diversity mandates."),
    ("level the playing field", "phr.", "创造公平竞争环境", "The reform aims to level the playing field."),
    ("virtue-signaling", "n.", "美德信号（表姿态而不解决实际）", "Critics call the policy mere virtue-signaling."),
    ("gender parity", "n.", "性别均等", "The bill seeks gender parity on boards."),
    ("a case in point", "phr.", "一个典型例证", "This scandal is a case in point."),
    ("impose quotas", "v.", "强制实行配额", "The state proposed imposing government quotas."),
    ("set aside", "v.", "留出，拨出", "The board set aside half the seats for women."),
    ("unconstitutional", "adj.", "违宪的", "The governor admitted the law might be unconstitutional."),
    ("frown on", "v.", "不赞成，皱眉", "The court frowns on sex-based classifications."),
    ("equal protection", "n.", "（宪法）平等保护", "The law violates the guarantee of equal protection."),
    ("mirror", "v.", "反映，与……一致", "Board composition does not mirror the population."),
    ("interference", "n.", "干预，干涉", "The share rose without government interference."),
    ("qualified", "adj.", "合格的，有资格的", "The pool of qualified women remained small."),
    ("scoop up", "v.", "一举揽取，抢先获得", "The same elite women scoop up multiple seats."),
    ("self-serving", "adj.", "自利的，假公济私的", "The measures are largely self-serving."),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 2 段", "A pair of bills sponsored by Massachusetts state Senator Jason Lewis and House Speaker Pro Tempore Patricia Haddad, to ensure \"gender parity\" on boards and commissions, provides a case in point.",
     "主干为 A pair of bills provides a case in point；sponsored by... 为过去分词短语作后置定语修饰 bills；to ensure \"gender parity\"... 为不定式作目的状语，被插入语分隔在 sponsored 短语与谓语之间，造成主干识别困难；on boards and commissions 作 parity 的后置定语。"),
    ("第 9 段", "Writing in The New Republic, Alice Lee notes that increasing the number of opportunities for board membership without increasing the pool of qualified women to serve on such boards has led to a \"golden skirt\" phenomenon, where the same elite women scoop up multiple seats on a variety of boards.",
     "主干为 Alice Lee notes that...；Writing in The New Republic 为现在分词短语作状语；that 宾语从句的主语是动名词短语 increasing... without increasing...，谓语为 has led to；to serve on such boards 为不定式作定语修饰 women；where 引导非限定性定语从句修饰 phenomenon，其中 where 相当于 in which。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-23.html">上一篇真题（2020 Text 2）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
