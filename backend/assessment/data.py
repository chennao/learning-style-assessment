import json
from pathlib import Path


DIMENSION_CONFIG = {
    "活跃型-沉思型": {
        "key": "active_reflective",
        "a_trait": "active",
        "b_trait": "reflective",
        "left_label": "活跃型",
        "right_label": "沉思型",
    },
    "感悟型-直觉型": {
        "key": "sensing_intuitive",
        "a_trait": "sensing",
        "b_trait": "intuitive",
        "left_label": "感悟型",
        "right_label": "直觉型",
    },
    "视觉型-言语型": {
        "key": "visual_verbal",
        "a_trait": "visual",
        "b_trait": "verbal",
        "left_label": "视觉型",
        "right_label": "言语型",
    },
    "序列型-综合型": {
        "key": "sequential_global",
        "a_trait": "sequential",
        "b_trait": "global",
        "left_label": "序列型",
        "right_label": "综合型",
    },
}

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

OFFICIAL_INTERPRETATIONS = {
    "active": {
        "labelCn": "活跃型（A）",
        "labelEn": "Active (A)",
        "textCn": "学习者偏好通过“做”来理解知识，喜欢讨论、小组合作、动手实践，能立即应用所学内容。",
        "textEn": "Learners prefer to understand by doing—they enjoy discussions, group work, hands-on practice, and applying what they have learned immediately.",
    },
    "reflective": {
        "labelCn": "沉思型（B）",
        "labelEn": "Reflective (B)",
        "textCn": "学习者偏好通过“思考”来理解知识，需要时间反思信息、独立梳理思路，在行动前会充分考虑不同角度。",
        "textEn": "Learners prefer to understand by thinking—they need time to reflect on information, process ideas independently, and consider different perspectives before acting.",
    },
    "sensing": {
        "labelCn": "感悟型（A）",
        "labelEn": "Sensing (A)",
        "textCn": "学习者关注事实、细节和实际应用，偏好具体案例、分步指导和实操技能。",
        "textEn": "Learners focus on facts, details, and practical applications, preferring concrete examples and step-by-step instructions.",
    },
    "intuitive": {
        "labelCn": "直觉型（B）",
        "labelEn": "Intuitive (B)",
        "textCn": "学习者关注概念、理论和观点关联，偏好抽象思考、创新探索和可能性分析。",
        "textEn": "Learners focus on concepts, theories, and connections between ideas, preferring abstract thinking and innovation.",
    },
    "visual": {
        "labelCn": "视觉型（A）",
        "labelEn": "Visual (A)",
        "textCn": "学习者通过图片、图表、示意图、视频等视觉工具记忆和理解知识效果更佳。",
        "textEn": "Learners remember and understand information best through visual aids such as pictures, diagrams, graphs, charts, and videos.",
    },
    "verbal": {
        "labelCn": "言语型（B）",
        "labelEn": "Verbal (B)",
        "textCn": "学习者通过文字、讲解、讨论、阅读等语言信息记忆和理解知识效果更佳。",
        "textEn": "Learners remember and understand information best through words—written text, verbal explanations, discussions, and reading.",
    },
    "sequential": {
        "labelCn": "序列型（A）",
        "labelEn": "Sequential (A)",
        "textCn": "学习者偏好线性、按步骤学习，遵循逻辑顺序掌握知识，擅长拆解复杂任务。",
        "textEn": "Learners prefer to learn in a linear, step-by-step manner and master knowledge by following a logical sequence.",
    },
    "global": {
        "labelCn": "综合型（B）",
        "labelEn": "Global (B)",
        "textCn": "学习者偏好先掌握整体框架再补充细节，常在关联不同信息时产生顿悟。",
        "textEn": "Learners prefer to first grasp the overall framework and then fill in the details, often having aha moments.",
    },
}

OFFICIAL_RESULT_NOTES = [
    "ILS测评的是学习偏好，而非能力高低，不存在“好”与“坏”的风格。",
    "学习风格会随年龄、经验和学习任务变化而调整。",
    "使用ILS的核心目的是理解个体偏好，并采用更匹配的学习或教学策略。",
]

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


def _normalize_dimension(value: str) -> str:
    return value.replace(" ", "").replace("–", "-").replace("—", "-")


def build_questions() -> list[dict]:
    source_path = Path(__file__).resolve().parents[2] / "docs" / "ILS-question.json"
    with source_path.open("r", encoding="utf-8") as file:
        payload = json.load(file)

    official_questions = payload.get("questions", [])
    if len(official_questions) != 44:
        raise ValueError("官方题库必须包含44道题。")

    questions = []
    for expected_id, raw_question in enumerate(official_questions, start=1):
        question_id = int(raw_question.get("question_id", 0))
        if question_id != expected_id:
            raise ValueError(f"官方题库顺序异常：第{expected_id}位题号应为{expected_id}，实际为{question_id}。")

        options = raw_question.get("options", [])
        option_a = next((item for item in options if item.get("option_code") == "A"), None)
        option_b = next((item for item in options if item.get("option_code") == "B"), None)
        if option_a is None or option_b is None:
            raise ValueError(f"第{question_id}题缺少A/B选项。")

        normalized_dimension = _normalize_dimension(str(raw_question.get("dimension_cn", "")))
        dimension = DIMENSION_CONFIG.get(normalized_dimension)
        if dimension is None:
            raise ValueError(f"第{question_id}题维度无法识别：{raw_question.get('dimension_cn', '')}")

        questions.append(
            {
                "id": question_id,
                "text": f"第{question_id}题：{raw_question.get('question_cn', '')}",
                "textEn": raw_question.get("question_en", ""),
                "optionA": f"A. {option_a.get('option_cn', '')}",
                "optionB": f"B. {option_b.get('option_cn', '')}",
                "optionAEn": option_a.get("option_en", ""),
                "optionBEn": option_b.get("option_en", ""),
                "dimension": dimension["key"],
                "a_trait": dimension["a_trait"],
                "b_trait": dimension["b_trait"],
                "left_label": dimension["left_label"],
                "right_label": dimension["right_label"],
            }
        )

    return questions


QUESTIONS = build_questions()
