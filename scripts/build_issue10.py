# -*- coding: utf-8 -*-
"""Build issue 10 daily long-reading page (2026-12-12) and WeCom text payloads."""
import json
import re
import tempfile
from pathlib import Path

ROOT = Path(r"D:\01沉安\01 AI时代的基础知识图谱学习\英语")
VOCAB = json.loads((ROOT / ".workbuddy/memory/词库-全部.json").read_text(encoding="utf-8"))
TODAY = "2026-12-12"
ISSUE = 10
TOPIC = "速度崇拜与公共生活的耐心"

# (tag or None, English HTML, Chinese, note text or None)
SENTENCES = [
    (None, "Public life is full of deadlines that no one can defend but everyone obeys.",
     "公共生活中满是无人能辩护、人人都遵守的截止期限。", None),
    ("L1", 'A culture that mistakes speed for seriousness eventually <strong>deplores</strong> the haste it once took for courage.',
     "一种把速度误当作严肃性的文化，最终会谴责它曾经视作勇气的仓促。",
     "deplores = v. 谴责、强烈反对"),
    ("L2", 'The <strong>claim</strong> that a faster decision is necessarily a better one bears the <strong>characteristic</strong> smell of an argument written by people who never have to repair what they break.',
     "那种认为更快的决定必然是更好的决定的主张，带着一种出自无须修补自己所作破坏者之手的论调的特有气味。",
     "claim = n. 主张、声称；characteristic = adj. 特有的、典型的"),
    (None, "In offices, classrooms and hospitals, the timetable is treated as a moral fact.",
     "在办公室、教室和医院里，时间表被当作一种道德事实。", None),
    ("L3", 'The timetable, which no one remembers <strong>amending</strong>, quietly <strong>obstructs</strong> the <strong>endeavour</strong> it was designed to serve.',
     "那张无人记得修订过的时间表，正悄悄妨碍它本欲服务的事业。",
     "amending = v. 修订（amend 的动名词）；obstructs = v. 妨碍、阻挠；endeavour = n. 努力、事业"),
    ("L4", 'That a pause can be a form of care is <strong>merely</strong> common sense to a nurse and <strong>excessive</strong> luxury to a manager.',
     "停顿可以是一种照料，这对护士而言不过是常识，对经理而言却是过分的奢侈。",
     "merely = adv. 仅仅、只不过；excessive = adj. 过分的、过多的"),
    (None, 'Yet modern institutions are built to make the pause <strong>deviate</strong> from the norm.',
     "然而现代机构的建构方式，恰恰使停顿成为偏离常规之事。",
     "deviate = v. 偏离、背离"),
    ("L5", 'Driven by an <strong>incentive</strong> to report activity rather than <strong>fulfil</strong> purpose, a department will <strong>manage</strong> its targets with remarkable skill.',
     "在一种报告活动而非实现目标的激励驱动下，部门会以惊人的技巧管理自己的指标。",
     "incentive = n. 激励、动机；fulfil = v. 实现、履行；manage = v. 管理、设法做到"),
    (None, '<strong>Despite</strong> the <strong>guidance</strong> issued each year, nobody asks whether the forms still <strong>exist</strong> for a reason.',
     "尽管每年都有指导文件下发，却无人追问这些表格是否仍有存在的理由。",
     "Despite = prep. 尽管；guidance = n. 指导、指引；exist = v. 存在"),
    ("L6", 'The <strong>infrastructure</strong> of attention, in the words of a weary engineer, has begun to <strong>stagger</strong> under the weight of its own <strong>evolution</strong>.',
     "用一位疲惫工程师的话说，注意力基础设施已在其自身演变的重压下开始蹒跚。",
     "infrastructure = n. 基础设施；stagger = v. 蹒跚、摇摇欲坠；evolution = n. 演变、发展"),
    ("L7", 'Not until an <strong>examination</strong> of the actual <strong>burden</strong> is made does anyone notice how much <strong>chance</strong> has been designed out of the day.',
     "直到对实际负担作出审查，人们才会注意到一天之中有多少偶然性已被设计掉。",
     "examination = n. 检查、审查；burden = n. 负担、重担；chance = n. 偶然性、机会"),
    (None, 'A small delay can <strong>disrupt</strong> the <strong>foundation</strong> of trust as surely as a <strong>butterfly</strong> changes the weather.',
     "一次小小的延误足以扰乱信任的基础，正如一只蝴蝶足以改变天气。",
     "disrupt = v. 扰乱、使中断；foundation = n. 基础；butterfly = n. 蝴蝶"),
    ("L8", 'It is the unglamorous maintenance, not the <strong>elite</strong> announcement, that <strong>redeems</strong> a public <strong>dispute</strong>.',
     "挽救一场公共争论的，是平淡无奇的维护工作，而非精英们发布的宣言。",
     "elite = adj. 精英的；redeems = v. 弥补、挽回；dispute = n. 争论、争端"),
    ("L9", 'Were a city to <strong>retrieve</strong> five minutes from every <strong>corporate</strong> deadline, it might <strong>foster</strong> the kind of <strong>intention</strong> no <strong>entrepreneur</strong> can sell.',
     "倘若一座城市能从每个公司期限中取回五分钟，它或许能培育出一种任何企业家都无法出售的意向。",
     "retrieve = v. 取回、找回；corporate = adj. 公司的；foster = v. 培养、促进；intention = n. 意图、意向；entrepreneur = n. 企业家"),
    ("L10", 'Its <strong>oath</strong> untested, the <strong>decision</strong> looks reasonable until someone must <strong>rehearse</strong> it aloud.',
     "誓言未经检验时，这个决定看上去合情合理，直到有人不得不大声把它预演一遍。",
     "oath = n. 誓言、宣誓；decision = n. 决定、决断；rehearse = v. 预演、排练"),
]

BREAKDOWN = [
    ("L1 限定性定语从句 + 省略关系词的定语从句",
     "A culture eventually deplores the haste.",
     "that mistakes speed for seriousness 限定修饰 culture；it once took for courage 是省略 that/which 的定语从句，修饰 haste。",
     "一种把速度误当作严肃性的文化，最终会谴责它曾经视作勇气的仓促。"),
    ("L2 同位语从句 + 过去分词短语 + 定语从句",
     "The claim bears the characteristic smell.",
     "that a faster decision... 是 claim 的同位语从句，说明其具体内容；written by people... 过去分词短语修饰 argument；who never have to repair... 定语从句修饰 people。",
     "那种认为更快的决定必然是更好的决定的主张，带着一种出自无须修补自己所作破坏者之手的论调的特有气味。"),
    ("L3 非限定性定语从句 + 省略关系词的定语从句",
     "The timetable obstructs the endeavour.",
     "which no one remembers amending 为非限定性定语从句，补充背景；it was designed to serve 省略关系代词，修饰 endeavour。",
     "那张无人记得修订过的时间表，正悄悄妨碍它本欲服务的事业。"),
    ("L4 that 引导主语从句",
     "That a pause can be a form of care is common sense and luxury.",
     "That a pause can be a form of care 整体作主语，谓语用单数 is；to a nurse 与 to a manager 分别修饰 common sense 与 luxury，构成鲜明对比。",
     "停顿可以是一种照料，这对护士而言不过是常识，对经理而言却是过分的奢侈。"),
    ("L5 过去分词短语作状语 + 不定式修饰",
     "A department will manage its targets.",
     "Driven by an incentive... 为过去分词短语作原因状语；to report activity rather than fulfil purpose 不定式修饰 incentive，rather than 表取舍。",
     "在一种报告活动而非实现目标的激励驱动下，部门会以惊人的技巧管理自己的指标。"),
    ("L6 插入语 + 介词短语 + 状语",
     "The infrastructure has begun to stagger.",
     "in the words of a weary engineer 为插入语，隔断主语与谓语；of attention 修饰 infrastructure；under the weight of... 作状语表原因。",
     "用一位疲惫工程师的话说，注意力基础设施已在其自身演变的重压下开始蹒跚。"),
    ("L7 Not until 置于句首引起的部分倒装",
     "does anyone notice ...",
     "Not until 引导的时间状语置于句首，主句须部分倒装（does anyone notice）；how much chance... 为 notice 的宾语从句。",
     "直到对实际负担作出审查，人们才会注意到一天之中有多少偶然性已被设计掉。"),
    ("L8 It is ... that ... 强调句",
     "It is the unglamorous maintenance that redeems a public dispute.",
     "强调主语 the unglamorous maintenance；not the elite announcement 为并列的对比成分；that 不可替换为 which。",
     "挽救一场公共争论的，是平淡无奇的维护工作，而非精英们发布的宣言。"),
    ("L9 虚拟条件句倒装 + 定语从句",
     "it might foster the kind of intention",
     "Were a city to retrieve... = If a city were to retrieve...，省略 if 后把 were 提前；no entrepreneur can sell 为省略关系代词的定语从句，修饰 intention。",
     "倘若一座城市能从每个公司期限中取回五分钟，它或许能培育出一种任何企业家都无法出售的意向。"),
    ("L10 独立主格结构 + 时间状语从句",
     "the decision looks reasonable",
     "Its oath untested 为「名词 + 过去分词」独立主格，作原因/条件状语；until 引导时间状语从句。",
     "誓言未经检验时，这个决定看上去合情合理，直到有人不得不大声把它预演一遍。"),
]

IPA = {
    "whirl": "/wɜːl/", "stagger": "/ˈstæɡə(r)/", "tumble": "/ˈtʌmbl/", "grope": "/ɡrəʊp/",
    "beware": "/bɪˈweə(r)/", "ascend": "/əˈsend/", "segregate": "/ˈseɡrɪɡeɪt/",
    "clasp": "/klɑːsp/", "hurl": "/hɜːl/", "fling": "/flɪŋ/", "bathe": "/beɪð/", "nap": "/næp/",
    "shear": "/ʃɪə(r)/", "thrust": "/θrʌst/", "bully": "/ˈbʊli/", "kidnap": "/ˈkɪdnæp/",
    "oath": "/əʊθ/", "curse": "/kɜːs/", "persecute": "/ˈpɜːsɪkjuːt/", "escort": "/ˈeskɔːt/",
    "assassinate": "/əˈsæsɪneɪt/", "revenge": "/rɪˈvendʒ/", "overthrow": "/ˌəʊvəˈθrəʊ/",
    "amend": "/əˈmend/", "dispatch": "/dɪˈspætʃ/", "disrupt": "/dɪsˈrʌpt/",
    "obstruct": "/əbˈstrʌkt/", "breach": "/briːtʃ/", "siege": "/siːdʒ/", "evacuate": "/ɪˈvækjueɪt/",
    "deplore": "/dɪˈplɔː(r)/", "retort": "/rɪˈtɔːt/", "revolt": "/rɪˈvəʊlt/", "retrieve": "/rɪˈtriːv/",
    "concede": "/kənˈsiːd/", "deviate": "/ˈdiːvieɪt/", "repay": "/rɪˈpeɪ/", "redeem": "/rɪˈdiːm/",
    "salute": "/səˈluːt/", "rehearse": "/rɪˈhɜːs/",
    "merely": "/ˈmɪəli/", "manage": "/ˈmænɪdʒ/", "link": "/lɪŋk/", "likewise": "/ˈlaɪkwaɪz/",
    "interview": "/ˈɪntəvjuː/", "infrastructure": "/ˈɪnfrəstrʌktʃə(r)/", "incentive": "/ɪnˈsentɪv/",
    "intention": "/ɪnˈtenʃn/", "guilt": "/ɡɪlt/", "fulfil": "/fʊlˈfɪl/", "guidance": "/ˈɡaɪdns/",
    "fairly": "/ˈfeəli/", "foster": "/ˈfɒstə(r)/", "foundation": "/faʊnˈdeɪʃn/",
    "excessive": "/ɪkˈsesɪv/", "expect": "/ɪkˈspekt/", "exist": "/ɪɡˈzɪst/",
    "examination": "/ɪɡˌzæmɪˈneɪʃn/", "entrepreneur": "/ˌɒntrəprəˈnɜː(r)/",
    "evolution": "/ˌiːvəˈluːʃn/", "equipment": "/ɪˈkwɪpmənt/", "enthusiasm": "/ɪnˈθjuːziæzəm/",
    "endeavour": "/ɪnˈdevə(r)/", "elite": "/eɪˈliːt/", "dioxide": "/daɪˈɒksaɪd/", "dozen": "/ˈdʌzn/",
    "despite": "/dɪˈspaɪt/", "dependent": "/dɪˈpendənt/", "decision": "/dɪˈsɪʒn/",
    "dispute": "/dɪˈspjuːt/", "corporate": "/ˈkɔːpərət/", "claim": "/kleɪm/",
    "dangerous": "/ˈdeɪndʒərəs/", "charge": "/tʃɑːdʒ/", "characteristic": "/ˌkærəktəˈrɪstɪk/",
    "characterize": "/ˈkærəktəraɪz/", "character": "/ˈkærəktə(r)/", "chance": "/tʃɑːns/",
    "burden": "/ˈbɜːdn/", "butterfly": "/ˈbʌtəflaɪ/",
}

EXAMPLES = {
    "whirl": "Dust whirled outside the window as the train pulled in.（列车进站时，窗外尘土打着旋。）",
    "tumble": "Prices tumbled after the announcement.（公告发布后价格暴跌。）",
    "grope": "She groped for the switch in the dark.（她在黑暗中摸索开关。）",
    "beware": "Beware of decisions made in a hurry.（当心仓促作出的决定。）",
    "ascend": "The stairs ascend to a quiet reading room.（楼梯向上通往一间安静的阅览室。）",
    "segregate": "The plan would segregate pupils by test scores.（该计划将按考试分数把学生分开。）",
    "clasp": "He clasped the letter before answering.（他紧握着信，才开口回答。）",
    "hurl": "Angry residents hurled questions at the official.（愤怒的居民向官员抛出连串质问。）",
    "fling": "She flung the report onto the table.（她把报告猛扔到桌上。）",
    "bathe": "The old hall was bathed in afternoon light.（旧大厅沐浴在午后的光线里。）",
    "nap": "He took a short nap after lunch.（午饭后他小睡了一会儿。）",
    "shear": "The new rule shears away half the budget.（新规定削去了一半预算。）",
    "thrust": "The minister thrust the blame onto his predecessor.（部长把责任猛推给前任。）",
    "bully": "A manager who bullies staff will lose their trust.（欺负员工的经理终将失去信任。）",
    "kidnap": "The novel opens with a child being kidnapped.（小说以孩子被绑架开篇。）",
    "curse": "He cursed the delay under his breath.（他低声咒骂这次延误。）",
    "persecute": "They were persecuted for their beliefs.（他们因信仰而受迫害。）",
    "escort": "A guard escorted the visitor to the gate.（警卫护送来访者到大门口。）",
    "assassinate": "The plot to assassinate the king failed.（刺杀国王的阴谋失败了。）",
    "revenge": "Revenge rarely repairs the harm it answers.（报复很少能弥补它所回应的伤害。）",
    "overthrow": "A coup overthrew the council in a single night.（一场政变在一夜之间推翻了议会。）",
    "dispatch": "The charity dispatched aid within hours.（该慈善机构数小时内派出救援物资。）",
    "breach": "The contract was breached in spirit, if not in law.（这份合同即便未在法律上违约，也违背了精神。）",
    "siege": "The city endured a siege of rumours and shortages.（这座城市经历了谣言与短缺的围困。）",
    "evacuate": "Residents were evacuated before the storm.（风暴来临前居民被疏散。）",
    "retort": "She retorted that the data told a different story.（她反驳说数据讲述的是另一回事。）",
    "revolt": "Students revolted against the rigid timetable.（学生反抗僵化的时间表。）",
    "concede": "He conceded that the plan had merit.（他承认该计划有其可取之处。）",
    "repay": "Patience will repay the trust placed in it.（耐心会回报人们对它的信任。）",
    "salute": "Colleagues saluted her years of quiet service.（同事们向她多年默默的服务致敬。）",
    "link": "Researchers link the policy to falling enrolment.（研究者把该政策与入学率下降联系起来。）",
    "likewise": "The library closes early; the lab does likewise.（图书馆提前闭馆，实验室亦然。）",
    "interview": "The panel interviewed twelve candidates on Friday.（周五专家组面试了十二名候选人。）",
    "guilt": "He felt guilt about the promise he had broken.（他为违背的诺言感到内疚。）",
    "fairly": "The scheme works fairly well in small towns.（该方案在小城镇运行得相当好。）",
    "expect": "We expect the report to arrive by Thursday.（我们预计报告周四前送达。）",
    "equipment": "The lab equipment was bought with a public grant.（实验室设备是用一笔公共拨款购买的。）",
    "enthusiasm": "Her enthusiasm for the project never faded.（她对这个项目的热情从未消退。）",
    "dioxide": "Carbon dioxide accumulates in the upper atmosphere.（二氧化碳在高层大气中积聚。）",
    "dozen": "A dozen suggestions arrived after the meeting.（会后收到了十几条建议。）",
    "dependent": "The scheme is dependent on voluntary helpers.（该计划依赖志愿助手。）",
    "dangerous": "A dangerous assumption can outlive its author.（一个危险的假设可能比提出者活得更久。）",
    "charge": "The clinic charges a small fee for the service.（诊所对这项服务收取少量费用。）",
    "characterize": "Slow decisions characterize a careful administration.（审慎的决策是谨慎治理的特点。）",
    "character": "The character of an institution shows in its delays.（一个机构的品格体现在它如何处理拖延。）",
}

# Map bolded surface forms to dictionary headwords.
BOLD_HEADS = {
    "deplores": "deplore", "claim": "claim", "characteristic": "characteristic",
    "amending": "amend", "obstructs": "obstruct", "endeavour": "endeavour",
    "merely": "merely", "excessive": "excessive", "deviate": "deviate",
    "incentive": "incentive", "fulfil": "fulfil", "manage": "manage",
    "Despite": "despite", "guidance": "guidance", "exist": "exist",
    "infrastructure": "infrastructure", "stagger": "stagger", "evolution": "evolution",
    "examination": "examination", "burden": "burden", "chance": "chance",
    "disrupt": "disrupt", "foundation": "foundation", "butterfly": "butterfly",
    "elite": "elite", "redeems": "redeem", "dispute": "dispute",
    "retrieve": "retrieve", "corporate": "corporate", "foster": "foster",
    "intention": "intention", "entrepreneur": "entrepreneur", "oath": "oath",
    "decision": "decision", "rehearse": "rehearse",
}

entries = {}
all_words = []
for lib in ("未学习", "复习"):
    for item in VOCAB[lib]:
        if 361 <= item["n"] <= 400:
            entries[item["w"]] = (lib, item["m"])
            all_words.append((lib, item["n"], item["w"], item["m"]))

assert len(all_words) == 80
assert len(set(BOLD_HEADS.values())) == 35
assert set(BOLD_HEADS.values()) <= set(entries)

plain_en = re.sub(r"<[^>]+>", "", " ".join(s[1] for s in SENTENCES))
word_count = len(re.findall(r"[A-Za-z][A-Za-z'-]*", plain_en))
bold_count = len(re.findall(r"<strong>", " ".join(s[1] for s in SENTENCES)))

# ---------- HTML sections ----------
sent_html = []
for tag, en, zh, note in SENTENCES:
    prefix = f'<span class="tag">[{tag}]</span>' if tag else ""
    note_html = f'<div class="note">〔注：{note}〕</div>' if note else ""
    sent_html.append(f'<div class="entry"><div class="en">{prefix}{en}</div>\n'
                     f'<div class="zh">{zh}</div>{note_html}</div>')

break_html = []
for title, main, mod, trans in BREAKDOWN:
    tag = title.split(" ", 1)[0]
    break_html.append(
        f'<div class="breakdown"><h3>[{tag[:2]}] {title.split(" ", 1)[1]}</h3>'
        f'<p><span class="label">主干：</span>{main}</p>'
        f'<p><span class="label">修饰：</span>{mod}</p>'
        f'<p><span class="label">参考译文：</span>{trans}</p></div>'
    )

card_rows = []
for lib, _n, w, m in all_words:
    if w in set(BOLD_HEADS.values()):
        continue
    assert w in IPA and w in EXAMPLES, w
    card_rows.append(f"<tr><td>{w}</td><td>{IPA[w]}</td><td>{m}</td><td>{EXAMPLES[w]}</td></tr>")

CONTEXT = {
    "deplore": "v. 谴责、强烈反对", "claim": "n. 主张、声称", "characteristic": "adj. 特有的、典型的",
    "amend": "v. 修订", "obstruct": "v. 妨碍、阻挠", "endeavour": "n. 努力、事业",
    "merely": "adv. 仅仅、只不过", "excessive": "adj. 过分的、过多的", "deviate": "v. 偏离、背离",
    "incentive": "n. 激励、动机", "fulfil": "v. 实现、履行", "manage": "v. 管理、设法做到",
    "despite": "prep. 尽管", "guidance": "n. 指导、指引", "exist": "v. 存在",
    "infrastructure": "n. 基础设施", "stagger": "v. 蹒跚、摇摇欲坠", "evolution": "n. 演变、发展",
    "examination": "n. 检查、审查", "burden": "n. 负担、重担", "chance": "n. 偶然性、机会",
    "disrupt": "v. 扰乱、使中断", "foundation": "n. 基础", "butterfly": "n. 蝴蝶",
    "elite": "adj. 精英的", "redeem": "v. 弥补、挽回", "dispute": "n. 争论、争端",
    "retrieve": "v. 取回、找回", "corporate": "adj. 公司的", "foster": "v. 培养、促进",
    "intention": "n. 意图、意向", "entrepreneur": "n. 企业家", "oath": "n. 誓言、宣誓",
    "decision": "n. 决定、决断", "rehearse": "v. 预演、排练",
}

word_rows = []
for lib, _n, w, m in all_words:
    if w in CONTEXT:
        meaning, used = CONTEXT[w], '<span class="yes">是</span>'
    else:
        meaning, used = m, '<span class="no">否</span>'
    word_rows.append(f"<tr><td>{w}</td><td>{lib}</td><td>{meaning}</td><td>{used}</td></tr>")

template = (ROOT / "site/templates/day-template.html").read_text(encoding="utf-8")
template = re.sub(r"^<!DOCTYPE html>\s*<!--.*?-->\s*", "<!DOCTYPE html>\n", template, flags=re.S)
replacements = {
    "{{DATE}}": TODAY,
    "{{ISSUE}}": str(ISSUE),
    "{{TOPIC}}": TOPIC,
    "{{COUNTS}}": f"取词：未学习 40 + 复习 40 = 80 ｜ {word_count} 词 / {len(SENTENCES)} 条长难句 / {bold_count} 词融入",
    "{{SENTENCES}}": "\n".join(sent_html),
    "{{BREAKDOWN}}": "\n".join(break_html),
    "{{VOCAB_CARDS}}": "<table><thead><tr><th>word</th><th>音标</th><th>词性/释义</th><th>自拟短例句</th></tr></thead><tbody>"
                       + "\n".join(card_rows) + "</tbody></table>",
    "{{WORD_TABLE}}": "<table><thead><tr><th>word</th><th>来源</th><th>句中义或释义</th><th>是否融入文章</th></tr></thead><tbody>"
                      + "\n".join(word_rows) + "</tbody></table>",
    "{{WEEK_LINK}}": "../weeks/2026-W50.html",
    "{{PREV_LINK}}": '<a href="2026-12-12.html">上一期（第 9 期）</a>',
    "{{NEXT_LINK}}": "",
}
html = template
for key, val in replacements.items():
    html = html.replace(key, val)
assert "{{" not in html

out = ROOT / f"site/days/{TODAY}-第{ISSUE}期.html"
out.write_text(html, encoding="utf-8")

# ---------- plain text payload for WeCom ----------
lines = [
    f"每日长文精读 · {TODAY}（第 {ISSUE} 期）",
    f"今日主题：{TOPIC}",
    f"取词：未学习 40 + 复习 40 = 80 ｜ {word_count} 词 / {len(SENTENCES)} 处长难句 / {bold_count} 词融入",
    "", "一、英文原文（逐句对照）", "",
]
for tag, en, zh, note in SENTENCES:
    clean_en = re.sub(r"<[^>]+>", "", en)
    prefix = f"[{tag}] " if tag else ""
    lines.append(prefix + clean_en)
    lines.append("译：" + zh)
    if note:
        lines.append("〔注：" + note + "〕")
    lines.append("")
lines += ["二、长难句拆解", ""]
for title, main, mod, trans in BREAKDOWN:
    lines += [f"[{title.split(' ', 1)[0]}] {title.split(' ', 1)[1]}", f"主干：{main}", f"修饰：{mod}",
              f"参考译文：{trans}", ""]
lines += ["三、词汇卡片（未融入文章的其余词）", ""]
for lib, _n, w, m in all_words:
    if w in set(BOLD_HEADS.values()):
        continue
    lines.append(f"{w} {IPA[w]} {m} | 例：{EXAMPLES[w]}")
lines += ["", "四、今日 80 词总表", ""]
for lib, _n, w, m in all_words:
    meaning, used = (CONTEXT[w], "是") if w in CONTEXT else (m, "否")
    lines.append(f"{w} | {lib} | {meaning} | 融入:{used}")
text = "\n".join(lines)

# Split by UTF-8 bytes at line boundaries.
chunks, cur, size = [], [], 0
for line in text.split("\n"):
    b = len((line + "\n").encode("utf-8"))
    if size + b > 20000 and cur:
        chunks.append("\n".join(cur))
        cur, size = [], 0
    cur.append(line)
    size += b
if cur:
    chunks.append("\n".join(cur))
chunks[0] = "发给群聊『英语长文阅读』\n" + chunks[0]

tmp = Path(tempfile.gettempdir())
paths = []
for i, chunk in enumerate(chunks, 1):
    p = tmp / f"wecom_issue10_part{i}.txt"
    p.write_text(chunk, encoding="utf-8")
    paths.append(str(p))

print(json.dumps({
    "html": str(out), "word_count": word_count, "bold_count": bold_count,
    "breakdowns": len(BREAKDOWN), "cards": len(card_rows), "word_table_rows": len(word_rows),
    "payload_parts": [{"path": p, "bytes": len(Path(p).read_text(encoding="utf-8").encode("utf-8"))} for p in paths],
}, ensure_ascii=False, indent=2))
