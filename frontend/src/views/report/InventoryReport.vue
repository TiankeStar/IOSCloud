<template>
  <div class="report-page">
    <div class="glass-page-header fade-in-up"><h2>库存报表</h2></div>

    <div class="summary-grid fade-in-up" style="animation-delay: 0.1s;">
      <div class="summary-card glass-tile hover-lift">
        <div class="summary-title">库存总数量</div>
        <div class="summary-value">{{ reportData.summary.total_quantity }}</div>
      </div>
      <div class="summary-card glass-tile hover-lift">
        <div class="summary-title">库存总金额</div>
        <div class="summary-value">{{ reportData.summary.total_cost.toFixed(2) }}</div>
      </div>
      <div class="summary-card glass-tile hover-lift">
        <div class="summary-title">商品种类</div>
        <div class="summary-value">{{ reportData.summary.product_count }}</div>
      </div>
      <div class="summary-card glass-tile hover-lift" style="border-color: rgba(245,158,11,0.3);">
        <div class="summary-title">库存不足</div>
        <div class="summary-value" style="color: #f59e0b;">{{ reportData.summary.low_stock_count }}</div>
      </div>
      <div class="summary-card glass-tile hover-lift" style="border-color: rgba(239,68,68,0.3);">
        <div class="summary-title">库存积压</div>
        <div class="summary-value" style="color: #ef4444;">{{ reportData.summary.high_stock_count }}</div>
      </div>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.15s;">
      <div class="panel-header"><h3 class="header-title">库存明细</h3></div>
      <div class="panel-body">
        <el-table :data="reportData.details" class="glass-table" style="width: 100%">
          <el-table-column prop="name" label="商品名称" />
          <el-table-column prop="spec" label="规格" width="100" />
          <el-table-column prop="warehouse_name" label="仓库" />
          <el-table-column prop="quantity" label="库存数量" width="90" />
          <el-table-column prop="cost_price" label="成本价" width="90" />
          <el-table-column prop="total_cost" label="库存金额" width="100" />
          <el-table-column prop="min_stock" label="库存下限" width="90" />
          <el-table-column prop="max_stock" label="库存上限" width="90" />
        </el-table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { report as reportApi } from '../../utils/api'

const reportData = ref({ summary: { total_quantity: 0, total_cost: 0, product_count: 0, low_stock_count: 0, high_stock_count: 0 }, details: [] })

const loadReport = async () => { try { const r = await reportApi.getInventoryReport(); if (r.code === 200) reportData.value = r.data } catch (e) {} }

onMounted(() => { loadReport() })
</script>

<style scoped>
.report-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.summary-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 20px; margin-bottom: 24px; }
.summary-card { padding: 24px; text-align: center; }
.summary-title { color: #6b7280; font-size: 14px; font-weight: 600; margin-bottom: 8px; }
.summary-value { font-size: 28px; font-weight: 800; color: #1f2937; }
.panel-header { padding: 16px 28px; border-bottom: 1px solid rgba(255,255,255,0.3); background: linear-gradient(135deg, rgba(255,255,255,0.4) 0%, rgba(255,255,255,0.1) 100%); }
.header-title { font-size: 16px; font-weight: 800; color: #1f2937; margin: 0; }
.panel-body { padding: 20px 28px; }
@media (max-width: 1024px) { .summary-grid { grid-template-columns: repeat(3, 1fr); } }
@media (max-width: 640px) { .summary-grid { grid-template-columns: repeat(2, 1fr); } }
</style>
