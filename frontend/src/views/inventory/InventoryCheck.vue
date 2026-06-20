<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>库存盘点</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增盘点
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="inventoryList" class="glass-table" style="width: 100%">
          <el-table-column prop="product_name" label="商品名称" />
          <el-table-column prop="product_spec" label="规格" width="100" />
          <el-table-column prop="warehouse_name" label="仓库" />
          <el-table-column prop="quantity" label="系统库存" width="90" />
          <el-table-column prop="cost_price" label="成本价" width="90" />
          <el-table-column label="实际库存" width="120">
            <template #default="scope">
              <el-input type="number" v-model="scope.row.actual_quantity" class="glass-input" size="small" />
            </template>
          </el-table-column>
          <el-table-column prop="diff" label="差异" width="80">
            <template #default="scope">
              <span :style="{ color: scope.row.diff > 0 ? '#10b981' : scope.row.diff < 0 ? '#ef4444' : '#6b7280', fontWeight: 700 }">{{ scope.row.diff }}</span>
            </template>
          </el-table-column>
        </el-table>

        <div class="mt-4">
          <el-button class="glass-btn-primary" @click="submitCheck">确认盘点</el-button>
        </div>
      </div>
    </div>

    <el-dialog title="新增盘点" :model-value="showAddForm" @update:model-value="showAddForm = $event" width="520px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="商品"><el-select v-model="form.product_id" placeholder="请选择商品" class="glass-select" style="width: 100%"><el-option v-for="p in products" :key="p.id" :label="p.name" :value="p.id" /></el-select></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="仓库"><el-select v-model="form.warehouse_id" class="glass-select" style="width: 100%"><el-option v-for="w in warehouses" :key="w.id" :label="w.name" :value="w.id" /></el-select></el-form-item></el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="系统库存"><el-input v-model="form.system_quantity" disabled class="glass-input" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="实际库存"><el-input type="number" v-model="form.actual_quantity" class="glass-input" /></el-form-item></el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="盘点人ID"><el-input type="number" v-model="form.checker_id" class="glass-input" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="备注"><el-input type="textarea" v-model="form.remark" class="glass-textarea" :rows="2" /></el-form-item></el-col>
        </el-row>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showAddForm = false">取消</el-button>
        <el-button class="glass-btn-primary" @click="submitForm">提交盘点</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { inventory as inventoryApi } from '../../utils/api'

const inventoryList = ref([])
const showAddForm = ref(false)
const products = ref([])
const warehouses = ref([])

const form = ref({ product_id: '', warehouse_id: 1, system_quantity: 0, actual_quantity: '', checker_id: 1, remark: '' })

const loadInventory = async () => { try { const r = await inventoryApi.getInventory({ size: 100 }); if (r.code === 200) inventoryList.value = r.data.list.map(i => ({ ...i, actual_quantity: i.quantity, diff: 0 })) } catch (e) {} }
const loadProducts = async () => { try { const r = await inventoryApi.getProducts({ size: 100 }); if (r.code === 200) products.value = r.data.list } catch (e) {} }
const loadWarehouses = async () => { try { const r = await inventoryApi.getWarehouses(); if (r.code === 200) warehouses.value = r.data } catch (e) {} }

const openAddForm = () => { showAddForm.value = true }
const submitCheck = async () => {
  for (const item of inventoryList.value) {
    item.diff = item.actual_quantity - item.quantity
    if (item.diff !== 0) { try { await inventoryApi.createCheck({ product_id: item.product_id, warehouse_id: item.warehouse_id, system_quantity: item.quantity, actual_quantity: item.actual_quantity, checker_id: 1 }) } catch (e) {} }
  }
  alert('盘点完成'); loadInventory()
}
const submitForm = async () => {
  try { const r = await inventoryApi.createCheck(form.value); if (r.code === 200) { alert('盘点成功'); showAddForm.value = false; form.value = { product_id: '', warehouse_id: 1, system_quantity: 0, actual_quantity: '', checker_id: 1, remark: '' }; loadInventory() } else { alert(r.message) } } catch (e) { alert('操作失败') }
}

onMounted(() => { loadInventory(); loadProducts(); loadWarehouses() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.mt-4 { margin-top: 16px; }
</style>
