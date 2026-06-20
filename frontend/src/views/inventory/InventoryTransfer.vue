<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up"><h2>库存调拨</h2></div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-form :model="form" label-width="90px" label-position="top">
          <el-row :gutter="24">
            <el-col :xs="24" :md="12">
              <el-form-item label="商品"><el-select v-model="form.product_id" placeholder="请选择商品" class="glass-select" style="width: 100%"><el-option v-for="p in products" :key="p.id" :label="p.name" :value="p.id" /></el-select></el-form-item>
              <el-form-item label="调出仓库"><el-select v-model="form.from_warehouse_id" class="glass-select" style="width: 100%"><el-option v-for="w in warehouses" :key="w.id" :label="w.name" :value="w.id" /></el-select></el-form-item>
              <el-form-item label="调入仓库"><el-select v-model="form.to_warehouse_id" class="glass-select" style="width: 100%"><el-option v-for="w in warehouses" :key="w.id" :label="w.name" :value="w.id" /></el-select></el-form-item>
            </el-col>
            <el-col :xs="24" :md="12">
              <el-form-item label="调拨数量"><el-input type="number" v-model="form.quantity" class="glass-input" /></el-form-item>
              <el-form-item label="可用库存"><el-input :value="availableStock" disabled class="glass-input" /></el-form-item>
              <el-form-item label="操作人ID"><el-input type="number" v-model="form.operator_id" class="glass-input" /></el-form-item>
            </el-col>
          </el-row>
          <el-form-item label="备注"><el-input type="textarea" v-model="form.remark" class="glass-textarea" :rows="3" /></el-form-item>
          <el-form-item><el-button class="glass-btn-primary" @click="submitForm" size="large">确认调拨</el-button></el-form-item>
        </el-form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { inventory } from '../../utils/api'

const products = ref([])
const warehouses = ref([])

const form = ref({ product_id: '', from_warehouse_id: '', to_warehouse_id: '', quantity: '', operator_id: 1, remark: '' })

const availableStock = computed(() => 0)

const loadProducts = async () => { try { const r = await inventory.getProducts({ size: 100 }); if (r.code === 200) products.value = r.data.list } catch (e) {} }
const loadWarehouses = async () => { try { const r = await inventory.getWarehouses(); if (r.code === 200) warehouses.value = r.data } catch (e) {} }

const submitForm = async () => {
  try { const r = await inventory.createTransfer(form.value); if (r.code === 200) { alert('调拨成功'); form.value = { product_id: '', from_warehouse_id: '', to_warehouse_id: '', quantity: '', operator_id: 1, remark: '' } } else { alert(r.message) } } catch (e) { alert('操作失败') }
}

onMounted(() => { loadProducts(); loadWarehouses() })
</script>

<style scoped>
.crud-page { max-width: 1000px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 32px; }
</style>
