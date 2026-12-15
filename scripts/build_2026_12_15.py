#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-15（第 13 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-15"
ISSUE = 13
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Quiet Ethics of Attention／注意力的朴素伦理"
ENTRIES = [
    ("We live in an age that mistakes what <strong>excites</strong> us for what matters, in which a <strong>furious</strong> headline can <strong>appal</strong> us into a <strong>restless</strong> scroll before we have decided what we think.",
     "我们生活在一个把令我们兴奋的东西误认作重要之物的时代：一条暴怒的标题能在我们想清楚自己真正想法之前，就把我们震得烦躁地刷屏。",
     "excite = vt. 使激动；furious = adj. 暴怒的；appal = vt. 使惊骇；restless = adj. 坐立不安的"),
    ("True <strong>compassion</strong> is less a glorious instinct than a discipline, one that asks us to stay with the slow, unglamorous labour of caring long after the feeling has passed.",
     "真正的同情与其说是辉煌的本能，不如说是一门修行：它要求我们在情绪过去很久之后，仍坚持那种缓慢而不光鲜的照料劳动。",
     "compassion = n. 同情"),
    ("Consider the <strong>refugee</strong> who arrives in our <strong>region</strong> with nothing: her <strong>anguish</strong> is not a <strong>possibility</strong> to be debated but a <strong>necessity</strong> we are asked to answer.",
     "想想那位空手来到我们地区的难民：她的极度痛苦不是一个可供辩论的可能性，而是我们被要求回应的必然。",
     "refugee = n. 难民；region = n. 地区；anguish = n. 极度痛苦；possibility = n. 可能性；necessity = n. 必然、必需"),
    ("It is <strong>dubious</strong> to suppose that an <strong>orphan</strong>’s silence, a <strong>widow</strong>’s <strong>void</strong>, or a failed marriage can be classified and filed away like a <strong>transaction</strong>.",
     "设想一个孤儿的沉默、一位寡妇的空虚、一场失败的婚姻可以被像一笔交易那样分类归档，是可疑的。",
     "dubious = adj. 可疑的；orphan = n. 孤儿；widow = n. 寡妇；void = n. 空虚；transaction = n. 交易"),
    ("What the <strong>passerby</strong> offers is <strong>pleasant</strong> and <strong>private</strong>, seldom dramatic; the true <strong>heroine</strong> of these quiet dramas is whoever stays awake to another person’s <strong>dread</strong>.",
     "路人给出的东西愉快而私人，很少戏剧化；这些安静剧目真正的主角，是那个对他人的恐惧保持清醒的人。",
     "passerby = n. 路人；pleasant = adj. 愉快的；private = adj. 私人的；heroine = n. 女主角；dread = n. 恐惧"),
    ("Were we to <strong>possess</strong> the <strong>potential</strong> to see a stranger as <strong>kin</strong>, the <strong>acquisition</strong> of such a habit would <strong>require</strong> more than a classical education in sympathy.",
     "倘若我们拥有把陌生人视为亲属的潜力，那么获得这样一种习惯，需要的将不止是古典式的同情教育。",
     "possess = vt. 拥有；potential = n. 潜力；kin = n. 亲属；acquisition = n. 获得；require = vt. 需要"),
    ("The <strong>landlord</strong> who <strong>deprives</strong> a <strong>tenant</strong> of heat, the comrade who <strong>disgusts</strong> us by flushing a lie down the plastic pipe of a group chat — both are failures of character, not of law.",
     "剥夺房客暖气的房东、用群聊那根塑料管道把一个谎言冲走而令我们厌恶的同志——两者都是品格的失败，而非法律的失败。",
     "landlord = n. 房东；deprive = vt. 剥夺；tenant = n. 房客；disgust = vt. 使厌恶"),
    ("Such <strong>disgust</strong> is not weakness; it is the honest response that decency <strong>dismays</strong> us into when a <strong>monopoly</strong> of noise crowds it out.",
     "这样的厌恶并非软弱；当体面被噪音的垄断挤走时，它会把我们震入沮丧，而这正是一种诚实的反应。",
     "disgust = n. 厌恶；dismay = vt. 使失望、使沮丧；monopoly = n. 垄断"),
    ("A <strong>lyric</strong> can reveal more about a <strong>neighborhood</strong> than a stack of official reports, because the texture of ordinary lives resists the neat grids of a spreadsheet.",
     "一首抒情诗比一摞官方报告更能揭示一个社区，因为日常生活的质感抗拒电子表格那整齐的方格。",
     "lyric = n. 抒情诗；neighborhood = n. 社区"),
    ("Only when we treat attention as a <strong>requirement</strong> of justice, not an optional extra in an otherwise busy life, does a crowd of strangers become a <strong>fellowship</strong> worth belonging to.",
     "只有当我们把注意力视为正义的必要条件，而非忙碌生活中可有可无的附加物，一群陌生人才成为一个值得归属的共同体。",
     "requirement = n. 必要条件；fellowship = n. 团体、友谊"),
]

BREAKDOWNS = [
    ("[L1] what 引导名词性从句 + in which 定语从句 + before 时间状语",
     "We live in an age that mistakes what excites us for what matters.",
     "that mistakes... 为定语从句修饰 age；what excites us 与 what matters 为两个 what 引导的宾语从句，作 mistakes 的宾语；in which... 为介词 + 关系代词引导的定语从句；before 引导时间状语从句。",
     "我们生活在一个把令我们兴奋的东西误认作重要之物的时代；暴怒的标题在我们想清楚之前就把我们震得烦躁刷屏。"),
    ("[L2] less...than... 比较结构 + 同位语 + 定语从句 + 时间状语",
     "True compassion is less a glorious instinct than a discipline.",
     "less A than B 构成比较结构；one 为 discipline 的同位语；that asks us to stay... 为定语从句修饰 one；long after the feeling has passed 为时间状语。",
     "真正的同情与其说是辉煌的本能，不如说是一门修行——要求我们在情绪过去很久后仍坚持缓慢的照料劳动。"),
    ("[L3] 定语从句 + 冒号 + not...but... 并列 + 省略关系词的定语从句",
     "Her anguish is not a possibility to be debated but a necessity we are asked to answer.",
     "who arrives in our region with nothing 为定语从句修饰 refugee；冒号后为主句；not...but... 连接并列表语；to be debated 为不定式作定语；we are asked to answer 为省略关系词的定语从句修饰 necessity。",
     "想想空手来到我们地区的难民：她的痛苦不是可辩论的可能性，而是我们必须回应的必然。"),
    ("[L4] It is + adj. + to do 形式主语句 + that 宾语从句 + 并列主语 + 被动",
     "It is dubious to suppose that an orphan’s silence can be classified and filed away.",
     "It 为形式主语，to suppose 为真正主语；that 引导宾语从句；从句中三个并列名词短语作主语；can be classified and filed away 为并列被动谓语；like a transaction 为介词短语作状语。",
     "认为孤儿的沉默、寡妇的空虚等可以被像交易那样分类归档，是可疑的。"),
    ("[L5] what 主语从句 + 分号并列 + whoever 表语从句",
     "What the passerby offers is pleasant and private; the true heroine is whoever stays awake to another person’s dread.",
     "What 引导名词性从句作主语；pleasant and private 为并列表语；分号连接并列分句；whoever 引导名词性从句作表语；stays awake to... 为谓语部分。",
     "路人给出的东西愉快而私人；这些安静剧目真正的主角，是对他人恐惧保持清醒的人。"),
    ("[L6] Were 虚拟条件倒装 + 不定式作定语 + 动名词短语作主语",
     "Were we to possess the potential to see a stranger as kin, the acquisition of such a habit would require more.",
     "Were we to possess 为省略 if 的虚拟条件倒装，主句用 would require；to see a stranger as kin 为不定式作定语修饰 potential；of such a habit 为介词短语作定语修饰 acquisition；more than 引出比较对象。",
     "倘若我们拥有把陌生人视为亲属的潜力，获得这种习惯将需要的远不止古典式的同情教育。"),
    ("[L7] 两个定语从句 + 破折号列举 + 介词短语作状语 + 省略并列",
     "The landlord who deprives a tenant of heat and the comrade who disgusts us are failures of character.",
     "who deprives... 与 who disgusts... 为两个定语从句；by flushing... 为介词 + 动名词作方式状语；破折号后 both 为同位语总结前文；not of law 为省略的并列成分。",
     "剥夺房客暖气的房东、用谎言令我们厌恶的同志——两者都是品格的失败，而非法律的失败。"),
    ("[L8] 分号并列 + that 定语从句 + when 时间状语 + 过去分词短语",
     "Such disgust is not weakness; it is the honest response that decency dismays us into.",
     "分号连接并列分句；that decency dismays us into 为定语从句修饰 response；when 引导时间状语从句；of noise 为介词短语作定语修饰 monopoly；crowds it out 为谓语 + 宾补。",
     "这样的厌恶并非软弱；当体面被噪音的垄断挤走时，它会把我们震入沮丧，这是诚实的反应。"),
    ("[L9] 比较结构 + because 原因状语 + 介词短语作定语",
     "A lyric can reveal more about a neighborhood than a stack of official reports.",
     "more...than... 构成比较状语；about a neighborhood 为介词短语作状语；because 引导原因状语从句；of ordinary lives 为介词短语作定语；resists 为谓语。",
     "一首抒情诗比一摞官方报告更能揭示一个社区，因为日常生活的质感抗拒电子表格整齐的方格。"),
    ("[L10] Only + 状语置于句首的部分倒装 + 省略并列 + 形容词短语作后置定语",
     "Only when we treat attention as a requirement of justice does a crowd of strangers become a fellowship.",
     "Only when... 置于句首引起部分倒装（does a crowd become）；as a requirement of justice 为介词短语作宾补；not an optional extra 为省略的并列成分；worth belonging to 为形容词短语作后置定语。",
     "只有当我们把注意力视为正义的必要条件，一群陌生人才成为值得归属的共同体。"),
]

BASE = {"excites": "excite", "deprives": "deprive", "disgusts": "disgust",
        "dismays": "dismay", "disgust": "disgust"}

IN_SENTENCE = {}
for en, zh, note in ENTRIES:
    for item in note.split("；"):
        if "=" in item:
            k, v = item.split("=", 1)
            IN_SENTENCE[BASE.get(k.strip(), k.strip())] = v.strip()
    for w in re.findall(r"<strong>(.*?)</strong>", en):
        IN_SENTENCE.setdefault(BASE.get(w, w), "见文中加粗处")

IPA = {
    "heroine": "/ˈherəʊɪn/", "landlady": "/ˈlændiːdʒi/", "tenant": "/ˈtenənt/", "comrade": "/ˈkɒmreɪd/",
    "passerby": "/ˌpɑːsəˈbaɪ/", "refugee": "/ˌrefjuˈdʒiː/", "maiden": "/ˈmeɪdn/", "fellowship": "/ˈfeləʊʃɪp/",
    "icon": "/ˈaɪkɒn/", "sibling": "/ˈsɪblɪŋ/", "hostage": "/ˈhəʊstɪdʒ/", "kin": "/kɪn/",
    "orphan": "/ˈɔːfn/", "widow": "/ˈwɪdəʊ/", "landlord": "/ˈlændlɔːd/", "marital": "/ˈmærɪtl/",
    "gorgeous": "/ˈɡɔːdʒəs/", "jolly": "/ˈdʒɒli/", "rejoice": "/rɪˈdʒɔɪs/", "glorious": "/ˈɡlɔːriəs/",
    "torment": "/ˈtɔːment/", "anguish": "/ˈæŋɡwɪʃ/", "appal": "/əˈpɔːl/", "stun": "/stʌn/",
    "terrify": "/ˈterɪfaɪ/", "dread": "/dred/", "disgust": "/dɪsˈɡʌst/", "foul": "/faʊl/",
    "flush": "/flʌʃ/", "relish": "/ˈrelɪʃ/", "compassion": "/kəmˈpæʃn/", "pathetic": "/pəˈθetɪk/",
    "lyric": "/ˈlɪrɪk/", "awe": "/ɔː/", "restless": "/ˈrestləs/", "void": "/vɔɪd/",
    "dismay": "/dɪsˈmeɪ/", "dubious": "/ˈdjuːbiəs/", "furious": "/ˈfjʊəriəs/", "excite": "/ɪkˈsaɪt/",
    "region": "/ˈriːdʒən/", "directly": "/dəˈrektli/", "acquisition": "/ˌækwɪˈzɪʃn/", "requirement": "/rɪˈkwaɪəmənt/",
    "range": "/reɪndʒ/", "require": "/rɪˈkwaɪə(r)/", "publication": "/ˌpʌblɪˈkeɪʃn/", "possess": "/pəˈzes/",
    "approval": "/əˈpruːvl/", "private": "/ˈpraɪvət/", "deprive": "/dɪˈpraɪv/", "expression": "/ɪkˈspreʃn/",
    "potential": "/pəˈtenʃl/", "possibility": "/ˌpɒsəˈbɪləti/", "composition": "/ˌkɒmpəˈzɪʃn/", "position": "/pəˈzɪʃn/",
    "explosion": "/ɪkˈspləʊʒn/", "pleasant": "/ˈpleznt/", "monopoly": "/məˈnɒpəli/", "plastic": "/ˈplæstɪk/",
    "classify": "/ˈklæsɪfaɪ/", "plant": "/plɑːnt/", "explanation": "/ˌekspləˈneɪʃn/", "recovery": "/rɪˈkʌvəri/",
    "discovery": "/dɪˈskʌvəri/", "discover": "/dɪˈskʌvə(r)/", "conclusion": "/kənˈkluːʒn/", "exception": "/ɪkˈsepʃn/",
    "classical": "/ˈklæsɪkl/", "exciting": "/ɪkˈsaɪtɪŋ/", "necessity": "/nəˈsesəti/", "necessary": "/ˈnesəsəri/",
    "neighborhood": "/ˈneɪbəhʊd/", "biology": "/baɪˈɒlədʒi/", "parallel": "/ˈpærəlel/", "transaction": "/trænˈzækʃn/",
    "automation": "/ˌɔːtəˈmeɪʃn/", "peculiar": "/pɪˈkjuːliə(r)/", "physical": "/ˈfɪzɪkl/", "actual": "/ˈæktʃuəl/",
}
EXAMPLE = {
    "heroine": "The heroine of the novel wins our sympathy.", "landlady": "The landlady knocked on my door.",
    "tenant": "The tenant paid the rent on time.", "comrade": "He greeted his old comrade warmly.",
    "passerby": "A passerby helped the old man cross.", "refugee": "The refugee told us her story.",
    "maiden": "It was her maiden voyage.", "fellowship": "A fellowship of scholars gathered there.",
    "icon": "She became a cultural icon.", "sibling": "He has one sibling at home.",
    "hostage": "The hostage was finally released.", "kin": "She is my nearest kin.",
    "orphan": "The orphan was cared for by relatives.", "widow": "The widow lived alone for years.",
    "landlord": "The landlord fixed the broken heater.", "marital": "They sought marital advice.",
    "gorgeous": "The sunset was absolutely gorgeous.", "jolly": "He is a jolly old man.",
    "rejoice": "They rejoiced at the good news.", "glorious": "It was a glorious morning.",
    "torment": "The memory was a constant torment.", "anguish": "She cried out in anguish.",
    "appal": "The violence appalled the whole country.", "stun": "The sudden news stunned everyone.",
    "terrify": "The thunder terrified the little boy.", "dread": "He looked at the exam with dread.",
    "disgust": "She felt disgust at the cruel remark.", "foul": "The room had a foul smell.",
    "flush": "His cheeks flushed with embarrassment.", "relish": "She ate the meal with relish.",
    "compassion": "He treated the poor with compassion.", "pathetic": "It was a pathetic excuse.",
    "lyric": "She wrote lyric poetry.", "awe": "They watched the mountains in awe.",
    "restless": "He had a restless night.", "void": "She felt a void after he left.",
    "dismay": "To our dismay, the show was cancelled.", "dubious": "The claim sounds rather dubious.",
    "furious": "He was furious about the delay.", "excite": "The news excited the whole town.",
    "region": "This region is famous for its wine.", "directly": "She spoke directly to the manager.",
    "acquisition": "The acquisition of skill takes time.", "requirement": "It is a legal requirement.",
    "range": "The prices range from five to fifty.", "require": "This job requires great patience.",
    "publication": "The publication won wide praise.", "possess": "He possesses remarkable talent.",
    "approval": "The plan won official approval.", "private": "This is a private conversation.",
    "deprive": "The storm deprived us of power.", "expression": "Her expression changed suddenly.",
    "potential": "The young player has great potential.", "possibility": "There is a possibility of rain.",
    "composition": "The composition of the team is balanced.", "position": "He applied for a new position.",
    "explosion": "There was a loud explosion downtown.", "pleasant": "We had a pleasant conversation.",
    "monopoly": "The firm holds a near monopoly.", "plastic": "The bottle is made of plastic.",
    "classify": "We classify the books by subject.", "plant": "They plant trees every spring.",
    "explanation": "He gave a clear explanation.", "recovery": "She made a full recovery.",
    "discovery": "The discovery changed everything.", "discover": "Scientists discovered a new species.",
    "conclusion": "He came to a firm conclusion.", "exception": "There is one exception to the rule.",
    "classical": "She enjoys classical music.", "exciting": "It was an exciting match.",
    "necessity": "Water is a basic necessity.", "necessary": "It is necessary to rest.",
    "neighborhood": "He lives in a quiet neighborhood.", "biology": "She studies biology at university.",
    "parallel": "The two stories run parallel.", "transaction": "The transaction was completed online.",
    "automation": "Automation transformed the factory.", "peculiar": "He has a peculiar habit.",
    "physical": "He is in good physical shape.", "actual": "The actual cost was much higher.",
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
    "PREV_LINK": '<a href="2026-12-14.html">上一期（第 12 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2020 英语（一）Text 1 ----------------
YEAR = "2020"
QTYPE = "细节题 ×2 / 推理题 / 例证题 / 态度题"
SOURCE = "2020 考研英语（一）Text 1 · 第 21–25 题"
TITLE = "英国“文化之城”提议：荣誉背后，什么才是真正的成功？"
PARAS = [
    ("A group of Labour MPs, among them Yvette Cooper, are bringing in the new year with a call to institute a UK “town of culture” award. The proposal is that it should sit alongside the existing city of culture title, which was held by Hull in 2017 and has been awarded to Coventry for 2021. Cooper and her colleagues argue that the success of the crown for Hull, where it brought in £220m of investment and an avalanche of arts, ought not to be confined to cities. Britain’s towns, it is true, are not prevented from applying, but they generally lack the resources to put together a bid to beat their bigger competitors. A town of culture award could, it is argued, become an annual event, attracting funding and creating jobs.",
     "一群工党议员（其中有伊薇特·库珀）在新年伊始呼吁设立英国的“文化之城”奖。提议是让它与现有的“文化之城”称号并列——该称号 2017 年由赫尔获得，2021 年授予考文垂。库珀及其同事认为，赫尔摘冠的成功（它为当地带来 2.2 亿英镑投资和大量艺术活动）不应仅限于城市。诚然，英国城镇并未被禁止申请，但它们普遍缺乏资源，难以拿出足以击败更大竞争对手的投标。有人认为，“文化之城”奖可以成为一项年度活动，吸引资金并创造就业。"),
    ("Some might see the proposal as a booby prize for the fact that Britain is no longer able to apply for the much more prestigious title of European capital of culture, a sought-after award bagged by Glasgow in 1990 and Liverpool in 2008. A cynic might speculate that the UK is on the verge of disappearing into an endless fever of self-celebration in its desperation to reinvent itself for the post-Brexit world: after town of culture, who knows what will follow — village of culture? Suburb of culture? Hamlet of culture?",
     "有些人可能把这一提议视为安慰奖，因为英国已无法再申请声望高得多的“欧洲文化之都”称号——这个众人追捧的奖项曾于 1990 年由格拉斯哥、2008 年由利物浦摘得。愤世者或许会揣测：英国正濒临陷入无休止的自我庆祝狂热，绝望地为脱欧后的世界重塑形象——继“文化之城”之后，谁知道接下来会是什么？文化之村？文化之郊？文化小村？"),
    ("It is also wise to recall that such titles are not a cure-all. A badly run “year of culture” washes in and out of a place like the tide, bringing prominence for a spell but leaving no lasting benefits to the community. The really successful holders of such titles are those that do a great deal more than fill hotel bedrooms and bring in high-profile arts events and good press for a year. They transform the aspirations of the people who live there; they nudge the self-image of the city into a bolder and more optimistic light.",
     "谨记这类称号并非万灵药也是明智的。一场运作糟糕的“文化之年”会像潮水般在一个地方涨退，带来一时显赫，却给社区留不下持久益处。这类称号真正成功的持有者，是那些远不止于填满酒店客房、引进高调艺术活动、赢得一年好媒体的人。他们改变了当地居民的抱负，把城市的自我形象推向更大胆、更乐观的方向。"),
    ("It is hard to get right, and requires a remarkable degree of vision, as well as cooperation between city authorities, the private sector, community groups and cultural organizations. But it can be done: Glasgow’s year as European capital of culture can certainly be seen as one of a complex series of factors that have turned the city into the powerhouse of art, music and theatre that it remains today.",
     "要做好这件事很难，既需要非凡的远见，也需要城市当局、私营部门、社区团体与文化组织之间的合作。但这是可以做到的：格拉斯哥作为欧洲文化之都的那一年，无疑可被视为一系列复杂因素之一，正是这些因素把这座城市变成了如今艺术、音乐与戏剧的强劲中心。"),
    ("A “town of culture” could be not just about the arts but about honouring a town’s peculiarities — helping sustain its high street, supporting local facilities and above all celebrating its people and turn it into action.",
     "“文化之城”可以不仅关乎艺术，还关乎尊重一座城镇的独特性——帮助维持其商业街、支持当地设施，最重要的是赞美它的人民，并把这一切转化为行动。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (21, "细节题", "Cooper and her colleagues argue that a “town of culture” award could ______.",
     ["consolidate the town-city ties in Britain.", "promote cooperation among Britain’s towns.",
      "increase the economic strength of Britain’s towns.", "focus Britain’s limited resources on cultural events."], "C",
     "定位第一段末句：“A town of culture award could, it is argued, become an annual event, attracting funding and creating jobs”。“attracting funding and creating jobs”（吸引资金、创造就业）同义替换为 “increase the economic strength”（增强经济实力）。",
     "A 项“巩固城乡联系”、B 项“促进城镇间合作”文中均未提及；D 项“把有限资源集中于文化活动”曲解原意，原文说的是该奖能带来资金与就业，而非集中资源。"),
    (22, "推理题", "According to Paragraph 2, the proposal might be regarded by some as ______.",
     ["a sensible compromise.", "a self-deceiving attempt.", "an eye-catching bonus.", "an inaccessible target."], "B",
     "定位第二段：“booby prize”（安慰奖）、“an endless fever of self-celebration in its desperation to reinvent itself for the post-Brexit world”，以及 “village of culture? Suburb of culture? Hamlet of culture?” 的连环反问。可见一些人视之为自欺欺人的举动，B 项 “a self-deceiving attempt” 正是 “self-celebration” 的同义替换。",
     "A 项“明智的妥协”、C 项“惹眼的红利”与原文负面语气相反；D 项“不可企及的目标”文中未强调难以企及，而是讽刺英国自我陶醉。"),
    (23, "细节题", "The author suggests that a title holder is successful only if it ______.",
     ["endeavours to maintain its image.", "meets the aspirations of its people.",
      "brings its local arts to prominence.", "commits to its long-term growth."], "D",
     "定位第三段：“A badly run ‘year of culture’ ... leaving no lasting benefits to the community”，“The really successful holders ... do a great deal more than fill hotel bedrooms and bring in high-profile arts events and good press for a year”。可见真正的成功在于带来持久益处，D 项 “commits to its long-term growth” 为同义替换。",
     "A 项“维护形象”、C 项“让本地艺术凸显”恰是作者所说的一年热闹，不足以称成功；B 项“满足人民愿望”偷换概念——原文是 “transform the aspirations”（改变抱负），而非满足。"),
    (24, "例证题", "Glasgow is mentioned in Paragraph 3 to present ______.",
     ["a contrasting case.", "a supporting example.", "a background story.", "a related topic."], "B",
     "定位第四段：“But it can be done: Glasgow’s year as European capital of culture can certainly be seen as one of a complex series of factors that have turned the city into the powerhouse of art, music and theatre”。But 后作正面转折，以格拉斯哥为“能做到”的成功范例支撑论点，故为 “a supporting example”（注：此段在部分版本编为第 3 段）。",
     "A 项“反例”与 “But it can be done” 的正面语气相悖；C 项“背景故事”、D 项“相关话题”均未体现其论证功能。格拉斯哥虽在第二段作为往届得主出现，但本题问的是其作为例证的写作目的。"),
    (25, "态度题", "What is the author’s attitude towards the proposal?",
     ["Skeptical.", "Objective.", "Favourable.", "Critical."], "C",
     "通观全文：作者先客观介绍提议，第二段借“一些人”“愤世者”之口表达质疑，但第四段承认 “it can be done”，末段更以 “could be not just about the arts but about honouring a town’s peculiarities ... celebrating its people and turn it into action” 作积极展望。整体对提议持赞许态度，故选 “Favourable”。",
     "A 项“怀疑”、D 项“批判”只是转述他人的观点，并非作者态度；B 项“客观”虽文中确有客观陈述，但结尾明确表达支持，故 C 更贴合作者倾向。"),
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
    ("institute", "v.", "设立，创立", "They called to institute a new award."),
    ("booby prize", "n.", "安慰奖，聊胜于无的奖品", "He saw the offer as a booby prize."),
    ("sought-after", "adj.", "广受欢迎的，争相获取的", "It is a highly sought-after title."),
    ("cynic", "n.", "愤世嫉俗者", "A cynic might disagree."),
    ("on the verge of", "phr.", "濒临，即将", "The firm is on the verge of collapse."),
    ("cure-all", "n.", "万灵药", "The award is no cure-all."),
    ("prominence", "n.", "显赫，突出", "The event brought temporary prominence."),
    ("aspiration", "n.", "抱负，渴望", "It transformed local aspirations."),
    ("nudge", "v.", "轻推，逐步引导", "They nudged the city’s image upward."),
    ("powerhouse", "n.", "强劲中心，动力源", "It became a powerhouse of the arts."),
    ("peculiarity", "n.", "独特性，特点", "The award honours local peculiarities."),
    ("high street", "n.", "商业街", "The scheme helps sustain the high street."),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 1 段末句", "A town of culture award could, it is argued, become an annual event, attracting funding and creating jobs.",
     "主干为 A town of culture award could become an annual event；it is argued 为插入语；attracting funding and creating jobs 为两个并列的现在分词短语作结果状语。"),
    ("第 3 段第 3 句", "The really successful holders of such titles are those that do a great deal more than fill hotel bedrooms and bring in high-profile arts events and good press for a year.",
     "主干为 The really successful holders are those；of such titles 为介词短语作定语；that do a great deal more 为定语从句修饰 those；than fill... and bring... 为比较结构中的并列动词原形。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-14.html">上一篇真题（2019 Text 4）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
