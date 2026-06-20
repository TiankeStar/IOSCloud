<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>库存预警</h2>
      <el-button class="glass-btn-ghost" @click="loadAlerts"><el-icon><RefreshRight /></el-icon> 刷新</el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="alerts" class="glass-table" style="width: 100%">
          <el-table-column prop="product_name" label="商品名称" />
          <el-table-column prop="product_spec" label="规格" width="100" />
          <el-table-column prop="warehouse_name" label="仓库" />
          <el-table-column prop="current_stock" label="当前库存" width="90" />
          <el-table-column prop="min_stock" label="库存下限" width="90" />
          <el-table-column prop="max_stock" label="库存上限" width="90" />
          <el-table-column prop="type" label="预警类型" width="120">
            <template #default="scope">
              <span :class="['glass-tag', scope.row.type === 'low' ? 'tag-danger' : 'tag-primary']">
                {{ scope.row.type === 'low' ? '库存不足' : '库存积压' }}
              </span>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RefreshRight } from '@element-plus/icons-vue'
import { inventory } from '../../utils/api'

const alerts = ref([])

const loadAlerts = async () => { try { const r = await inventory.getAlerts(); if (r.code === 200) alerts.value = r.data } catch (e) {} }

onMounted(() => { loadAlerts() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
</style>
