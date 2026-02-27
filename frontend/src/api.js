export async function fetchQuestions() {
  const response = await fetch("/api/questions");
  if (!response.ok) {
    throw new Error("题库加载失败");
  }
  return response.json();
}

export async function submitAnswers(answers) {
  const response = await fetch("/api/submit", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ answers }),
  });

  const data = await response.json();
  if (!response.ok || !data.ok) {
    throw new Error(data.error || "提交失败");
  }
  return data.data;
}
