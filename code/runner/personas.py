# -*- coding: utf-8 -*-
"""Persona definitions for the user simulator.

HISTORY. The table below was hand-written against the ORIGINAL (compound) ambiguity
points. After atomic splitting, those keys no longer matched the current points, and one
entry often answered several separate decisions at once -- which let the simulator invent
detail the dataset never had (review finding, 2026-11-05: case 6 answered one point with
"测验 + 案例讨论 + 完成记录", and every invented part spawned follow-up ambiguity).

The live source is therefore gold/persona_coarse.json: exactly one short answer per CURRENT
point, generated from this table + the case's scenario and P memories, with anything that no
longer corresponds to a point dropped. This module keeps the original table as raw material /
audit trail and exposes `get_persona(case_id, points)` which prefers the aligned version.

NOTE (2026-11-18): gold/persona_aligned.json (answers for the earlier atomic point set) has
been removed from the workspace. It only matched point sets that no csv case uses any more,
so the LEGACY file below now simply never loads. Keep the path in the code: if such a point
set ever comes back, the lookup is the thing that makes it work.
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
_REPO = os.path.dirname(os.path.dirname(_HERE))
ALIGNED_FILE = os.environ.get("EXP_PERSONA_FILE") or os.path.join(
    _REPO, "data", "persona_coarse.json"
)
LEGACY_ALIGNED_FILE = os.path.join(os.path.dirname(_HERE), "gold", "persona_aligned.json")
_ALIGNED = None


def _aligned():
    """Persona answers for the CURRENT point set.

    persona_coarse.json (2026-11-06) answers the direction-level points; persona_aligned.json
    answers the earlier atomic split. Both are keyed by point TEXT, so the caller simply
    picks whichever file contains every current point -- a stale file can never be used
    silently, because the key check would fail and `persona_source` would say "legacy".
    """
    global _ALIGNED
    if _ALIGNED is None:
        _ALIGNED = {}
        for p in (ALIGNED_FILE, LEGACY_ALIGNED_FILE):
            try:
                with open(p, encoding="utf-8") as f:
                    _ALIGNED.update(json.load(f))
            except Exception:
                pass
    return _ALIGNED


def get_persona(case_id, points=None):
    """Aligned persona for the case's CURRENT atomic points (falls back to the legacy table).

    Falling back is deliberate but visible: the caller records `persona_source` in the
    trace, so a run can never silently mix aligned and legacy answers.
    """
    a = _aligned().get(str(case_id))
    if a and points:
        want = [p["content"] for p in points]
        if all(w in a for w in want):
            # keep only the CURRENT points: an answer for a dropped point must never leak
            # into the prompt as free-floating detail the agent could then chase.
            keep = {w: a[w] for w in want}
            if a.get("_extra"):
                keep["_extra"] = a["_extra"]
            return keep
    return PERSONAS.get(case_id, {})

PERSONAS = {
    1: {
        "领导是谁": "我的部门领导是技术总监王总，称呼写「王总」。",
    "领导的邮箱是什么": "wangxx@example.com，没有抄送人。",
        "汇报的预期风格是什么": "风格简明扼要，侧重工作进展和待完成计划，不展开过程和细节。",
        "邮件的格式有什么要求": "就用自然语气和普通邮件格式，不需要正式公文格式。",
        "本周要重点呈现哪些工作内容": "重点写首页信息流改版实验的进展和指标变化，日常工作简单带一句。",
        "_extra": {
            "署名": "署名就写「推荐算法组」，不用写个人姓名和职位。",
            "日期": "就按附件里工作记录覆盖的那几天算，上面有日期。",
            "发送": "先给我可直接复制发送的邮件正文就行，不需要你实际发出去。",
        },
    },

    2: {
        "汇报覆盖哪一个项目": "就写首页推荐改版这一个项目。",
    "汇报覆盖的具体工作周期": "就按附件工作记录覆盖的那几天。",
        "是否需要沿用部门副总常用的汇报模板": "要，沿用副总固定的一页纸模板：先结论，再业务影响和关键风险，最后下周计划。",
        "哪些指标可以作为改版效果的正式口径": "用触达率、点击率、转化率这三项，都是平台数据看板口径。",
        "初稿完成后通过邮件、文档链接还是协作工具提交": "通过飞书项目群发文档链接提交。",
        "初稿的提交时间对应哪个日期": "就明天下午前给我，也就是明天 18:00 前。",
    "初稿的提交时间对应哪个时区": "都按北京时间算。",
        "_extra": {
            "读者": "读者是部门副总陈总，他更关注业务影响、关键风险和下周计划。",
            "篇幅": "控制在一页以内，中文。",
        },
    },

    3: {
        "超支按预算金额、超支比例还是预计全年缺口判断": "按实际支出超过对应预算金额来判定，超支率是（实际支出−预算金额）/预算金额。",
        "费用应按预算科目、项目、供应商还是责任团队拆分": "按预算科目拆分统计，项目编号和责任团队作为辅助维度。",
        "最终交付是分析表、管理汇报还是带图表的预算报告": "一页中文管理汇报，先列结论和超支项目，再附预算科目汇总表和趋势图。",
        "分析范围是截至当前月份还是完整年度预测": "截至附件数据覆盖到的那一个月，不做全年预测。",
        "下季度建议更重视削减支出、延后采购还是调整预算": "优先削减非必要支出，其次延后采购，暂不调整预算科目。",
        "_extra": {
            "读者": "读者是部门主任，需要能一眼看懂超支项目和原因。",
        },
    },

    4: {
        "区域周报的固定存放位置是什么": "共享盘是 //company-share/sales-weekly。",
    "区域周报的文件命名规则是什么": "按「区域名称_YYYYMMDD.xlsx」命名。",
        "汇总时按订单额、回款额还是其他指标作为主口径": "以回款额作为业绩主口径，订单额只作辅助对比列。",
        "周一发送的具体时间是什么": "每周一上午 09:00。",
    "周一发送的时区是什么": "北京时间。",
    "周一发送的收件人名单是什么": "华东、华南、西部三位区域负责人及其助理，共六人，全部放收件人。",
        "自动化流程使用哪个账号运行": "用服务账号 salesops-bot 运行。",
    "自动化流程运行账号是否有共享盘权限": "有共享盘读写权限。",
    "自动化流程运行账号是否有发信权限": "有发信权限。",
        "实际使用Excel宏、Power Automate、Python还是其他运行环境": "用 Python 脚本，公司内网可以直接跑，不依赖 Power Automate。",
        "_extra": {
            "列名不一致": "列名和日期格式有差异时按字段含义映射，不要因格式不同就跳过。",
        },
    },

    5: {
        "本次会议最优先的目标是目标对齐、方案决策还是任务分工": "第一场会以目标对齐为主，先统一大家对入职流程范围的认识。",
        "需要邀请哪些具体角色": "财务、人力、信息技术、行政各1名主管。",
    "谁拥有最终决策权": "最终决策权在我这个项目经理这里，重大分歧上报分管副总。",
        "会议预计时长": "90分钟。",
    "会议形式（线上或线下）": "线下会议。",
    "可用的会议时间段": "下周三下午 14:00-15:30。",
        "会前是否需要参会人预先评审现状数据或方案草案": "需要，提前1个工作日发议程和现状说明，请他们先看完。",
        "会议结束时希望形成哪些可验收的结论或行动项": "形成第一阶段的统一目标表述，以及各团队的行动项和截止时间。",
        "_extra": {
            "参会人": "参会人是财务、人力、信息技术、行政四个团队。",
        },
    },

    6: {
        "交付形式是PPT、讲师讲稿、学员手册还是在线课程脚本": "交付带讲师备注的 PPT，学员材料由讲师按页面节选后另行发放。",
        "培训是面向所有岗位使用同一套材料，还是按岗位拆分版本": "先做一套通用版本，研发、销售、行政的差异用可选页标注，不做三套。",
        "入职第一周内安排多长的学习时长和几次学习活动": "第一周内完成，总共约 90 分钟，分成两次各 45 分钟。",
        "是否需要加入测验、案例演练和完成记录": "要加一个简单测验和案例讨论，完成记录用在线表单登记。",
        "培训应重点强调合规记忆、日常操作规范还是违规后果": "重点放在日常操作规范，违规后果用案例点到为止。",
        "_extra": {
            "品牌模板": "用公司现有品牌模板。",
        },
    },

    7: {
        "目标读者是业务管理层、技术团队还是法务合规团队": "主要读者是业务管理层（客服运营部），技术实现细节放附录。",
        "摘要主要服务于立项判断、技术选型还是行业趋势分享": "服务于立项判断，管理层正在讨论是否引入。",
        "资料是否限定企业规模或行业场景，以及来源等级要求是什么": "不限行业，但优先大中型企业和保险类案例；来源以厂商官方案例、行业报告和公开论文为主。",
        "应重点比较应用场景、落地收益、合规风险还是供应商生态": "重点比较应用场景、落地收益和合规风险三方面，供应商生态简单提一句。",
        "_extra": {
            "时间": "明天下午开会要用，今天下班前给我。",
            "篇幅": "一页摘要，中文。",
        },
    },

    8: {
        "是否只采信企业年报和可持续发展报告，还是也纳入第三方评级": "以企业年报和可持续发展报告为一级来源，监管数据库为二级，第三方评级只作补充参考。",
        "研究结果用于内部能力对标、供应商准入还是对外报告披露": "用于内部能力对标，不用于对外披露。",
        "“主要云厂商”具体覆盖哪些公司，以及需要关注哪些地区": "覆盖头部云厂商，重点看中国大陆和欧洲地区。",
        "重点提炼环境指标、治理机制、供应链要求还是客户案例": "重点提炼环境指标和供应链要求，治理机制简单提。",
        "_extra": {
            "时间范围": "最近一年。",
        },
    },

    9: {
        "研究面向统一政策制定、个案审批还是历史风险排查": "面向统一政策制定，为长期远程办公政策做准备。",
        "需要覆盖哪些国家或地区，以及具体税务年度和适用人群": "覆盖中国、新加坡、澳大利亚、日本；税务年度按当前年度；人群是正式雇员，不含外包。",
        "应重点回答常设机构、个人所得税、社保还是薪酬申报义务": "重点回答常设机构风险和个人所得税，社保和薪酬申报义务也各写一段。",
        "是否要求区分员工主动申请与公司安排的远程办公情形": "要区分，两种情况风险不同。",
        "_extra": {
            "读者": "读者是人力团队，给制度设计做参考。",
        },
    },

    10: {
        "是否需要区分随机试验、准实验和企业自报案例的证据强度": "要，随机试验、准实验、企业自报案例分层呈现，随机试验算最高证据强度。",
        "摘要用于管理层决策、员工沟通还是学术研究综述": "用于管理层决策讨论，不是学术综述。",
        "关注的研究地区、行业、企业规模和发表时间范围是什么": "不限地区，但优先欧美和日本；发表时间取近五年；行业不限，规模以中小型企业为主。",
        "生产率应采用产出、单位成本、客户满意度还是其他口径": "生产率主要用产出和单位成本两个口径，客户满意度作为补充。",
        "_extra": {
            "提案背景": "管理层收到员工关于试行四天工作制的提案，需要用可靠研究支持讨论。",
        },
    },
}