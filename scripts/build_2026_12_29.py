#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-29（第 20 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-29"
ISSUE = 20
VOCAB = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory", "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
assert ENTRY["date"] == DATE and ENTRY["issue"] == ISSUE
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Quiet Rank of Work／职业称谓里隐形的等级"

ENTRIES = [
    ("When a <strong>chairperson</strong> replaces a chairman, or a <strong>salesperson</strong> displaces a salesman, the <strong>transition</strong> looks altogether symbolic; yet language, as every <strong>broker</strong> of reputations knows, quietly redraws the <strong>fabric</strong> of respect long before any pay slip changes.",
     "当「主席」取代「主席先生」、「销售员」取代「推销郎」，这种称谓上的过渡看似全然只是象征；然而，正如每一位经营声誉的经纪人所深知，语言早在任何工资单变动之前，就已悄然重绘了尊重的质地。",
     "chairperson = n. 主席；salesperson = n. 销售员；transition = n. 过渡、转变；broker = n. 经纪人；fabric = n. 结构、质地（原义织物）"),
    ("It is not the <strong>diploma</strong> on the wall or the white <strong>collar</strong> at the throat that fixes a worker's standing; it is the unspoken <strong>criterion</strong> by which one <strong>vocation</strong> is ranked above another, a <strong>factor</strong> that no <strong>spokesman</strong> for the ministry cares to <strong>declare</strong> aloud.",
     "决定一名劳动者地位的，并非墙上的文凭或颈间的白领，而是一条心照不宣的准则——它把一种职业排在另一种之上；这是任何部门发言人都无意公开言明的因素。",
     "diploma = n. 文凭、毕业证书；collar = n. 衣领（white collar 白领）；criterion = n. 准则、标准；vocation = n. 职业；factor = n. 因素；spokesman = n. 发言人；declare = vt. 宣称、言明"),
    ("A <strong>technician</strong> who restores the lights at midnight, an <strong>electrician</strong> summoned in a storm, a <strong>typist</strong> whose <strong>overtime</strong> holds a filing cabinet together: none of them appears in the glossy brochure, though the <strong>peasant</strong> whose harvests <strong>nourish</strong> the city is praised as a symbol.",
     "午夜让灯火重明的技师、暴风雨中被召来的电工、靠加班把档案柜维系成形的打字员：他们没有一个出现在光鲜的宣传册里，倒是那位用收成养活城市的农民，被当作象征在那里受到赞颂。",
     "technician = n. 技师、技术员；electrician = n. 电工；typist = n. 打字员；overtime = n. 加班；peasant = n. 农民；nourish = vt. 滋养、养活"),
    ("<strong>Genuine</strong> <strong>autonomy</strong>, the kind that <strong>inspires</strong> a <strong>barber</strong> or a <strong>grocer</strong> to raise a shutter at dawn, is seldom granted to those who <strong>toil</strong> inside an <strong>enormous</strong> <strong>bureaucracy</strong>, where even a <strong>cop</strong> on the beat must answer to a form.",
     "真正意义上的自主——那种能激励理发师或杂货商在黎明拉开卷帘门的自主——很少给予那些在庞大官僚机构里辛勤劳作的人；在那里，即便街角的警察也得向一张表格交差。",
     "genuine = adj. 真正的；autonomy = n. 自主权；inspire = vt. 激励（文中 inspires）；barber = n. 理发师；grocer = n. 杂货商；toil = vi. 辛勤劳作；enormous = adj. 庞大的；bureaucracy = n. 官僚机构；cop = n. 警察"),
    ("Rarely does a <strong>priest</strong> or a <strong>deputy</strong> mayor ask why the <strong>excuse</strong> of “market forces” is allowed to <strong>dominate</strong> a <strong>domestic</strong> argument about dignity.",
     "很少有一位牧师或副市长会追问：为何「市场力量」这一借口得以主宰一场本应关乎尊严的国内辩论。",
     "priest = n. 牧师、神父；deputy = n. 副职（deputy mayor 副市长）；excuse = n. 借口；dominate = vt. 支配、主宰；domestic = adj. 国内的、本土的"),
    ("Their <strong>schedule</strong> fixed by a distant office, their names absent from the caption beneath every official photograph, such workers learn to cooperate with a system that rewards only the visible few.",
     "作息由遥远的办公室排定，名字从每张官方照片的说明里缺席——这样的劳动者学会了与一个只奖赏少数显眼者的体制合作。",
     "schedule = n. 日程、时间表"),
    ("Were a <strong>veteran</strong> nurse to complain publicly, the ministry would call it an isolated case, and the phrase itself would do the silencing.",
     "倘若一位资深护士公开抱怨，部里便会称其为「个案」，而这个词本身便完成了消音。",
     "veteran = n. 老手、资深者（veteran nurse 资深护士）"),
    ("What the brochure sells as a vocation is, in truth, a quiet bargain: prestige is paid in place of wages, and gratitude in place of rest.",
     "宣传册所兜售的「职业」，说到底是笔无声的交易：用声望支付工资，用感激抵扣休息。",
     "本句为总结句，无新增目标词；vocation 已见上文第二句"),
    ("Only when the office empties at midnight does the true <strong>extent</strong> of the bargain appear, with the typist still at her desk and the grocer counting the till.",
     "只有当午夜办公室空下来，这笔交易的真实程度才显现出来：打字员仍伏在案前，杂货商还在清点钱柜。",
     "extent = n. 程度、范围"),
    ("To praise such work is not to print new titles on old doors, but to pay for the rest that titles have long denied.",
     "赞美这样的劳动，不是在旧门上印新头衔，而是为那些头衔长期赖掉的休息付账。",
     "本句为收束句，无新增目标词；titles 呼应前文的称谓与头衔"),
]

BREAKDOWNS = [
    ("[L1] When 时间状语从句（or 并列）+ as 非限定性定语从句作插入语 + before 时间状语从句",
     "When a chairperson replaces a chairman, or a salesperson displaces a salesman, the transition looks altogether symbolic; yet language, as every broker of reputations knows, quietly redraws the fabric of respect long before any pay slip changes.",
     "分号前为主句 the transition looks altogether symbolic，looks 为系动词，altogether symbolic 作表语；When 引导时间状语从句，内含 or 连接的两个并列分句。分号后 yet language quietly redraws the fabric of respect 为并列转折分句；as every broker of reputations knows 为 as 引导的非限定性定语从句，充当插入语，of reputations 为后置定语；long before any pay slip changes 为时间状语从句，long 修饰 before 从句。",
     "当「主席」取代「主席先生」、「销售员」取代「推销郎」，这种称谓上的过渡看似全然只是象征；然而，正如每一位经营声誉的经纪人所深知，语言早在任何工资单变动之前，就已悄然重绘了尊重的质地。"),
    ("[L2] it is...that... 强调句（前后两句）+ by which 定语从句 + 同位语 + that 定语从句",
     "It is not the diploma on the wall or the white collar at the throat that fixes a worker's standing; it is the unspoken criterion by which one vocation is ranked above another, a factor that no spokesman for the ministry cares to declare aloud.",
     "前一分句为 It is...that... 强调句型，强调主语 the diploma on the wall or the white collar at the throat，由 or 连接两个并列名词短语，谓语 fixes 可与靠近的 the white collar 一致；后一分句同属强调句，强调表语 the unspoken criterion。by which one vocation is ranked above another 为「介词 + which」引导的定语从句修饰 criterion（rank A above B 把 A 排在 B 之上）；a factor 为 the unspoken criterion 的同位语，that no spokesman for the ministry cares to declare aloud 为定语从句修饰 factor，care to do 意为「愿意/肯于做」。",
     "决定一名劳动者地位的，并非墙上的文凭或颈间的白领，而是一条心照不宣的准则——它把一种职业排在另一种之上；这是任何部门发言人都无意公开言明的因素。"),
    ("[L3] 冒号前三个并列名词短语总起 + who/whose 定语从句 + 过去分词后置定语 + though 让步状语从句",
     "A technician who restores the lights at midnight, an electrician summoned in a storm, a typist whose overtime holds a filing cabinet together: none of them appears in the glossy brochure, though the peasant whose harvests nourish the city is praised as a symbol.",
     "冒号前为三个并列名词短语，与后文代词 none of them 复指；who restores the lights at midnight 与 whose overtime holds a filing cabinet together 为限制性定语从句，分别修饰 technician 与 typist；summoned in a storm 为过去分词短语作后置定语修饰 electrician。主句为 none of them appears in the glossy brochure；though 引导让步状语从句，从句主干 the peasant is praised as a symbol，whose harvests nourish the city 为定语从句修饰 peasant。",
     "午夜让灯火重明的技师、暴风雨中被召来的电工、靠加班把档案柜维系成形的打字员：他们没有一个出现在光鲜的宣传册里，倒是那位用收成养活城市的农民，被当作象征在那里受到赞颂。"),
    ("[L4] 同位语（the kind that...）+ 被动语态 + who 定语从句 + where 非限定性定语从句",
     "Genuine autonomy, the kind that inspires a barber or a grocer to raise a shutter at dawn, is seldom granted to those who toil inside an enormous bureaucracy, where even a cop on the beat must answer to a form.",
     "主干为 Genuine autonomy is seldom granted to those who...，为被动语态；the kind that inspires a barber or a grocer to raise a shutter at dawn 为同位语，补充说明 autonomy，that 引导定语从句修饰 the kind，内含 inspire sb to do sth 结构；who toil inside an enormous bureaucracy 为定语从句修饰 those；where 引导非限定性定语从句修饰 bureaucracy，从句中 even a cop on the beat 为主语，on the beat 为后置定语，must answer to a form 作谓语。",
     "真正意义上的自主——那种能激励理发师或杂货商在黎明拉开卷帘门的自主——很少给予那些在庞大官僚机构里辛勤劳作的人；在那里，即便街角的警察也得向一张表格交差。"),
    ("[L5] 否定副词 Rarely 置于句首的部分倒装 + why 宾语从句 + 被动语态",
     "Rarely does a priest or a deputy mayor ask why the excuse of “market forces” is allowed to dominate a domestic argument about dignity.",
     "否定副词 Rarely 置于句首，主句用部分倒装 does a priest or a deputy mayor ask（正常语序为 a priest or a deputy mayor rarely asks）；why 引导宾语从句，从句主语 the excuse of “market forces” 后接被动谓语 is allowed to dominate，of “market forces” 为后置定语；about dignity 为介词短语作后置定语修饰 argument。",
     "很少有一位牧师或副市长会追问：为何「市场力量」这一借口得以主宰一场本应关乎尊严的国内辩论。"),
    ("[L6] 独立主格（名词 + 过去分词 / 名词 + 形容词短语）+ that 定语从句",
     "Their schedule fixed by a distant office, their names absent from the caption beneath every official photograph, such workers learn to cooperate with a system that rewards only the visible few.",
     "句首 Their schedule fixed by a distant office 与 their names absent from the caption beneath every official photograph 为两个独立主格结构，作原因状语，逻辑主语分别为 their schedule 与 their names，与主句主语 such workers 不同；主句为 such workers learn to cooperate with a system；that rewards only the visible few 为定语从句修饰 system，the visible few 为「the + 形容词」表示一类人；beneath every official photograph 为后置定语。",
     "作息由遥远的办公室排定，名字从每张官方照片的说明里缺席——这样的劳动者学会了与一个只奖赏少数显眼者的体制合作。"),
    ("[L7] Were...to do 省略 if 的虚拟条件倒装 + would + 并列分句",
     "Were a veteran nurse to complain publicly, the ministry would call it an isolated case, and the phrase itself would do the silencing.",
     "Were a veteran nurse to complain publicly 为省略 if 的虚拟条件倒装句（= If a veteran nurse were to complain publicly），表对将来的假设；主句 the ministry would call it an isolated case，it 指代抱怨一事，an isolated case 作宾语补足语；and 引出并列分句 the phrase itself would do the silencing，the phrase itself 为强调主语，do the silencing 意为「完成消音」。",
     "倘若一位资深护士公开抱怨，部里便会称其为「个案」，而这个词本身便完成了消音。"),
    ("[L8] What 主语从句 + 插入语 + 冒号后的省略并列被动",
     "What the brochure sells as a vocation is, in truth, a quiet bargain: prestige is paid in place of wages, and gratitude in place of rest.",
     "What the brochure sells as a vocation 为 What 引导的主语从句；is 为系动词，in truth 为插入语，a quiet bargain 为表语；冒号后作解释说明：prestige is paid in place of wages 与 gratitude (is paid) in place of rest 为并列结构，后一分句承前省略谓语 is paid；in place of 意为「代替、以……抵充」。",
     "宣传册所兜售的「职业」，说到底是笔无声的交易：用声望支付工资，用感激抵扣休息。"),
    ("[L9] Only + when 状语从句置于句首的部分倒装 + with 复合结构",
     "Only when the office empties at midnight does the true extent of the bargain appear, with the typist still at her desk and the grocer counting the till.",
     "Only when the office empties at midnight 为时间状语从句，Only 置于句首修饰状语从句，主句用部分倒装 does the true extent of the bargain appear（正常语序为 the true extent of the bargain appears）；of the bargain 为后置定语修饰 extent；with the typist still at her desk and the grocer counting the till 为 with 复合结构作伴随状语，内含 at her desk 作宾语补足语与现在分词短语 counting the till。",
     "只有当午夜办公室空下来，这笔交易的真实程度才显现出来：打字员仍伏在案前，杂货商还在清点钱柜。"),
    ("[L10] 不定式作主语 + 不定式作表语（not...but...）+ that 定语从句 + 现在完成时",
     "To praise such work is not to print new titles on old doors, but to pay for the rest that titles have long denied.",
     "To praise such work 为不定式短语作主语，is 为系动词，表语为 not...but... 连接的并列不定式 to print new titles on old doors 与 to pay for the rest；that titles have long denied 为定语从句修饰 the rest，have denied 为现在完成时，long 为副词修饰谓语；pay for 意为「为……付账」。",
     "赞美这样的劳动，不是在旧门上印新头衔，而是为那些头衔长期赖掉的休息付账。"),
]

BASE = {"inspires": "inspire"}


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
    "technician": "/tekˈnɪʃn/", "electrician": "/ɪˌlekˈtrɪʃn/", "mistress": "/ˈmɪstrəs/",
    "broker": "/ˈbrəʊkə(r)/", "fireman": "/ˈfaɪəmən/", "shepherd": "/ˈʃepəd/",
    "fisherman": "/ˈfɪʃəmən/", "sailor": "/ˈseɪlə(r)/", "witch": "/wɪtʃ/",
    "chairwoman": "/ˈtʃeəwʊmən/", "chairperson": "/ˈtʃeəpɜːsn/", "mentor": "/ˈmentɔː(r)/",
    "saleswoman": "/ˈseɪlzwʊmən/", "salesperson": "/ˈseɪlzpɜːsn/", "spokeswoman": "/ˈspəʊkswʊmən/",
    "sportswoman": "/ˈspɔːtswʊmən/", "stewardess": "/ˈstjuːədəs/", "overtime": "/ˈəʊvətaɪm/",
    "barber": "/ˈbɑːbə(r)/", "cop": "/kɒp/", "deputy": "/ˈdepjuti/",
    "maid": "/meɪd/", "priest": "/priːst/", "toil": "/tɔɪl/",
    "grocer": "/ˈɡrəʊsə(r)/", "typist": "/ˈtaɪpɪst/", "accountant": "/əˈkaʊntənt/",
    "attendant": "/əˈtendənt/", "peasant": "/ˈpeznt/", "spokesman": "/ˈspəʊksmən/",
    "sportsman": "/ˈspɔːtsmən/", "raid": "/reɪd/", "commonwealth": "/ˈkɒmənwelθ/",
    "bureaucracy": "/bjʊəˈrɒkrəsi/", "sovereign": "/ˈsɒvrɪn/", "socialism": "/ˈsəʊʃəlɪzəm/",
    "feudal": "/ˈfjuːdl/", "autonomy": "/ɔːˈtɒnəmi/", "royalty": "/ˈrɔɪəlti/",
    "majesty": "/ˈmædʒəsti/",
    "champion": "/ˈtʃæmpiən/", "criterion": "/kraɪˈtɪəriən/", "instant": "/ˈɪnstənt/",
    "summer": "/ˈsʌmə(r)/", "diploma": "/dɪˈpləʊmə/", "precious": "/ˈpreʃəs/",
    "cooperate": "/kəʊˈɒpəreɪt/", "emperor": "/ˈempərə(r)/", "volcano": "/vɒlˈkeɪnəʊ/",
    "vocation": "/vəʊˈkeɪʃn/", "astonish": "/əˈstɒnɪʃ/", "arrest": "/əˈrest/",
    "schedule": "/ˈʃedjuːl/", "altogether": "/ˌɔːltəˈɡeðə(r)/", "audience": "/ˈɔːdiəns/",
    "domestic": "/dəˈmestɪk/", "automobile": "/ˈɔːtəməbiːl/", "enormous": "/ɪˈnɔːməs/",
    "artificial": "/ˌɑːtɪˈfɪʃl/", "genuine": "/ˈdʒenjuɪn/", "mineral": "/ˈmɪnərəl/",
    "minister": "/ˈmɪnɪstə(r)/", "journal": "/ˈdʒɜːnl/", "veteran": "/ˈvetərən/",
    "transition": "/trænˈzɪʃn/", "nourish": "/ˈnʌrɪʃ/", "incident": "/ˈɪnsɪdənt/",
    "collar": "/ˈkɒlə(r)/", "celebrate": "/ˈselɪbreɪt/", "telescope": "/ˈtelɪskəʊp/",
    "background": "/ˈbækɡraʊnd/", "dominate": "/ˈdɒmɪneɪt/", "erupt": "/ɪˈrʌpt/",
    "inspire": "/ɪnˈspaɪə(r)/", "declare": "/dɪˈkleə(r)/", "miracle": "/ˈmɪrəkl/",
    "fabric": "/ˈfæbrɪk/", "excuse": "/ɪkˈskjuːs/", "extent": "/ɪkˈstent/",
    "factor": "/ˈfæktə(r)/",
}

EXAMPLE = {
    "technician": "The technician repaired the office printer.",
    "electrician": "An electrician rewired the old kitchen.",
    "mistress": "The mistress of the house greeted the guests.",
    "broker": "The broker arranged the sale of the flat.",
    "fireman": "A fireman carried the child to safety.",
    "shepherd": "The shepherd led the flock up the hill.",
    "fisherman": "The fisherman returned at dawn with a full net.",
    "sailor": "The sailor had not seen land for weeks.",
    "witch": "The old tale describes a witch who lived in the woods.",
    "chairwoman": "The chairwoman opened the meeting with a short speech.",
    "chairperson": "The chairperson called for a vote.",
    "mentor": "A good mentor asks more questions than she answers.",
    "saleswoman": "The saleswoman explained the warranty carefully.",
    "salesperson": "A salesperson should listen before speaking.",
    "spokeswoman": "A spokeswoman confirmed the report.",
    "sportswoman": "The sportswoman won two medals that year.",
    "stewardess": "The stewardess helped the passenger with her bag.",
    "overtime": "He worked overtime to finish the report.",
    "barber": "The barber keeps his shop open until eight.",
    "cop": "A cop waved the traffic through.",
    "deputy": "The deputy signed the order on behalf of the mayor.",
    "maid": "The maid cleaned the rooms before noon.",
    "priest": "The priest spoke quietly with the family.",
    "toil": "They toil in the fields from spring to autumn.",
    "grocer": "The grocer knows every family on the street.",
    "typist": "The typist corrected three pages before lunch.",
    "accountant": "The accountant found a small error in the figures.",
    "attendant": "An attendant showed us to our seats.",
    "peasant": "The peasant sold vegetables at the market.",
    "spokesman": "A spokesman for the ministry declined to comment.",
    "sportsman": "A true sportsman respects his rivals.",
    "raid": "Police made a raid on the warehouse at night.",
    "commonwealth": "The islands form a small commonwealth of their own.",
    "bureaucracy": "Delay is the natural language of bureaucracy.",
    "sovereign": "The treaty respects each state as a sovereign power.",
    "socialism": "The party debated the meaning of socialism.",
    "feudal": "Feudal duties tied peasants to the land.",
    "autonomy": "Schools were given more autonomy over the curriculum.",
    "royalty": "The author receives royalties on every copy sold.",
    "majesty": "The majesty of the mountains silenced the tourists.",
    "champion": "She became national champion at nineteen.",
    "criterion": "Fairness is the main criterion for the award.",
    "instant": "The reply was almost instant.",
    "summer": "The library stays open all summer.",
    "diploma": "He hung his diploma above the desk.",
    "precious": "Time is precious on the morning train.",
    "cooperate": "The two departments agreed to cooperate.",
    "emperor": "The emperor ruled for forty years.",
    "volcano": "The volcano has been quiet for a century.",
    "vocation": "Teaching was, for her, a vocation rather than a job.",
    "astonish": "The speed of the change astonished the residents.",
    "arrest": "The officer made an arrest before midnight.",
    "schedule": "The new schedule leaves little room for rest.",
    "altogether": "The plan is not altogether convincing.",
    "audience": "The audience sat in silence until the final note.",
    "domestic": "Domestic travel rose sharply that year.",
    "automobile": "The automobile industry shed thousands of jobs.",
    "enormous": "The hospital faces enormous pressure in winter.",
    "artificial": "Artificial light keeps the office bright at night.",
    "genuine": "Her interest in the case seemed genuine.",
    "mineral": "The region is rich in mineral resources.",
    "minister": "The minister answered questions for an hour.",
    "journal": "The findings appeared in a medical journal.",
    "veteran": "A veteran teacher knows the quiet signs of trouble.",
    "transition": "The transition from school to work can be abrupt.",
    "nourish": "Warm soup nourished the tired walkers.",
    "incident": "The incident was reported to the police.",
    "collar": "He turned up his collar against the wind.",
    "celebrate": "The village celebrates its harvest in October.",
    "telescope": "The telescope revealed a faint ring of light.",
    "background": "Her background in law helped the committee.",
    "dominate": "A few firms dominate the market.",
    "erupt": "The crowd erupted in applause.",
    "inspire": "The story inspired a generation of readers.",
    "declare": "The council declared the building unsafe.",
    "miracle": "It was a small miracle that nobody was hurt.",
    "fabric": "The chair was covered in a heavy woollen fabric.",
    "excuse": "He offered no excuse for being late.",
    "extent": "The extent of the damage became clear at dawn.",
    "factor": "Cost was only one factor in the decision.",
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
    "PREV_LINK": '<a href="2026-12-28.html">上一期（第 19 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2021 英语（一）Text 3 ----------------
# 原文经郑州/沈阳/南昌/天津新东方、环球网校对；答案经五处来源核对：31A 32B 33D 34A 35A
YEAR = "2021"
QTYPE = "细节题 / 推理题 / 例证题 / 主旨大意题"
SOURCE = "2021 考研英语（一）Text 3 · 第 31–35 题"
TITLE = "维多利亚人为何不爱在镜头前微笑：曝光、牙齿与体面"
PARAS = [
    ("As a historian who’s always searching for the text or the image that makes us re-evaluate the past, I’ve become preoccupied with looking for photographs that show our Victorian ancestors smiling (what better way to shatter the image of 19th-century prudery?). I’ve found quite a few, and—since I started posting them on Twitter—they have been causing quite a stir. People have been surprised to see evidence that Victorians had fun and could, and did, laugh. They are noting that the Victorians suddenly seem to become more human as the hundred-or-so years that separate us fade away through our common experience of laughter.",
     "作为一名历史学家，我总在寻找能让我们重新评价过去的文本或图像，因此一直专注于寻找展现维多利亚时代先辈面带微笑的照片（要打破 19 世纪那种古板拘谨的形象，还有比这更好的方式吗？）。我找到了相当多的这类照片，而自从我开始把它们发到推特上，它们便引起了不小的轰动。人们惊讶地看到证据表明：维多利亚时代的人也会玩乐，也能笑，而且确实笑过。他们注意到，随着分隔我们的百余年时光因共同的欢笑体验而渐渐消融，维多利亚人似乎突然变得更有人情味了。"),
    ("Of course, I need to concede that my collection of ‘Smiling Victorians’ makes up only a tiny percentage of the vast catalogue of photographic portraiture created between 1840 and 1900, the majority of which show sitters posing miserably and stiffly in front of painted backdrops, or staring absently into the middle distance. How do we explain this trend?",
     "当然，我必须承认，我收藏的「微笑的维多利亚人」在 1840 年至 1900 年间创作的海量摄影肖像中只占极小的比例；其中大多数肖像里的被摄者都在彩绘背景前愁苦而僵硬地摆着姿势，或茫然地凝视着前方不远处。我们该如何解释这一风尚？"),
    ("During the 1840s and 1850s, in the early days of photography, exposure times were notoriously long: the daguerreotype photographic method (producing an image on a silvered copper plate) could take several minutes to complete, resulting in blurred images as sitters shifted position or adjusted their limbs. The thought of holding a fixed grin as the camera performed its magical duties was too much to contemplate, and so a non-committal blank stare became the norm.",
     "在 19 世纪 40 年代和 50 年代摄影术的早期，曝光时间长得出了名：银版照相法（在镀银铜板上成像）要耗时数分钟才能完成，只要被摄者挪动位置或调整四肢，就会得到模糊的影像。想到要在相机施展其神奇职责的过程中一直保持咧嘴笑的固定表情，实在令人难以想象，于是不带任何表情的茫然凝视便成了常态。"),
    ("But exposure times were much quicker by the 1880s, and the introduction of the Box Brownie and other portable cameras meant that, though slow by today’s digital standards, the exposure was almost instantaneous. Spontaneous smiles were relatively easy to capture by the 1890s, so we must look elsewhere for an explanation of why Victorians still hesitated to smile.",
     "但到了 19 世纪 80 年代，曝光时间已快了许多，布朗尼盒式相机及其他便携相机的问世意味着，尽管以今天的数码标准衡量仍属缓慢，当时的曝光已几乎是瞬间完成。到 19 世纪 90 年代，捕捉自然的微笑已相对容易，所以我们得另寻解释，说明维多利亚人为何仍然对微笑犹犹豫豫。"),
    ("One explanation might be the loss of dignity displayed through a cheesy grin. “Nature gave us lips to conceal our teeth,” ran one popular Victorian saying, alluding to the fact that before the birth of proper dentistry, mouths were often in a shocking state of hygiene. A flashing set of healthy and clean, regular ‘pearly whites’ was a rare sight in Victorian society, the preserve of the super-rich (and even then, dental hygiene was not guaranteed).",
     "一种解释或许是，咧嘴强笑有失体面。「上天赐我们双唇，是为遮住牙齿」，维多利亚时代一句流行俗语如是说，暗指在正规牙科学诞生之前，人们的口腔卫生状况往往糟糕得惊人。在维多利亚社会，一口健康、洁净、整齐的闪亮「珍珠白牙」极为罕见，那是超级富豪的专属（即便如此，牙齿卫生也并无保障）。"),
    ("A toothy grin (especially when there were gaps or blackened teeth) lacked class: drunks, tramps and music hall performers might gurn and grin with a smile as wide as Lewis Carroll’s gum-exposing Cheshire Cat, but it was not a becoming look for properly bred persons. Even Mark Twain, a man who enjoyed a hearty laugh, said that when it came to photographic portraits there could be “nothing more damning than a silly, foolish smile fixed forever”.",
     "露齿而笑（尤其当牙齿有缺口或发黑时）有失身份：酒鬼、流浪汉和杂耍剧场的艺人尽可以做鬼脸、咧开大嘴笑到像刘易斯·卡罗尔笔下露出牙龈的柴郡猫那样，但对有教养的人来说，那并不是得体的表情。就连爱开怀大笑的马克·吐温也说过，说到肖像照片，再也没有比「永远凝固的愚蠢傻笑」更毁人的了。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (31, "细节题", "According to Paragraph 1, the author’s posts on Twitter ______.",
     ["changed people’s impression of the Victorians.",
      "highlighted social media’s role in Victorian studies.",
      "re-evaluated the Victorians’ notion of public image.",
      "illustrated the development of Victorian photography."], "A",
     "定位第一段第二至四句：“since I started posting them on Twitter—they have been causing quite a stir. People have been surprised to see evidence that Victorians had fun and could, and did, laugh… suddenly seem to become more human”。发帖引起轰动、人们「惊讶」地发现维多利亚人也会笑、觉得他们「突然更有人的气息」，即改变了今人对那个时代的刻板印象，A 项 changed people’s impression 为同义改写。",
     "B 项「强调社交媒体在维多利亚研究中的作用」属无中生有，原文只把推特当作发布渠道；C 项偷换概念，原文说的是改变今人对维多利亚人的印象，而非重新评价维多利亚人自身的公共形象观念（notion of public image 原文未提）；D 项「说明维多利亚摄影术的发展」是后文第三、四段的内容，且与「帖子带来的影响」无关。"),
    (32, "细节题", "What does the author say about the Victorian portraits he has collected?",
     ["They are in popular use among historians.",
      "They are rare among photographs of that age.",
      "They mirror 19th-century social conventions.",
      "They show effects of different exposure times."], "B",
     "定位第二段首句：“my collection of ‘Smiling Victorians’ makes up only a tiny percentage of the vast catalogue of photographic portraiture created between 1840 and 1900, the majority of which show sitters posing miserably and stiffly…”。tiny percentage（极小比例）与 B 项 rare（罕见）为同义替换，the majority of which 领起的非限定性定语从句从反面印证其稀少。",
     "A 项「在历史学家中广泛使用」原文未提；C 项「反映 19 世纪社会习俗」把下文对不笑原因的社会分析错置为对这批照片本身的评价，且其中 1900 年已跨入 20 世纪；D 项「显示不同曝光时间的效果」是第三段对早期摄影技术的说明，并非作者对自己收藏的评述。"),
    (33, "推理题", "What might have kept the Victorians from smiling for pictures in the 1890s?",
     ["Their inherent social sensitiveness.",
      "Their tension before the camera.",
      "Their distrust of new inventions.",
      "Their unhealthy dental condition."], "D",
     "题干 1890s 定位第四段末句：“Spontaneous smiles were relatively easy to capture by the 1890s, so we must look elsewhere for an explanation of why Victorians still hesitated to smile.” 该句只提出问题、未给答案，须顺读第五段：“the loss of dignity displayed through a cheesy grin… before the birth of proper dentistry, mouths were often in a shocking state of hygiene”，并以俗语「上天赐我们双唇，是为遮住牙齿」佐证。牙齿状况不佳使人羞于露齿，D 项 unhealthy dental condition 为对 teeth / dentistry / hygiene 的概括。",
     "A 项「固有的社会敏感性」、B 项「在镜头前的紧张」、C 项「对新发明的不信任」全文均未提及；B 项看似与第三段早期曝光时间长、姿势僵硬有关，但那是 1840—1850 年代的情形，且 1890 年代曝光已近乎瞬间，时间错位。"),
    (34, "例证题", "Mark Twain is quoted to show that the disapproval of smiles in pictures was ______.",
     ["a deep-rooted belief.",
      "a misguided attitude.",
      "a controversial view.",
      "a thought-provoking idea."], "A",
     "例证题须看例子前的论点。定位末段首句：“A toothy grin… lacked class… but it was not a becoming look for properly bred persons.” 随后用 Even Mark Twain（连这样爱开怀大笑的人也认为照片里的傻笑「最毁人」）佐证。Even 一词表明例证与前一论点完全一致，且有教养者的反对由来已久、深入观念，故 A 项 a deep-rooted belief 正确。",
     "B 项「被误导的态度」、C 项「有争议的观点」、D 项「发人深省的想法」均无依据：原文没有评判这一观念对错（排除 B），没有呈现针锋相对的两派（排除 C），引用马克·吐温是为了印证既有看法而非启发新思（排除 D）。"),
    (35, "主旨大意题", "Which of the following questions does the text answer?",
     ["Why did most Victorians look stern in photographs?",
      "Why did the Victorians start to view photographs?",
      "What made photography develop slowly in the Victorian period?",
      "How did smiling in photographs become a post-Victorian norm?"], "A",
     "全文脉络：首段由「微笑的维多利亚人」照片引起轰动切入；第二段指出绝大多数肖像中的维多利亚人表情愁苦僵硬，并设问 How do we explain this trend?；第三、四段先排除曝光时间这一早期技术原因；第五、六段给出真正解释——牙齿卫生差、露齿笑有失体面。全文回答的正是「多数维多利亚人为何在照片中显得严肃」，A 项为全文中心的准确概括。",
     "B 项「维多利亚人为何开始看照片」偷换概念，原文说的是拍照而非看照片；C 项「摄影在维多利亚时期发展缓慢的原因」属无中生有，第四段反而说明 1880 年代后曝光已大幅加快；D 项「照片中的微笑如何成为后维多利亚时代的常态」文中未论述，文章只解释维多利亚时期为何不笑，并未追溯此后的转变。"),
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
    ("re-evaluate", "vt.", "重新评价，重新评估", "The photographs make us re-evaluate the past."),
    ("be preoccupied with", "phr.", "全神贯注于，一心想着", "She became preoccupied with the question of laughter."),
    ("shatter", "vt.", "打破，粉碎", "His letters shatter the image of Victorian prudery."),
    ("prudery", "n.", "过分拘谨，假正经", "The smile was taken as evidence against Victorian prudery."),
    ("cause quite a stir", "phr.", "引起相当大的轰动", "The posts have been causing quite a stir."),
    ("concede", "vt.", "承认（某事为真）", "I must concede that the collection is tiny."),
    ("catalogue", "n.", "目录，总目", "The vast catalogue covers 1840 to 1900."),
    ("portraiture", "n.", "肖像画（艺术），肖像作品", "Photographic portraiture flourished in that century."),
    ("sitter", "n.", "被摄者，坐着供画像的人", "Sitters posed miserably in front of painted backdrops."),
    ("backdrop", "n.", "（舞台）背景幕，背景", "A painted backdrop stood behind the sitter."),
    ("middle distance", "n.", "中景，前方不远处", "He stared absently into the middle distance."),
    ("exposure time", "n.", "曝光时间", "Exposure times were notoriously long in the 1840s."),
    ("notoriously", "adv.", "出了名地，众所周知地", "Early cameras were notoriously slow."),
    ("daguerreotype", "n.", "银版照相（法）", "The daguerreotype took minutes to complete."),
    ("blurred", "adj.", "模糊的", "Any movement produced a blurred image."),
    ("non-committal", "adj.", "不表明态度的，含糊的", "A non-committal blank stare became the norm."),
    ("instantaneous", "adj.", "瞬间的，即刻的", "By the 1880s the exposure was almost instantaneous."),
    ("spontaneous", "adj.", "自发的，自然的", "Spontaneous smiles were easier to capture."),
    ("hesitate", "vi.", "犹豫，踌躇", "Victorians still hesitated to smile."),
    ("cheesy grin", "n.", "咧嘴傻笑", "A cheesy grin was thought to lose dignity."),
    ("allude to", "phr.", "暗指，间接提到", "The saying alludes to the state of Victorian teeth."),
    ("dentistry", "n.", "牙科学，牙医业", "Proper dentistry arrived late in the century."),
    ("hygiene", "n.", "卫生", "Oral hygiene was often shocking."),
    ("pearly whites", "n.", "（口语）洁白的牙齿", "Pearly whites were the preserve of the super-rich."),
    ("preserve", "n.", "专属领域，专利", "Clean teeth were the preserve of the wealthy."),
    ("toothy", "adj.", "露齿的", "A toothy grin lacked class."),
    ("lack class", "phr.", "缺乏格调，有失体面", "Gaps in the teeth made the smile lack class."),
    ("gurn", "vi.", "做鬼脸", "Performers might gurn for the camera."),
    ("becoming", "adj.", "得体的，相称的", "It was not a becoming look for well-bred people."),
    ("properly bred", "phr.", "有良好教养的", "Properly bred persons avoided the grin."),
    ("hearty laugh", "n.", "开怀大笑", "Twain enjoyed a hearty laugh."),
    ("damning", "adj.", "毁灭性的，极糟的", "Nothing is more damning than a foolish fixed smile."),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 1 段", "As a historian who’s always searching for the text or the image that makes us re-evaluate the past, I’ve become preoccupied with looking for photographs that show our Victorian ancestors smiling.",
     "主干为 I’ve become preoccupied with looking for photographs；As a historian... 为介词短语作状语，who’s always searching... 为定语从句修饰 historian，其中 that makes us re-evaluate the past 为定语从句修饰 the text or the image；that show our Victorian ancestors smiling 为定语从句修饰 photographs，show sb doing 结构。"),
    ("第 2 段", "Of course, I need to concede that my collection of ‘Smiling Victorians’ makes up only a tiny percentage of the vast catalogue of photographic portraiture created between 1840 and 1900, the majority of which show sitters posing miserably and stiffly in front of painted backdrops, or staring absently into the middle distance.",
     "主干为 I need to concede that...；that 引导宾语从句，从句主语 my collection of ‘Smiling Victorians’，谓语 makes up，宾语 only a tiny percentage of the vast catalogue；of photographic portraiture 为后置定语，created between 1840 and 1900 为过去分词短语作后置定语；the majority of which... 为「代词 + of which」引导的非限定性定语从句，其中 show sitters posing... or staring... 为 show sb doing 的并列结构。"),
    ("第 5 段", "“Nature gave us lips to conceal our teeth,” ran one popular Victorian saying, alluding to the fact that before the birth of proper dentistry, mouths were often in a shocking state of hygiene.",
     "直接引语作宾语从句前置，主句 ran one popular Victorian saying 用倒装语序（主语之一为 one popular Victorian saying，ran 意为「这样说道」）；alluding to the fact... 为现在分词短语作伴随状语；that 引导同位语从句说明 the fact 的内容，从句中含 before 引导的介词短语作时间状语。"),
    ("第 6 段", "A toothy grin (especially when there were gaps or blackened teeth) lacked class: drunks, tramps and music hall performers might gurn and grin with a smile as wide as Lewis Carroll’s gum-exposing Cheshire Cat, but it was not a becoming look for properly bred persons.",
     "冒号前为主句 A toothy grin lacked class，括号内 when 引导时间状语从句作补充说明；冒号后为解释分句：主语 drunks, tramps and music hall performers，谓语 might gurn and grin，with a smile as wide as... 作伴随状语，as wide as 为同级比较；but 引出转折分句 it was not a becoming look，for properly bred persons 为范围状语。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-28.html">上一篇真题（2021 Text 2）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
