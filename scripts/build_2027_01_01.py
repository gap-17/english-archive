#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2027-01-01（第 23 期）每日长文讲义与考研真题精读页（仅输出 HTML）。"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEM = os.path.join(os.path.dirname(ROOT), ".workbuddy", "memory")
DATE = "2027-01-01"
ISSUE = 23
VOCAB = json.load(open(os.path.join(MEM, "词库-全部.json"), encoding="utf-8"))
PROG = json.load(open(os.path.join(MEM, "长文任务进度.json"), encoding="utf-8"))
ENTRY = PROG["history"][-1]
assert ENTRY["date"] == DATE and ENTRY["issue"] == ISSUE
ISO_Y, ISO_W, _ = datetime.date.fromisoformat(DATE).isocalendar()
WEEK = f"{ISO_Y}-W{ISO_W:02d}"

# ---------------- 原创长文 ----------------
TOPIC = "The Wrong Kind of Wild／被设计好的自然：城市绿化里谁在为生态定标准"

ENTRIES = [
    ("Where a new district <strong>construct</strong>s a wetland, the <strong>reed</strong>s are laid out to a strict grid of measurements rather than for the creatures that will <strong>occupy</strong> them.",
     "在一个新区修建湿地的地方，芦苇是按一份严整的测量网格排布的，而不是为日后栖息其中的生物预留的。",
     "construct = vt. 建造、修建；reed = n. 芦苇；occupy = vt. 占用、栖息于"),
    ("What the <strong>ecology</strong> actually produces, <strong>instead</strong> of obeying the blueprint filed at City Hall, is a <strong>hybrid</strong> of order and accident: a <strong>spider</strong> stringing its web along a cracked rail.",
     "生态真正产出的，并非服从市政厅备案的那份蓝图，而是秩序与偶然混合而成的东西：一只蜘蛛沿着裂开的栏杆结网。",
     "ecology = n. 生态（系统）；instead = adv. 作为替代、反而（instead of 而非）；hybrid = n. 混合物、杂交体；spider = n. 蜘蛛"),
    ("It is the <strong>owl</strong>, not the <strong>pigeon</strong> praised in the official brochure, that <strong>command</strong>s a concrete ceiling which no municipal guideline has ever thought to assess.",
     "真正占据一席混凝土天花板、并令其成为自己领地的，是猫头鹰，而不是官方小册子里倍受称颂的鸽子；从没有任何市政准则想到要去评估这块天花板。",
     "owl = n. 猫头鹰；pigeon = n. 鸽子；command = vt. 掌管、占据、博得"),
    ("Dusk falling over the glass facades, a <strong>blossom</strong> on the <strong>oak</strong> opens above a <strong>dove</strong>, while a <strong>crow</strong> waits on a wire before settling for the night beside a tower that never dims.",
     "暮色落在玻璃幕墙上，橡树上的一朵花在一只鸽子上方绽开，而一只乌鸦停在电线上，准备在座永不熄灯的塔楼旁过夜。",
     "blossom = n. 花、花簇；oak = n. 橡树；dove = n. 鸽子；crow = n. 乌鸦"),
    ("Seldom does the <strong>beast</strong> imagined by a planner resemble the <strong>mammal</strong> that <strong>migrate</strong>s through the joints of an <strong>alloy</strong> bridge after the last train has passed.",
     "规划者脑海中的那种「野兽」，很少与末班列车驶过之后穿行于合金桥接缝间的哺乳动物相像。",
     "beast = n. 野兽、某种东西；mammal = n. 哺乳动物；migrate = vi. 迁徙、移动；alloy = n. 合金"),
    ("Were a council to <strong>clarify</strong> what it truly valued, it might <strong>restrict</strong> the <strong>intense</strong> lighting that now drowns a <strong>pine</strong> grove in artificial noon and confuses the seasons.",
     "倘若市政委员会肯阐明自己真正珍视的是什么，它或许就会限制眼下那片强烈照明——它把一小片松林淹没在人造的正午里，也搅乱了季节。",
     "clarify = vt. 阐明、澄清；restrict = vt. 限制、约束；intense = adj. 强烈的；pine = n. 松树"),
    ("The <strong>regret</strong> that a <strong>hawk</strong> might vanish from the skyline is not sentimentality but a warning that urban <strong>protein</strong> chains are thinner than they look, and less resilient than the maps suggest.",
     "对鹰或许会从城市天际线消失的遗憾，并非多愁善感，而是一记警告：城市里的蛋白质食物链比看上去更纤细，也比地图所暗示的更脆弱。",
     "regret = n. 遗憾、懊悔；hawk = n. 鹰、隼；protein = n. 蛋白质"),
    ("<strong>Stalk</strong>ing the margins of a drained canal, a <strong>crab</strong> or a <strong>reptile</strong> persists on scraps that few residents bother to notice, let alone name.",
     "在一条排干水渠的边缘潜行，一只螃蟹或某种爬行动物靠着残羹存活下来，而几乎没有人愿意留意它们，更不必说叫出名字。",
     "stalk = vi. 高视阔步地走、潜行（vt. 跟踪）；crab = n. 螃蟹；reptile = n. 爬行动物"),
    ("Above them, a <strong>swarm</strong> of insects <strong>buzz</strong>es against the glass, and a stray <strong>feather</strong> settles on a bench as if the city had briefly paused to listen.",
     "在它们上方，一大群昆虫撞着玻璃嗡嗡作响，一根散落的羽毛落在长椅上，仿佛这座城市短暂地停了一下，侧耳倾听。",
     "swarm = n. 一大群（飞虫）；buzz = vi. 发出嗡嗡声；feather = n. 羽毛"),
    ("To <strong>analyse</strong> such a place honestly, one must admit that <strong>vegetation</strong>, however carefully planned, is a negotiated truce rather than a finished design, and that its value lies precisely in what escapes the plan.",
     "要诚实地剖析这样一个地方，就必须承认：植被无论规划得多么周密，都只是一场协商出来的休战，而非一份完工的设计；它的价值恰恰在于那些逃逸出图纸的部分。",
     "analyse = vt. 分析、剖析；vegetation = n. 植被、草木"),
]

BREAKDOWNS = [
    ("[L1] Where 地点状语从句 + rather than 比较状语 + that 限制性定语从句",
     "Where a new district constructs a wetland, the reeds are laid out to a strict grid of measurements rather than for the creatures that will occupy them.",
     "Where 引导地点状语从句，说明湿地修建之处；主句为被动语态 the reeds are laid out...，to a strict grid of measurements 作方式状语；rather than for the creatures 为比较状语，与前面的介词短语并列；that will occupy them 为限制性定语从句修饰 the creatures，that 作主语不可省略。",
     "在一个新区修建湿地的地方，芦苇是按一份严整的测量网格排布的，而不是为日后栖息其中的生物预留的。"),
    ("[L2] What 主语从句 + 插入语 instead of + 冒号后同位说明 + 现在分词后置定语",
     "What the ecology actually produces, instead of obeying the blueprint filed at City Hall, is a hybrid of order and accident: a spider stringing its web along a cracked rail.",
     "What the ecology actually produces 为 What 引导的主语从句（= the thing that...）；instead of obeying the blueprint 为介词短语作插入语，其中 filed at City Hall 为过去分词短语作后置定语修饰 blueprint；谓语 is 后接表语 a hybrid of order and accident；冒号后名词短语 a spider... 对 hybrid 作具体同位说明，stringing its web 为现在分词短语作后置定语修饰 a spider。",
     "生态真正产出的，并非服从市政厅备案的那份蓝图，而是秩序与偶然混合而成的东西：一只蜘蛛沿着裂开的栏杆结网。"),
    ("[L3] It is...that... 强调句 + not... 插入语 + 省略关系词的定语从句",
     "It is the owl, not the pigeon praised in the official brochure, that commands a concrete ceiling which no municipal guideline has ever thought to assess.",
     "It is...that... 为强调句型，被强调部分为主语 the owl；not the pigeon praised in the official brochure 为插入的对比成分，praised in the official brochure 为过去分词短语作后置定语修饰 the pigeon；去掉强调框架后为 The owl commands a concrete ceiling...；which no municipal guideline has ever thought to assess 为限制性定语从句修饰 a concrete ceiling，which 作 assess 的宾语。",
     "真正占据一席混凝土天花板、并令其成为自己领地的，是猫头鹰，而不是官方小册子里倍受称颂的鸽子；从没有任何市政准则想到要去评估这块天花板。"),
    ("[L4] 独立主格（名词 + 现在分词）+ while 对比状语从句 + before 介词结构 + that 定语从句",
     "Dusk falling over the glass facades, a blossom on the oak opens above a dove, while a crow waits on a wire before settling for the night beside a tower that never dims.",
     "句首 Dusk falling over the glass facades 为独立主格结构（名词 Dusk + 现在分词 falling），逻辑主语与主句主语 a blossom 不同，作时间/伴随状语；主句为 a blossom ... opens above a dove；while 引导对比状语从句，其中 before settling for the night 为「介词 + 动名词」作时间状语；that never dims 为限制性定语从句修饰 a tower。",
     "暮色落在玻璃幕墙上，橡树上的一朵花在一只鸽子上方绽开，而一只乌鸦停在电线上，准备在座永不熄灯的塔楼旁过夜。"),
    ("[L5] Seldom 否定副词置首的部分倒装 + 过去分词后置定语 + that 定语从句 + after 时间状语从句",
     "Seldom does the beast imagined by a planner resemble the mammal that migrates through the joints of an alloy bridge after the last train has passed.",
     "Seldom 含否定意义且置于句首，主句用部分倒装 does the beast ... resemble...（正常语序 the beast seldom resembles...）；imagined by a planner 为过去分词短语作后置定语修饰 the beast；that migrates through... 为限制性定语从句修饰 the mammal；after the last train has passed 为时间状语从句。",
     "规划者脑海中的那种「野兽」，很少与末班列车驶过之后穿行于合金桥接缝间的哺乳动物相像。"),
    ("[L6] Were...to do 省略 if 的虚拟条件倒装 + what 宾语从句 + that 定语从句",
     "Were a council to clarify what it truly valued, it might restrict the intense lighting that now drowns a pine grove in artificial noon and confuses the seasons.",
     "Were a council to clarify... 为省略 if 的虚拟条件倒装（= If a council were to clarify...），表示对将来的假设；clarify 后接 what 引导的宾语从句；主句用 might + 动词原形 restrict；that now drowns... and confuses... 为限制性定语从句修饰 the intense lighting，that 作主语并统辖 drowns 与 confuses 两个并列谓语。",
     "倘若市政委员会肯阐明自己真正珍视的是什么，它或许就会限制眼下那片强烈照明——它把一小片松林淹没在人造的正午里，也搅乱了季节。"),
    ("[L7] that 同位语从句（两处）+ not...but... 并列表语 + than 比较状语",
     "The regret that a hawk might vanish from the skyline is not sentimentality but a warning that urban protein chains are thinner than they look, and less resilient than the maps suggest.",
     "主干为 The regret ... is not sentimentality but a warning；第一个 that 从句 that a hawk might vanish from the skyline 为同位语从句，解释 regret 的具体内容（that 不作成分，不可省略）；第二个 that 从句 that urban protein chains are thinner... 为同位语从句，解释 a warning 的内容，内含 than they look 与 than the maps suggest 两处比较状语。",
     "对鹰或许会从城市天际线消失的遗憾，并非多愁善感，而是一记警告：城市里的蛋白质食物链比看上去更纤细，也比地图所暗示的更脆弱。"),
    ("[L8] 现在分词短语作状语 + that 定语从句 + let alone 递进结构",
     "Stalking the margins of a drained canal, a crab or a reptile persists on scraps that few residents bother to notice, let alone name.",
     "句首 Stalking the margins of a drained canal 为现在分词短语作方式/伴随状语，其逻辑主语与主句主语 a crab or a reptile 一致；drained 为过去分词作前置定语修饰 canal；主干为 a crab or a reptile persists on scraps；that few residents bother to notice 为限制性定语从句修饰 scraps；let alone name 为递进补充（更不用说命名）。",
     "在一条排干水渠的边缘潜行，一只螃蟹或某种爬行动物靠着残羹存活下来，而几乎没有人愿意留意它们，更不必说叫出名字。"),
    ("[L9] and 并列分句 + as if 引导的虚拟方式状语从句",
     "Above them, a swarm of insects buzzes against the glass, and a stray feather settles on a bench as if the city had briefly paused to listen.",
     "句首 Above them 作地点状语；and 连接两个并列分句：a swarm of insects buzzes against the glass 与 a stray feather settles on a bench；as if the city had briefly paused to listen 为方式状语从句，用过去完成虚拟语气表示与当下事实相反、带比喻意味的假设（仿佛城市真的停过一下）。",
     "在它们上方，一大群昆虫撞着玻璃嗡嗡作响，一根散落的羽毛落在长椅上，仿佛这座城市短暂地停了一下，侧耳倾听。"),
    ("[L10] 不定式作目的状语 + that 宾语从句 + however 让步插入语 + 并列 that 宾语从句",
     "To analyse such a place honestly, one must admit that vegetation, however carefully planned, is a negotiated truce rather than a finished design, and that its value lies precisely in what escapes the plan.",
     "句首 To analyse such a place honestly 为不定式短语作目的状语；主干为 one must admit that... and that...，admit 后接两个并列的 that 宾语从句（第二个 that 不可省略）；第一个宾语从句中 however carefully planned 为「however + 副词 + 过去分词」构成的让步插入语，rather than a finished design 为比较状语；第二个宾语从句中 what escapes the plan 为 what 引导的宾语从句作介词 in 的宾语。",
     "要诚实地剖析这样一个地方，就必须承认：植被无论规划得多么周密，都只是一场协商出来的休战，而非一份完工的设计；它的价值恰恰在于那些逃逸出图纸的部分。"),
]

BASE = {"constructs": "construct", "buzzes": "buzz", "stalking": "stalk", "migrates": "migrate"}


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
    "triple": "/ˈtrɪpl/", "beast": "/biːst/", "owl": "/aʊl/", "swan": "/swɒn/",
    "crow": "/krəʊ/", "spider": "/ˈspaɪdə(r)/", "pigeon": "/ˈpɪdʒɪn/", "dove": "/dʌv/",
    "donkey": "/ˈdɒŋki/", "squirrel": "/ˈskwɪrəl/", "hound": "/haʊnd/", "reptile": "/ˈreptaɪl/",
    "crab": "/kræb/", "buzz": "/bʌz/", "paw": "/pɔː/", "antenna": "/ænˈtenə/",
    "ivory": "/ˈaɪvəri/", "horn": "/hɔːn/", "feather": "/ˈfeðə(r)/", "vegetation": "/ˌvedʒɪˈteɪʃn/",
    "pine": "/paɪn/", "oak": "/əʊk/", "bush": "/bʊʃ/", "reed": "/riːd/",
    "violet": "/ˈvaɪələt/", "thorn": "/θɔːn/", "bud": "/bʌd/", "blossom": "/ˈblɒsəm/",
    "hawk": "/hɔːk/", "fur": "/fɜː(r)/", "claw": "/klɔː/", "mammal": "/ˈmæml/",
    "howl": "/haʊl/", "migrate": "/maɪˈɡreɪt/", "stalk": "/stɔːk/", "swarm": "/swɔːm/",
    "hybrid": "/ˈhaɪbrɪd/", "alloy": "/ˈælɔɪ/", "seam": "/siːm/", "ore": "/ɔː(r)/",
    "refund": "/ˈriːfʌnd/", "hesitate": "/ˈhezɪteɪt/", "recipe": "/ˈresəpi/", "standard": "/ˈstændəd/",
    "storey": "/ˈstɔːri/", "jewellery": "/ˈdʒuːəlri/", "badminton": "/ˈbædmɪntən/", "supermarket": "/ˈsuːpəmɑːkɪt/",
    "dynasty": "/ˈdɪnəsti/", "operate": "/ˈɒpəreɪt/", "afterwards": "/ˈɑːftəwədz/", "protein": "/ˈprəʊtiːn/",
    "evaluate": "/ɪˈvæljueɪt/", "swallow": "/ˈswɒləʊ/", "occupy": "/ˈɒkjupaɪ/", "romantic": "/rəʊˈmæntɪk/",
    "analyse": "/ˈænəlaɪz/", "umbrella": "/ʌmˈbrelə/", "broadcast": "/ˈbrɔːdkɑːst/", "innocent": "/ˈɪnəsnt/",
    "cigarette": "/ˌsɪɡəˈret/", "bachelor": "/ˈbætʃələ(r)/", "restrict": "/rɪˈstrɪkt/", "clarify": "/ˈklærəfaɪ/",
    "ceiling": "/ˈsiːlɪŋ/", "construct": "/kənˈstrʌkt/", "channel": "/ˈtʃænl/", "proceed": "/prəˈsiːd/",
    "accurate": "/ˈækjərət/", "intense": "/ɪnˈtens/", "chorus": "/ˈkɔːrəs/", "therapy": "/ˈθerəpi/",
    "ecology": "/iˈkɒlədʒi/", "dormitory": "/ˈdɔːmətri/", "marine": "/məˈriːn/", "command": "/kəˈmɑːnd/",
    "regret": "/rɪˈɡret/", "cover": "/ˈkʌvə(r)/", "vitamin": "/ˈvɪtəmɪn/", "instead": "/ɪnˈsted/",
}

EXAMPLE = {
    "triple": "The firm tripled its output within two years.",
    "beast": "In the fable, the beast spoke with a human voice.",
    "owl": "An owl hooted from the roof all night.",
    "swan": "A swan glided across the still lake.",
    "crow": "A crow picked up a bright piece of foil.",
    "spider": "A spider spun a web between the beams.",
    "pigeon": "Pigeons gathered on the ledge at noon.",
    "dove": "A white dove crossed the square at dawn.",
    "donkey": "The donkey carried sacks up the narrow path.",
    "squirrel": "The squirrel buried nuts beneath the oak.",
    "hound": "The hound followed the scent into the woods.",
    "reptile": "The reptile basked on a warm stone.",
    "crab": "A crab scuttled sideways into a rock pool.",
    "buzz": "A mosquito began to buzz beside her ear.",
    "paw": "The cat lifted a wet paw from the floor.",
    "antenna": "The insect's antenna trembled in the wind.",
    "ivory": "The museum displays a carved ivory handle.",
    "horn": "The goat lowered its horn and charged.",
    "feather": "A single feather drifted onto the path.",
    "vegetation": "Dense vegetation covers the abandoned rail line.",
    "pine": "A row of pines shelters the old house.",
    "oak": "The oak casts a wide shadow over the lawn.",
    "bush": "A small bird hid inside the thorny bush.",
    "reed": "Reeds sway along the margin of the pond.",
    "violet": "Violets appeared under the wall in April.",
    "thorn": "She pulled a thorn from her sleeve.",
    "bud": "The first bud opened after the warm rain.",
    "blossom": "The cherry blossom lasts only a week.",
    "hawk": "A hawk circled slowly above the field.",
    "fur": "The fox's fur turns white in winter.",
    "claw": "The bird gripped the branch with sharp claws.",
    "mammal": "Whales are mammals, not fish.",
    "howl": "Wolves howl to call the pack together.",
    "migrate": "These birds migrate south every autumn.",
    "stalk": "The heron stalked through the shallow water.",
    "swarm": "A swarm of bees settled on the branch.",
    "hybrid": "This hybrid car uses both petrol and electricity.",
    "alloy": "The frame is made of a light aluminium alloy.",
    "seam": "A thin seam of coal runs beneath the valley.",
    "ore": "Iron ore is shipped from the northern port.",
    "refund": "The shop offered a full refund for the faulty lamp.",
    "hesitate": "Do not hesitate to ask for help.",
    "recipe": "The recipe calls for two eggs and little sugar.",
    "standard": "The new safety standard takes effect next month.",
    "storey": "Their office is on the fourth storey.",
    "jewellery": "She locked her jewellery in a small box.",
    "badminton": "We played badminton in the school hall.",
    "supermarket": "The supermarket stays open until ten.",
    "dynasty": "The temple dates from the Tang dynasty.",
    "operate": "The machine is easy to operate.",
    "afterwards": "We had coffee afterwards and walked home.",
    "protein": "Beans are a cheap source of protein.",
    "evaluate": "The panel will evaluate the proposals in June.",
    "swallow": "He swallowed the medicine with a glass of water.",
    "occupy": "The desks occupy most of the room.",
    "romantic": "The plan was romantic but quite impractical.",
    "analyse": "We need to analyse the data before deciding.",
    "umbrella": "Take an umbrella; the forecast says rain.",
    "broadcast": "The lecture was broadcast on local radio.",
    "innocent": "The innocent visitor knew nothing of the dispute.",
    "cigarette": "He crushed the cigarette in the ashtray.",
    "bachelor": "She holds a bachelor's degree in history.",
    "restrict": "The new rules restrict parking in the centre.",
    "clarify": "Could you clarify the second point?",
    "ceiling": "The ceiling of the hall is painted white.",
    "construct": "The bridge was constructed in eighteen months.",
    "channel": "The charity channels funds to local clinics.",
    "proceed": "Please proceed with the experiment as planned.",
    "accurate": "The map gives an accurate account of the route.",
    "intense": "Competition for places is intense this year.",
    "chorus": "The whole hall joined in the chorus.",
    "therapy": "Speech therapy helped him recover gradually.",
    "ecology": "The ecology of the wetland is remarkably fragile.",
    "dormitory": "Students must leave the dormitory by July.",
    "marine": "Marine plants grow along the rocky shore.",
    "command": "The officer issued a command to the crew.",
    "regret": "She expressed regret for the late reply.",
    "cover": "The report covers three aspects of the policy.",
    "vitamin": "Fresh fruit supplies vitamin C.",
    "instead": "There were no chairs, so we sat on the floor instead.",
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
    "PREV_LINK": '<a href="2026-12-31.html">上一期（第 22 期）</a>',
    "NEXT_LINK": "",
})
day_path = os.path.join(ROOT, "days", DATE + ".html")
assert not os.path.exists(day_path), f"目标已存在，避免覆盖: {day_path}"
open(day_path, "w", encoding="utf-8").write(day_html)

# ---------------- 真题精读：2022 英语（一）Text 2 ----------------
# 原文经中公教育（offcn.com）、启航考研核对；答案经中公、启航、新东方在线、高顿四方核对：26C 27B 28C 29D 30A
YEAR = "2022"
QTYPE = "细节题 / 推理题"
SOURCE = "2022 考研英语（一）Text 2 · 第 26–30 题"
TITLE = "学位贬值之后：Z 世代与终身学习的必然性"
PARAS = [
    ("As the latest crop of students pen their undergraduate application form and weigh up their options, it may be worth considering just how the point, purpose and value of a degree has changed and what Generation Z need to consider as they start the third stage of their educational journey.",
     "当最新一批学生填写本科申请表、权衡各种选择时，或许值得想一想：学位的意义、目的与价值已经发生了怎样的变化，以及 Z 世代在开启教育旅程第三阶段时需要考虑什么。"),
    ("Millennials were told that if you did well in school, got a decent degree, you would be set up for life. But that promise has been found wanting. As degrees became universal, they became devalued. Education was no longer a secure route of social mobility. Today, 28 per cent of graduates in the UK are in non-graduate roles; a percentage which is double the average among OECD countries.",
     "千禧一代曾被告知：只要在学校表现出色、拿到像样的学位，往后的生活便有了保障。但这一承诺已被证明并不兑现。随着学位普及，它随之贬值，教育不再是社会向上流动的稳定通道。如今，英国有 28% 的毕业生从事非毕业生岗位，这一比例是经合组织国家平均水平的两倍。"),
    ("This is not to say that there is no point in getting a degree, but rather stress that a degree is not for everyone, that the switch from classroom to lecture hall is not an inevitable one and that other options are available.",
     "这并不是说拿学位毫无意义，而是强调学位并非适合每个人，从中学课堂转入大学讲堂也并非必然之路，其他选择同样存在。"),
    ("Thankfully, there are signs that this is already happening, with Generation Z seeking to learn from their millennial predecessors, even if parents and teachers tend to be still set in the degree mindset. Employers have long seen the advantages of hiring school leavers who often prove themselves to be more committed and loyal employees than graduates. Many too are seeing the advantages of scrapping a degree requirement for certain roles.",
     "值得庆幸的是，已有迹象表明这种转变正在发生：Z 世代试图向前辈千禧一代取经，即便父母与教师仍固守「唯学位」的思维。雇主早就看到聘用中学毕业生的好处——他们往往比大学毕业生更投入、更忠诚；许多雇主也意识到，对某些岗位取消学历要求自有其益处。"),
    ("For those for whom a degree is the desired route, consider that this may well be the first of many. In this age of generalists, it pays to have specific knowledge or skills. Postgraduates now earn 40 per cent more than graduates. When more and more of us have a degree, it makes sense to have two.",
     "对那些把学位视为理想路径的人来说，不妨想一想：这很可能只是多个学位中的第一个。在这个通才辈出的时代，拥有特定知识或技能反而划算。如今研究生比本科毕业生多挣 40%；当越来越多人都有学位时，多拿一个也就顺理成章。"),
    ("It is unlikely that Generation Z will be done with education at 18 or 21; they will need to be constantly up-skilling throughout their career to stay employable. It has been estimated that this generation, due to the pressures of technology, the wish for personal fulfilment and desire for diversity, will work for 17 different employers over the course of their working life and have five different careers. Education, and not just knowledge gained on campus, will be a core part of Generation Z’s career trajectory.",
     "Z 世代不大可能在 18 岁或 21 岁就结束教育；为保持就业能力，他们得在整个职业生涯中不断升级技能。据估计，受技术压力、对自我实现的追求以及对多样性的渴望影响，这一代人一生将供职于 17 家不同雇主、经历 5 种不同职业。教育——而不只是校园里获得的知识——将成为 Z 世代职业轨迹的核心部分。"),
    ("Older generations often talk about their degree in the present and personal tense: ‘I am a geographer’ or ‘I am a classist’. Their sons or daughters would never say such a thing; it’s as if they already know that their degree won’t define them in the same way.",
     "老一辈常以现在时和第一人称谈论自己的学位：「我是地理学家」或「我是社会学家」。他们的子女却绝不会这么说；仿佛他们早已明白，学位不会以同样的方式定义自己。"),
]
passage_html = "\n".join(
    f'      <p>{html.escape(en)}</p>\n      <p class="meta">参考译文：{html.escape(zh)}</p>' for en, zh in PARAS
)
QUESTIONS = [
    (26, "推理题", "The author suggests that Generation Z should ______.",
     ["be careful in choosing a college",
      "be diligent at each educational stage",
      "reassess the necessity of college education",
      "postpone their undergraduate application"], "C",
     "定位第一段：“it may be worth considering just how the point, purpose and value of a degree has changed and what Generation Z need to consider as they start the third stage of their educational journey.” 作者提醒 Z 世代重新掂量学位的意义、目的与价值，再结合第三段 “a degree is not for everyone ... other options are available”，可推知应重新评估大学教育的必要性，即 C 项 reassess the necessity of college education。其中 consider 对应 reassess，degree 对应 college education，worth considering 对应 suggests。",
     "A 项「谨慎择校」把「考虑学位价值」偷换为「挑选学校」；B 项「每个教育阶段都勤奋」无中生有；D 项「推迟本科申请」曲解原意，原文只说值得审视，并未建议延期申请。"),
    (27, "细节题", "The percentage of UK graduates in non-graduate roles reflects ______.",
     ["Millennials’ opinions about work",
      "the shrinking value of a degree",
      "public discontent with education",
      "the desired route of social mobility"], "B",
     "定位第二段：数字 28 per cent 是段末论据，需向上找论点——“As degrees became universal, they became devalued. Education was no longer a secure route of social mobility.” 学位普及导致贬值，才出现大量毕业生从事非毕业生岗位的现象，故该比例反映学位价值缩水，B 项 the shrinking value of a degree 与 became devalued 构成同义替换。",
     "A 项「千禧一代的工作观」张冠李戴，千禧一代是被许诺的一代，非该数据的含义；C 项「公众对教育的不满」无中生有，原文未谈公众情绪；D 项「理想的社会流动路径」与原文 no longer a secure route 正好相反，且数据体现的是流动通道失效。"),
    (28, "细节题", "The author considers it a good sign that ______.",
     ["Generation Z are seeking to earn a decent degree",
      "school leavers are willing to be skilled workers",
      "employers are taking a realistic attitude to degrees",
      "parents are changing their minds about education"], "C",
     "定位第四段：“Thankfully, there are signs that this is already happening” 中 Thankfully 对应题干 good sign，this 指上段「学位并非人人必需、其他路径可行」；随后举例 “Employers have long seen the advantages of hiring school leavers ...” 与 “Many too are seeing the advantages of scrapping a degree requirement for certain roles.”，说明雇主对学位采取务实态度，正是 C 项 employers are taking a realistic attitude to degrees（taking a realistic attitude 概括 seeing the advantages of scrapping a degree requirement）。",
     "A 项「Z 世代追求体面学位」与语境相反，此处的好迹象是跳出唯学位思维；B 项「中学毕业生愿做技术工人」偷换概念，原文只说雇主愿意雇用中学毕业生，未限定其从事技能岗位；D 项「家长转变教育观念」与原文 even if parents and teachers tend to be still set in the degree mindset 直接冲突。"),
    (29, "细节题", "It is advised in Paragraph 5 that those with one degree should ______.",
     ["make an early decision on their career",
      "attend on the job training programs",
      "team up with high-paid postgraduates",
      "further their studies in a specific field"], "D",
     "定位第五段：“In this age of generalists, it pays to have specific knowledge or skills. Postgraduates now earn 40 per cent more than graduates. When more and more of us have a degree, it makes sense to have two.” 拥有特定知识或技能才划算，研究生收入更高，因此已有一个学位者应在具体领域继续深造，即 D 项 further their studies in a specific field（specific knowledge or skills + it makes sense to have two 的概括）。",
     "A 项「尽早决定职业」未提及；B 项「参加在职培训」张冠李戴，在职提升技能是第六段对 Z 世代整个职业生涯的建议，并非第五段针对「已有一个学位者」的建议；C 项「与高薪研究生组队」曲解 40 per cent more 的比较关系，原文并无合作之意。"),
    (30, "推理题", "What can be concluded about Generation Z from the last two paragraphs?",
     ["Lifelong learning will define them.",
      "They will make qualified educators.",
      "Degrees will no longer appeal them.",
      "They will have a limited choice of jobs."], "A",
     "定位第六、七段：“they will need to be constantly up-skilling throughout their career to stay employable” 与 “Education, and not just knowledge gained on campus, will be a core part of Generation Z’s career trajectory.” 说明教育贯穿其整个职业生涯；末段更以 “their degree won’t define them in the same way” 对比老一辈，可见定义 Z 世代的是终身学习而非一纸文凭，故 A 项 Lifelong learning will define them 为恰当结论（constantly up-skilling throughout their career = Lifelong learning；core part of career trajectory = will define them）。",
     "B 项「将成为合格教育者」无中生有；C 项「学位不再有吸引力」过度推断，原文只说学位不再以同样方式定义他们，并未说彻底失去吸引力（第五段仍在建议深造）；D 项「职业选择有限」与原文 17 different employers、five different careers 所呈现的高度流动性相反。"),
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
    ("weigh up", "phr.", "权衡，仔细考虑", "weigh up their options"),
    ("crop", "n.", "一批，一群（新出现的人或物）", "the latest crop of students"),
    ("set up for life", "phr.", "为一生安排妥当", "you would be set up for life"),
    ("found wanting", "phr.", "被证明不合格、有欠缺", "that promise has been found wanting"),
    ("universal", "adj.", "普遍的，普及的", "As degrees became universal"),
    ("devalue", "vt.", "使贬值，降低价值", "they became devalued"),
    ("social mobility", "n.", "社会流动性，阶层跃升", "a secure route of social mobility"),
    ("inevitable", "adj.", "不可避免的，必然的", "not an inevitable one"),
    ("set in one's ways", "phr.", "固守成规，积习难改", "still set in the degree mindset"),
    ("predecessor", "n.", "前任，前辈", "their millennial predecessors"),
    ("committed", "adj.", "尽责的，投入的", "more committed and loyal employees"),
    ("scrap", "vt.", "废除，取消", "scrapping a degree requirement"),
    ("generalist", "n.", "通才，知识面广的人", "In this age of generalists"),
    ("it pays to do", "phr.", "做……是划算的", "it pays to have specific knowledge or skills"),
    ("up-skill", "vi./vt.", "提升技能，更新技能", "constantly up-skilling throughout their career"),
    ("employable", "adj.", "具备就业能力的", "to stay employable"),
    ("fulfilment", "n.", "自我实现，满足感", "the wish for personal fulfilment"),
    ("trajectory", "n.", "轨迹，发展路径", "Generation Z’s career trajectory"),
    ("in the present and personal tense", "phr.", "用现在时和第一人称", "talk about their degree in the present and personal tense"),
]
vrows = "\n".join(f'      <tr><td>{html.escape(w)}</td><td>{p}</td><td>{html.escape(m)}</td><td>{html.escape(ex)}</td></tr>' for w, p, m, ex in vocab_rows)
longs = [
    ("第 1 段", "As the latest crop of students pen their undergraduate application form and weigh up their options, it may be worth considering just how the point, purpose and value of a degree has changed and what Generation Z need to consider as they start the third stage of their educational journey.",
     "句首 As 引导时间状语从句（pen 作动词「填写」）；主句为 it may be worth considering...，it 为形式主语，动名词 considering 后接两个并列宾语从句：how the point, purpose and value of a degree has changed 与 what Generation Z need to consider；句末 as 引导时间状语从句修饰第二个宾语从句。"),
    ("第 3 段", "This is not to say that there is no point in getting a degree, but rather stress that a degree is not for everyone, that the switch from classroom to lecture hall is not an inevitable one and that other options are available.",
     "主干为 This is not to say... but (to) rather stress...，两个不定式并列作表语，第二个 to 被省略；say 与 stress 后各接 that 宾语从句，stress 后更连续接三个并列 that 宾语从句（后两个 that 不可省略）；there is no point in doing 为固定句型「做……没有意义」。"),
    ("第 4 段", "Thankfully, there are signs that this is already happening, with Generation Z seeking to learn from their millennial predecessors, even if parents and teachers tend to be still set in the degree mindset.",
     "主干为 there are signs that...，that 引导同位语从句说明 signs 的内容；with Generation Z seeking to... 为「with + 名词 + 现在分词」复合结构作伴随状语；even if 引导让步状语从句，tend to be still set in... 表示「往往仍固守于……」。"),
    ("第 6 段", "It has been estimated that this generation, due to the pressures of technology, the wish for personal fulfilment and desire for diversity, will work for 17 different employers over the course of their working life and have five different careers.",
     "It has been estimated that... 为「It + 被动谓语 + that 主语从句」结构，It 作形式主语；that 从句主干为 this generation will work for... and have...，due to 引导的介词短语作原因状语，被两个逗号夹成插入语，其中并列三项为 the pressures、the wish 与 desire；over the course of... 作时间状语。"),
    ("第 7 段", "Their sons or daughters would never say such a thing; it’s as if they already know that their degree won’t define them in the same way.",
     "分号连接两个并列分句；后一分句主干为 it’s as if...，as if 引导表语从句，此处用陈述语气表示基于迹象的推断（「仿佛、好像」），而非纯虚拟；know 后接 that 宾语从句，in the same way 为方式状语，与前句老一辈「I am a geographer」的自我定义形成对照。"),
]
for title_, sent, ana in longs:
    vrows += f'\n      <tr><td>{html.escape(title_)}</td><td colspan="2">{html.escape(sent)}</td><td>{html.escape(ana)}</td></tr>'
exam_html = render("exam-template.html", {
    "DATE": DATE, "YEAR": YEAR, "TYPE": QTYPE, "SOURCE": SOURCE, "TITLE": TITLE,
    "PASSAGE": passage_html, "QUESTIONS": questions_html,
    "VOCAB": '<table><thead><tr><th>词汇 / 句子</th><th>词性</th><th>释义</th><th>例句 / 结构分析</th></tr></thead><tbody>\n' + vrows + '\n</tbody></table>',
    "WEEK_LINK": f"../weeks/{WEEK}.html",
    "PREV_LINK": '<a href="2026-12-31.html">上一篇真题（2022 Text 1）</a>',
    "NEXT_LINK": "",
})
exam_path = os.path.join(ROOT, "exam", DATE + ".html")
assert not os.path.exists(exam_path), f"目标已存在，避免覆盖: {exam_path}"
open(exam_path, "w", encoding="utf-8").write(exam_html)
print("每日页:", day_path, "| 英文词数", english_words, "| 融入词", len(bold_words), "| 词汇卡", len(rest), "| 周", WEEK)
print("融入词:", ", ".join(sorted(bold_words)))
print("真题页:", exam_path, "| 答案", "".join(q[4] for q in QUESTIONS))
