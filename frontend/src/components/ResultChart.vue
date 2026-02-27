<template>
  <div ref="chartRef" class="chart"></div>
</template>

<script setup>
import * as echarts from "echarts";
import { onBeforeUnmount, onMounted, ref, watch } from "vue";

const props = defineProps({
  dimensions: {
    type: Array,
    default: () => [],
  },
});

const chartRef = ref(null);
let chart;

function render() {
  if (!chartRef.value) {
    return;
  }

  if (!chart) {
    chart = echarts.init(chartRef.value);
  }

  const labels = props.dimensions.map(
    (item) => `${item.leftLabel}/${item.rightLabel}`
  );
  const values = props.dimensions.map((item) => item.leftScore - item.rightScore);

  chart.setOption({
    tooltip: {
      trigger: "axis",
    },
    xAxis: {
      type: "category",
      data: labels,
    },
    yAxis: {
      type: "value",
      min: -11,
      max: 11,
    },
    series: [
      {
        data: values,
        type: "bar",
      },
    ],
  });
}

onMounted(() => {
  render();
  window.addEventListener("resize", render);
});

watch(
  () => props.dimensions,
  () => {
    render();
  },
  { deep: true }
);

onBeforeUnmount(() => {
  window.removeEventListener("resize", render);
  if (chart) {
    chart.dispose();
  }
});
</script>

<style scoped>
.chart {
  width: 100%;
  height: 320px;
}
</style>
