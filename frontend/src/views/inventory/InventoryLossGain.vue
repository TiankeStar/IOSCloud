<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up"><h2>报损报溢</h2></div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-form :model="form" label-width="90px" label-position="top">
          <el-row :gutter="24">
            <el-col :xs="24" :md="12">
              <el-form-item label="类型"><el-select v-model="form.type" class="glass-select" style="width: 100%"><el-option label="报损" value="loss" /><el-option label="报溢" value="gain" /></el-select></el-form-item>
              <el-form-item label="商品"><el-select v-model="form.product_id" placeholder="请选择商品" class="glass-select" style="width: 100%"><el-option v-for="p in products" :key="p.id" :label="p.name" :value="p.id" /></el-select></el-form-item>
              <el-form-item label="仓库"><el-select v-model="form.warehouse_id" class="glass-select" style="width: 100%"><el-option v-for="w in warehouses" :key="w.id" :label="w.name" :value="w.id" /></el-select></el-form-item>
            </el-col>
            <el-col :xs="24" :md="12">
              <el-form-item label="数量"><el-input type="number" v-model="form.quantity" class="glass-input" /></el-form-item>
              <el-form-item label="申请人ID"><el-input type="number" v-model="form.applicant_id" class="glass-input" /></el-form-item>
            </el-col>
          </el-row>
          <el-form-item label="原因"><el-input type="textarea" v-model="form.reason" class="glass-textarea" :rows="3" /></el-form-item>
          <el-form-item><el-button class="glass-btn-primary" @click="submitForm" size="large">确认{{ form.type === 'loss' ? '报损' : '报溢' }}</el-button></el-form-item>
        </el-form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { inventory } from '../../utils/api'

const products = ref([])
const warehouses = ref([])

const form = ref({ type: 'loss', product_id: '', warehouse_id: 1, quantity: '', reason: '', applicant_id: 1 })

const loadProducts = async () => { try { const r = await inventory.getProducts({ size: 100 }); if (r.code === 200) products.value = r.data.list } catch (e) {} }
const loadWarehouses = async () => { try { const r = await inventory.getWarehouses(); if (r.code === 200) warehouses.value = r.data } catch (e) {} }

const submitForm = async () => {
  try { const r = await inventory.createLossGain(form.value); if (r.code === 200) { alert('操作成功'); form.value = { type: 'loss', product_id: '', warehouse_id: 1, quantity: '', reason: '', applicant_id: 1 } } else { alert(r.message) } } catch (e) { alert('操作失败') }
}

onMounted(() => { loadProducts(); loadWarehouses() })
</script>

<style scoped>
.crud-page { max-width: 1000px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 32px; }
</style>
