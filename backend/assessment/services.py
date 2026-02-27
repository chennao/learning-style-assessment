from assessment.data import (
    OFFICIAL_INTERPRETATIONS,
    OFFICIAL_RESULT_NOTES,
    QUESTIONS,
    TRAIT_EXPLANATIONS,
    TRAIT_SUGGESTIONS,
)


def _normalize_answers(raw_answers: list[dict]) -> dict[int, str]:
    answer_map: dict[int, str] = {}
    for item in raw_answers:
        question_id = item.get("questionId")
        choice = str(item.get("choice", "")).upper()
        if isinstance(question_id, int) and choice in {"A", "B"}:
            answer_map[question_id] = choice
    return answer_map


def _intensity_meta(score_value: int) -> dict[str, str]:
    if score_value <= 3:
        return {"level": "weak", "label": "弱偏好"}
    if score_value <= 7:
        return {"level": "moderate", "label": "中等偏好"}
    return {"level": "strong", "label": "强偏好"}


def evaluate(raw_answers: list[dict]) -> dict:
    answer_map = _normalize_answers(raw_answers)
    expected_ids = {question["id"] for question in QUESTIONS}
    missing_ids = sorted(list(expected_ids - set(answer_map.keys())))

    if missing_ids:
        return {
            "ok": False,
            "error": "答案不完整，请完成全部题目后再提交。",
            "missingQuestionIds": missing_ids,
        }

    trait_scores: dict[str, int] = {}
    dimension_scores: dict[str, dict] = {}

    for question in QUESTIONS:
        choice = answer_map[question["id"]]
        selected_trait = question["a_trait"] if choice == "A" else question["b_trait"]
        trait_scores[selected_trait] = trait_scores.get(selected_trait, 0) + 1

        dimension_key = question["dimension"]
        if dimension_key not in dimension_scores:
            dimension_scores[dimension_key] = {
                "dimension": dimension_key,
                "leftLabel": question["left_label"],
                "rightLabel": question["right_label"],
                "leftScore": 0,
                "rightScore": 0,
            }

        if choice == "A":
            dimension_scores[dimension_key]["leftScore"] += 1
        else:
            dimension_scores[dimension_key]["rightScore"] += 1

    dimensions = []
    strongest = None
    trait_map = {
        "活跃型": "active",
        "沉思型": "reflective",
        "感悟型": "sensing",
        "直觉型": "intuitive",
        "视觉型": "visual",
        "言语型": "verbal",
        "序列型": "sequential",
        "综合型": "global",
    }

    for item in dimension_scores.values():
        left_score = item["leftScore"]
        right_score = item["rightScore"]
        dominant_label = item["leftLabel"] if left_score >= right_score else item["rightLabel"]
        dominance = abs(left_score - right_score)
        score_letter = "A" if left_score >= right_score else "B"
        intensity = _intensity_meta(dominance)
        dominant_trait = (
            "active"
            if dominant_label == "活跃型"
            else "reflective"
            if dominant_label == "沉思型"
            else "sensing"
            if dominant_label == "感悟型"
            else "intuitive"
            if dominant_label == "直觉型"
            else "visual"
            if dominant_label == "视觉型"
            else "verbal"
            if dominant_label == "言语型"
            else "sequential"
            if dominant_label == "序列型"
            else "global"
        )

        left_trait = trait_map[item["leftLabel"]]
        right_trait = trait_map[item["rightLabel"]]

        result = {
            **item,
            "dominantLabel": dominant_label,
            "dominance": dominance,
            "scoreValue": dominance,
            "scoreLetter": score_letter,
            "officialScore": f"{dominance}{score_letter}",
            "intensityLevel": intensity["level"],
            "intensityLabel": intensity["label"],
            "description": TRAIT_EXPLANATIONS[dominant_trait],
            "officialInterpretation": {
                "selected": OFFICIAL_INTERPRETATIONS[dominant_trait],
                "left": OFFICIAL_INTERPRETATIONS[left_trait],
                "right": OFFICIAL_INTERPRETATIONS[right_trait],
            },
        }
        dimensions.append(result)

        if strongest is None or result["dominance"] > strongest["dominance"]:
            strongest = result

    top_trait_key = trait_map[strongest["dominantLabel"]] if strongest else "visual"
    recommendations = TRAIT_SUGGESTIONS[top_trait_key][:2]

    return {
        "ok": True,
        "data": {
            "dimensions": dimensions,
            "strongestStyle": strongest["dominantLabel"] if strongest else "视觉型",
            "summary": f"你当前最突出的学习倾向是{strongest['dominantLabel']}（{strongest['officialScore']}，{strongest['intensityLabel']}），建议优先采用与该风格匹配的学习方法。" if strongest else "测评完成。",
            "recommendations": recommendations,
            "resultNotes": OFFICIAL_RESULT_NOTES,
            "disclaimer": "本测评反映的是当前学习偏好，不代表能力高低。",
        },
    }
