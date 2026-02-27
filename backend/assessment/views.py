import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_http_methods

from assessment.data import QUESTIONS
from assessment.services import evaluate


@require_GET
def health(request):
    return JsonResponse({"status": "ok"})


@require_GET
def questions(request):
    ordered_questions = sorted(QUESTIONS, key=lambda question: question["id"])
    payload = [
        {
            "id": question["id"],
            "text": question["text"],
            "optionA": question["optionA"],
            "optionB": question["optionB"],
        }
        for question in ordered_questions
    ]
    return JsonResponse({"total": len(payload), "items": payload})


@csrf_exempt
@require_http_methods(["POST", "OPTIONS"])
def submit(request):
    if request.method == "OPTIONS":
        return JsonResponse({}, status=204)

    try:
        body = json.loads(request.body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"ok": False, "error": "请求体格式错误，应为JSON。"}, status=400)

    answers = body.get("answers", [])
    if not isinstance(answers, list):
        return JsonResponse({"ok": False, "error": "answers字段必须为数组。"}, status=400)

    result = evaluate(answers)
    if not result["ok"]:
        return JsonResponse(result, status=400)

    return JsonResponse(result)
