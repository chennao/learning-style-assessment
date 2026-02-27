<template>
  <main class="container">
    <section v-if="step === 'start'" class="card">
      <h1>所罗门学习风格测评</h1>
      <p>44题，约3分钟，了解你的学习偏好。</p>
      <button class="primary" @click="startAssessment">开始测评</button>
    </section>

    <section v-else-if="step === 'quiz'" class="card">
      <header class="quiz-header">
        <h2>在线测评</h2>
        <span>第 {{ currentPage + 1 }} / {{ totalPages }} 页</span>
      </header>

      <div class="progress-wrap">
        <div class="progress" :style="{ width: progress + '%' }"></div>
      </div>
      <p class="summary">已作答 {{ answeredCount }} / {{ questions.length }}</p>

      <div class="page-questions">
        <article v-for="question in pageQuestions" :key="question.id" class="question-card">
          <h3 class="question">{{ question.text }}</h3>
          <div class="actions">
            <button
              class="choice"
              :class="{ selected: answersMap[question.id] === 'A' }"
              @click="selectChoice(question.id, 'A')"
            >
              {{ question.optionA }}
            </button>
            <button
              class="choice"
              :class="{ selected: answersMap[question.id] === 'B' }"
              @click="selectChoice(question.id, 'B')"
            >
              {{ question.optionB }}
            </button>
          </div>
        </article>
      </div>

      <div class="pager-actions">
        <button class="choice" :disabled="currentPage === 0" @click="goPreviousPage">上一页</button>
        <button
          v-if="currentPage < totalPages - 1"
          class="primary"
          :disabled="!isCurrentPageAnswered"
          @click="goNextPage"
        >
          下一页
        </button>
        <button
          v-else
          class="primary"
          :disabled="!canSubmit"
          @click="submitAll"
        >
          提交
        </button>
      </div>
    </section>

    <section v-else-if="step === 'loading'" class="card">
      <h2>正在生成测评结果...</h2>
      <p>请稍候，系统正在计算你的学习风格。</p>
    </section>

    <section v-else class="card result">
      <h2>测评结果</h2>
      <p class="summary">{{ result.summary }}</p>

      <ResultChart :dimensions="result.dimensions" />

      <div class="dimension-list">
        <article v-for="item in result.dimensions" :key="item.dimension" class="dimension-item">
          <h3>{{ item.leftLabel }} / {{ item.rightLabel }}：{{ item.dominantLabel }}</h3>
          <p>{{ item.description }}</p>
          <small>分值：{{ item.leftLabel }} {{ item.leftScore }} - {{ item.rightLabel }} {{ item.rightScore }}</small>
        </article>
      </div>

      <section class="advice">
        <h3>学习建议</h3>
        <ul>
          <li v-for="text in result.recommendations" :key="text">{{ text }}</li>
        </ul>
      </section>

      <button class="primary" @click="resetAssessment">重新测评</button>
    </section>

    <p v-if="errorMessage" class="error">{{ errorMessage }}</p>
  </main>
</template>

<script setup>
import { computed, ref } from "vue";
import { fetchQuestions, submitAnswers } from "./api";
import ResultChart from "./components/ResultChart.vue";

const PAGE_SIZE = 4;
const step = ref("start");
const questions = ref([]);
const currentPage = ref(0);
const answersMap = ref({});
const result = ref({ dimensions: [], recommendations: [], summary: "" });
const errorMessage = ref("");

const totalPages = computed(() => Math.ceil(questions.value.length / PAGE_SIZE));
const pageQuestions = computed(() => {
  const start = currentPage.value * PAGE_SIZE;
  return questions.value.slice(start, start + PAGE_SIZE);
});
const answeredCount = computed(() => Object.keys(answersMap.value).length);
const isCurrentPageAnswered = computed(() => {
  if (pageQuestions.value.length === 0) {
    return false;
  }
  return pageQuestions.value.every((question) => Boolean(answersMap.value[question.id]));
});
const canSubmit = computed(
  () => answeredCount.value === questions.value.length && questions.value.length > 0
);
const progress = computed(() => {
  if (questions.value.length === 0) {
    return 0;
  }
  return Math.round((answeredCount.value / questions.value.length) * 100);
});

async function startAssessment() {
  errorMessage.value = "";
  try {
    const data = await fetchQuestions();
    questions.value = [...data.items].sort((a, b) => a.id - b.id);
    answersMap.value = {};
    currentPage.value = 0;
    step.value = "quiz";
  } catch (error) {
    errorMessage.value = error.message;
  }
}

function selectChoice(questionId, choice) {
  answersMap.value = {
    ...answersMap.value,
    [questionId]: choice,
  };
}

function goPreviousPage() {
  if (currentPage.value === 0) {
    return;
  }
  currentPage.value -= 1;
}

function goNextPage() {
  if (!isCurrentPageAnswered.value) {
    errorMessage.value = "请先完成本页4道题后再进入下一页。";
    return;
  }
  errorMessage.value = "";
  if (currentPage.value < totalPages.value - 1) {
    currentPage.value += 1;
  }
}

async function submitAll() {
  if (!canSubmit.value) {
    errorMessage.value = "请先完成全部题目后再提交。";
    return;
  }

  step.value = "loading";
  errorMessage.value = "";

  const orderedAnswers = Object.entries(answersMap.value)
    .map(([questionId, choice]) => ({ questionId: Number(questionId), choice }))
    .sort((a, b) => a.questionId - b.questionId);

  try {
    const data = await submitAnswers(orderedAnswers);
    result.value = data;
    step.value = "result";
  } catch (error) {
    errorMessage.value = error.message;
    step.value = "quiz";
  }
}

function resetAssessment() {
  step.value = "start";
  questions.value = [];
  currentPage.value = 0;
  answersMap.value = {};
  result.value = { dimensions: [], recommendations: [], summary: "" };
  errorMessage.value = "";
}
</script>
