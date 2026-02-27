from dataclasses import dataclass


@dataclass(frozen=True)
class DimensionPair:
    key: str
    left_trait: str
    right_trait: str
    left_label: str
    right_label: str


DIMENSION_PAIRS = [
    DimensionPair("active_reflective", "active", "reflective", "活跃型", "沉思型"),
    DimensionPair("sensing_intuitive", "sensing", "intuitive", "感悟型", "直觉型"),
    DimensionPair("visual_verbal", "visual", "verbal", "视觉型", "言语型"),
    DimensionPair("sequential_global", "sequential", "global", "序列型", "综合型"),
]

TRAIT_EXPLANATIONS = {
    "active": "你更偏向活跃型，通常通过讨论、实践和即时反馈来强化理解。",
    "reflective": "你更偏向沉思型，通常通过独立思考与回顾来深化掌握。",
    "sensing": "你更偏向感悟型，更容易从具体事实、案例和步骤中学习。",
    "intuitive": "你更偏向直觉型，更擅长从概念、模式和创新角度理解内容。",
    "visual": "你更偏向视觉型，通过图表、流程图和示意图学习效果更好。",
    "verbal": "你更偏向言语型，通过文字、讲解和表达来巩固知识更有效。",
    "sequential": "你更偏向序列型，习惯按步骤线性推进并逐步建立理解。",
    "global": "你更偏向综合型，通常先把握整体框架再回看细节。",
}

TRAIT_SUGGESTIONS = {
    "active": ["每学完一个小节，立刻做1-2道练习题进行应用。", "每周安排一次小组讨论，把重点内容讲给同伴听。"],
    "reflective": ["学习后留10分钟写复盘笔记，总结关键概念与错误点。", "在进入新章节前，先回顾上一章并整理疑问清单。"],
    "sensing": ["优先从例题、真实案例和操作步骤入手，再抽象总结。", "为每个知识点配一条“可落地做法”，便于复现。"],
    "intuitive": ["先画知识结构图，再补细节，帮助快速定位重点。", "为每章设计1个“延伸问题”，训练概念迁移能力。"],
    "visual": ["将核心知识改写为思维导图或流程图，每章至少1张。", "使用颜色分层标注笔记：定义、方法、易错点分色处理。"],
    "verbal": ["采用“读-说-写”三步法：先读材料，再口头复述，最后简写结论。", "把复杂知识点整理成3-5句可复述的话术。"],
    "sequential": ["将学习任务拆成可勾选步骤，按顺序逐项完成。", "每完成一个步骤就进行小测，确保前后知识衔接。"],
    "global": ["先浏览整章目录与目标，建立全局地图后再精读。", "每周做一次跨章节串联，强化知识整体连接。"],
}


def build_questions() -> list[dict]:
    questions = []
    prompts = [
        "面对新知识时，你通常更倾向于：",
        "当你准备复习时，你更偏好：",
        "在课堂或培训中，你更容易被以下方式吸引：",
        "遇到复杂任务时，你通常会先：",
        "当学习进度受阻时，你更愿意：",
        "你认为更高效的学习材料通常是：",
        "在理解一个主题时，你更常见的路径是：",
        "你完成学习任务后，通常会：",
        "对待练习题时，你更偏向：",
        "在总结阶段，你更倾向于：",
        "需要长期记忆时，你更常使用：",
    ]

    for pair in DIMENSION_PAIRS:
        for index in range(11):
            question_id = len(questions) + 1
            prompt = prompts[index]
            questions.append(
                {
                    "id": question_id,
                    "text": f"第{question_id}题：{prompt}",
                    "optionA": f"A. 更符合{pair.left_label}倾向的方式",
                    "optionB": f"B. 更符合{pair.right_label}倾向的方式",
                    "dimension": pair.key,
                    "a_trait": pair.left_trait,
                    "b_trait": pair.right_trait,
                    "left_label": pair.left_label,
                    "right_label": pair.right_label,
                }
            )

    return questions


QUESTIONS = build_questions()
