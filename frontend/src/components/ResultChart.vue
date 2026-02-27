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
      formatter: (params) => {
        const target = params?.[0];
        if (!target) {
          return "";
        }
        const dimension = props.dimensions[target.dataIndex];
        return `${dimension.leftLabel}/${dimension.rightLabel}<br/>官方分值：${dimension.officialScore}（${dimension.intensityLabel}）<br/>A/B计数：${dimension.leftScore}/${dimension.rightScore}`;
      },
    },
    xAxis: {
      type: "category",
      data: labels,
      axisLabel: {
        formatter: (value, index) => `${value}\n${props.dimensions[index]?.officialScore || ""}`,
      },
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
        label: {
          show: true,
          position: "top",
          formatter: (param) => props.dimensions[param.dataIndex]?.officialScore || "",
        },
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
