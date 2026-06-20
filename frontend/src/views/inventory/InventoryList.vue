<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up"><h2>库存台账</h2></div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="inventoryList" class="glass-table" style="width: 100%">
          <el-table-column prop="product_name" label="商品名称" />
          <el-table-column prop="product_spec" label="规格" width="100" />
          <el-table-column prop="warehouse_name" label="仓库" />
          <el-table-column prop="quantity" label="当前库存" width="90" />
          <el-table-column prop="min_stock" label="库存下限" width="90" />
          <el-table-column prop="max_stock" label="库存上限" width="90" />
          <el-table-column prop="cost_price" label="成本价" width="90" />
          <el-table-column prop="total_cost" label="库存金额" width="100" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="scope">
              <span :class="['glass-tag', getStatusTagClass(scope.row)]">{{ getStatusText(scope.row) }}</span>
            </template>
          </el-table-column>
        </el-table>

        <div class="pagination-wrap">
          <el-pagination
            @size-change="handleSizeChange" @current-change="handleCurrentChange"
            :current-page="page" :page-sizes="[10, 20, 50]" :page-size="size"
            layout="total, sizes, prev, pager, next, jumper" :total="total" class="glass-pagination"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { inventory as inventoryApi } from '../../utils/api'

const inventoryList = ref([])
const page = ref(1); const size = ref(10); const total = ref(0)

const getStatusType = (row) => { if (row.quantity < row.min_stock) return 'danger'; if (row.quantity > row.max_stock) return 'warning'; return 'success' }
const getStatusText = (row) => { if (row.quantity < row.min_stock) return '库存不足'; if (row.quantity > row.max_stock) return '库存积压'; return '正常' }
const getStatusTagClass = (row) => { if (row.quantity < row.min_stock) return 'tag-danger'; if (row.quantity > row.max_stock) return 'tag-danger'; return 'tag-success' }

const loadInventory = async () => { try { const r = await inventoryApi.getInventory({ page: page.value, size: size.value }); if (r.code === 200) { inventoryList.value = r.data.list; total.value = r.data.total } } catch (e) {} }
const handleSizeChange = (v) => { size.value = v; loadInventory() }
const handleCurrentChange = (v) => { page.value = v; loadInventory() }

onMounted(() => { loadInventory() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.pagination-wrap { display: flex; justify-content: center; margin-top: 24px; }
</style>
