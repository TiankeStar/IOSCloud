<template>
  <div class="report-page">
    <div class="glass-page-header fade-in-up">
      <h2>利润报表</h2>
      <div class="filter-group">
        <el-date-picker v-model="startDate" type="date" placeholder="开始日期" class="glass-input" />
        <el-date-picker v-model="endDate" type="date" placeholder="结束日期" class="glass-input" />
        <el-button class="glass-btn-primary" @click="loadReport">查询</el-button>
      </div>
    </div>

    <div class="summary-grid fade-in-up" style="animation-delay: 0.1s;">
      <div class="summary-card glass-tile hover-lift">
        <div class="summary-title">销售总额</div>
        <div class="summary-value">{{ reportData.total_sales.toFixed(2) }}</div>
      </div>
      <div class="summary-card glass-tile hover-lift">
        <div class="summary-title">采购总额</div>
        <div class="summary-value">{{ reportData.total_purchase.toFixed(2) }}</div>
      </div>
      <div class="summary-card glass-tile hover-lift" style="border-color: rgba(16,185,129,0.3);">
        <div class="summary-title">净利润</div>
        <div class="summary-value" style="color: #10b981;">{{ reportData.profit.toFixed(2) }}</div>
      </div>
      <div class="summary-card glass-tile hover-lift">
        <div class="summary-title">利润率</div>
        <div class="summary-value">{{ reportData.profit_margin.toFixed(2) }}%</div>
      </div>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.15s;">
      <div class="panel-header"><h3 class="header-title">利润分析</h3></div>
      <div class="panel-body"><div ref="profitChart" class="chart"></div></div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import { report as reportApi } from '../../utils/api'

const startDate = ref(''); const endDate = ref('')
const profitChart = ref(null)

const reportData = ref({ total_sales: 0, total_purchase: 0, profit: 0, profit_margin: 0 })

const loadReport = async () => {
  try {
    const params = {}; if (startDate.value) params.start_date = startDate.value; if (endDate.value) params.end_date = endDate.value
    const r = await reportApi.getProfitReport(params)
    if (r.code === 200) { reportData.value = r.data; nextTick(() => renderChart()) }
  } catch (e) {}
}

const renderChart = () => {
  if (profitChart.value) {
    const c = echarts.init(profitChart.value)
    c.setOption({
      backgroundColor: 'transparent',
      tooltip: { trigger: 'axis', backgroundColor: 'rgba(255,255,255,0.95)', borderColor: 'rgba(255,255,255,0.5)', textStyle: { color: '#1f2937' }, borderRadius: 12 },
      legend: { data: ['销售总额', '采购总额', '净利润'], textStyle: { color: '#4b5563' } },
      grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
      xAxis: { type: 'category', data: ['本期'], axisLine: { lineStyle: { color: 'rgba(0,0,0,0.1)' } } },
      yAxis: { type: 'value', splitLine: { lineStyle: { color: 'rgba(0,0,0,0.05)' } } },
      series: [
        { name: '销售总额', type: 'bar', data: [reportData.value.total_sales], itemStyle: { color: 'rgba(102,126,234,0.8)', borderRadius: [6,6,0,0] } },
        { name: '采购总额', type: 'bar', data: [reportData.value.total_purchase], itemStyle: { color: 'rgba(240,147,251,0.8)', borderRadius: [6,6,0,0] } },
        { name: '净利润', type: 'bar', data: [reportData.value.profit], itemStyle: { color: 'rgba(16,185,129,0.8)', borderRadius: [6,6,0,0] } }
      ]
    })
  }
}

onMounted(() => { loadReport() })
</script>

<style scoped>
.report-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; flex-wrap: wrap; gap: 12px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.filter-group { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
.summary-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; margin-bottom: 24px; }
.summary-card { padding: 24px; text-align: center; }
.summary-title { color: #6b7280; font-size: 14px; font-weight: 600; margin-bottom: 8px; }
.summary-value { font-size: 28px; font-weight: 800; color: #1f2937; }
.panel-header { padding: 16px 28px; border-bottom: 1px solid rgba(255,255,255,0.3); background: linear-gradient(135deg, rgba(255,255,255,0.4) 0%, rgba(255,255,255,0.1) 100%); }
.header-title { font-size: 16px; font-weight: 800; color: #1f2937; margin: 0; }
.panel-body { padding: 20px 28px; }
.chart { height: 360px; }
@media (max-width: 1024px) { .summary-grid { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 640px) { .summary-grid { grid-template-columns: 1fr; } }
</style>
