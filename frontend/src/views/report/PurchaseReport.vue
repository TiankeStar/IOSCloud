<template>
  <div class="report-page">
    <div class="glass-page-header fade-in-up">
      <h2>采购报表</h2>
      <div class="filter-group">
        <el-date-picker v-model="startDate" type="date" placeholder="开始日期" class="glass-input" />
        <el-date-picker v-model="endDate" type="date" placeholder="结束日期" class="glass-input" />
        <el-button class="glass-btn-primary" @click="loadReport">查询</el-button>
      </div>
    </div>

    <div class="summary-grid fade-in-up" style="animation-delay: 0.1s;">
      <div class="summary-card glass-tile hover-lift">
        <div class="summary-title">采购总金额</div>
        <div class="summary-value">{{ reportData.summary.total_amount.toFixed(2) }}</div>
      </div>
      <div class="summary-card glass-tile hover-lift">
        <div class="summary-title">采购总数量</div>
        <div class="summary-value">{{ reportData.summary.total_quantity }}</div>
      </div>
      <div class="summary-card glass-tile hover-lift">
        <div class="summary-title">订单数量</div>
        <div class="summary-value">{{ reportData.summary.order_count }}</div>
      </div>
    </div>

    <el-row :gutter="24" class="fade-in-up" style="animation-delay: 0.15s;">
      <el-col :xs="24" :md="12">
        <div class="glass-panel chart-panel">
          <div class="panel-header"><h3 class="header-title">供应商采购金额排名</h3></div>
          <div class="panel-body"><div ref="supplierChart" class="chart"></div></div>
        </div>
      </el-col>
      <el-col :xs="24" :md="12">
        <div class="glass-panel chart-panel">
          <div class="panel-header"><h3 class="header-title">商品采购数量排名</h3></div>
          <div class="panel-body"><div ref="productChart" class="chart"></div></div>
        </div>
      </el-col>
    </el-row>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.2s;">
      <div class="panel-header"><h3 class="header-title">采购明细</h3></div>
      <div class="panel-body">
        <el-table :data="reportData.details" class="glass-table" style="width: 100%">
          <el-table-column prop="order_no" label="订单编号" />
          <el-table-column prop="supplier_name" label="供应商" />
          <el-table-column prop="product_name" label="商品名称" />
          <el-table-column prop="quantity" label="数量" width="80" />
          <el-table-column prop="unit_price" label="单价" width="90" />
          <el-table-column prop="total_amount" label="总价" width="100" />
          <el-table-column prop="created_at" label="采购日期" width="180" />
        </el-table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import { report as reportApi } from '../../utils/api'

const startDate = ref(''); const endDate = ref('')
const supplierChart = ref(null); const productChart = ref(null)

const reportData = ref({ summary: { total_amount: 0, total_quantity: 0, order_count: 0 }, supplier_ranking: [], product_ranking: [], details: [] })

const loadReport = async () => {
  try {
    const params = {}; if (startDate.value) params.start_date = startDate.value; if (endDate.value) params.end_date = endDate.value
    const r = await reportApi.getPurchaseReport(params)
    if (r.code === 200) { reportData.value = r.data; nextTick(() => renderCharts()) }
  } catch (e) {}
}

const renderCharts = () => {
  if (supplierChart.value) {
    const c = echarts.init(supplierChart.value)
    c.setOption({
      backgroundColor: 'transparent',
      tooltip: { backgroundColor: 'rgba(255,255,255,0.95)', borderColor: 'rgba(255,255,255,0.5)', textStyle: { color: '#1f2937' }, borderRadius: 12 },
      xAxis: { type: 'category', data: reportData.value.supplier_ranking.map(s => s.name), axisLine: { lineStyle: { color: 'rgba(0,0,0,0.1)' } } },
      yAxis: { type: 'value', splitLine: { lineStyle: { color: 'rgba(0,0,0,0.05)' } } },
      series: [{ type: 'bar', data: reportData.value.supplier_ranking.map(s => s.amount), itemStyle: { color: 'rgba(102,126,234,0.7)', borderRadius: [6,6,0,0] } }]
    })
  }
  if (productChart.value) {
    const c = echarts.init(productChart.value)
    c.setOption({
      backgroundColor: 'transparent',
      tooltip: { backgroundColor: 'rgba(255,255,255,0.95)', borderColor: 'rgba(255,255,255,0.5)', textStyle: { color: '#1f2937' }, borderRadius: 12 },
      xAxis: { type: 'category', data: reportData.value.product_ranking.map(p => p.name), axisLine: { lineStyle: { color: 'rgba(0,0,0,0.1)' } } },
      yAxis: { type: 'value', splitLine: { lineStyle: { color: 'rgba(0,0,0,0.05)' } } },
      series: [{ type: 'bar', data: reportData.value.product_ranking.map(p => p.quantity), itemStyle: { color: 'rgba(118,75,162,0.7)', borderRadius: [6,6,0,0] } }]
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
.summary-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-bottom: 24px; }
.summary-card { padding: 24px; text-align: center; }
.summary-title { color: #6b7280; font-size: 14px; font-weight: 600; margin-bottom: 8px; }
.summary-value { font-size: 28px; font-weight: 800; color: #1f2937; }
.panel-header { padding: 16px 28px; border-bottom: 1px solid rgba(255,255,255,0.3); background: linear-gradient(135deg, rgba(255,255,255,0.4) 0%, rgba(255,255,255,0.1) 100%); }
.header-title { font-size: 16px; font-weight: 800; color: #1f2937; margin: 0; }
.panel-body { padding: 20px 28px; }
.chart-panel { margin-bottom: 24px; overflow: hidden; }
.chart { height: 320px; }
@media (max-width: 768px) { .summary-grid { grid-template-columns: 1fr; } .glass-page-header { flex-direction: column; align-items: flex-start; } }
</style>
