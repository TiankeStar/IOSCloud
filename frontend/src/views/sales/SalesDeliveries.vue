<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>发货管理</h2>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="orders" class="glass-table" style="width: 100%">
          <el-table-column prop="order_no" label="订单编号" />
          <el-table-column prop="customer_name" label="客户" />
          <el-table-column prop="product_name" label="商品名称" />
          <el-table-column prop="quantity" label="数量" width="80" />
          <el-table-column prop="status" label="状态" width="90">
            <template #default="scope">
              <span :class="['glass-tag', scope.row.status === 'approved' ? 'tag-primary' : 'tag-success']">{{ getStatusText(scope.row.status) }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="100">
            <template #default="scope">
              <el-button v-if="scope.row.status === 'approved'" size="small" class="glass-btn-primary" @click="openDeliveryForm(scope.row)">发货</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <el-dialog title="发货" :model-value="showDeliveryForm" @update:model-value="showDeliveryForm = $event" width="520px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-form-item label="订单编号"><el-input :value="currentOrder.order_no" disabled class="glass-input" /></el-form-item>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="发货数量"><el-input type="number" v-model="form.quantity" class="glass-input" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="仓库"><el-select v-model="form.warehouse_id" class="glass-select" style="width: 100%"><el-option v-for="w in warehouses" :key="w.id" :label="w.name" :value="w.id" /></el-select></el-form-item></el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="物流单号"><el-input v-model="form.logistics_no" class="glass-input" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="物流公司"><el-input v-model="form.logistics_company" class="glass-input" /></el-form-item></el-col>
        </el-row>
        <el-form-item label="发货人ID"><el-input type="number" v-model="form.shipper_id" class="glass-input" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showDeliveryForm = false">取消</el-button>
        <el-button class="glass-btn-primary" @click="submitForm">确认发货</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { sales, inventory } from '../../utils/api'

const orders = ref([])
const showDeliveryForm = ref(false)
const warehouses = ref([])
const currentOrder = ref({})

const form = ref({ sales_order_id: '', quantity: '', warehouse_id: 1, shipper_id: 1, logistics_no: '', logistics_company: '' })

const getStatusText = (status) => { switch (status) { case 'pending': return '待审核'; case 'approved': return '已审核'; case 'delivered': return '已发货'; default: return status } }

const loadOrders = async () => { try { const r = await sales.getOrders({ status: 'approved', size: 100 }); if (r.code === 200) orders.value = r.data.list } catch (e) {} }
const loadWarehouses = async () => { try { const r = await inventory.getWarehouses(); if (r.code === 200) warehouses.value = r.data } catch (e) {} }

const openDeliveryForm = (row) => { currentOrder.value = row; form.value = { sales_order_id: row.id, quantity: row.quantity, warehouse_id: 1, shipper_id: 1, logistics_no: '', logistics_company: '' }; showDeliveryForm.value = true }
const submitForm = async () => { try { const r = await sales.createDelivery(form.value); if (r.code === 200) { alert('发货成功'); showDeliveryForm.value = false; loadOrders() } else { alert(r.message) } } catch (e) { alert('操作失败') } }

onMounted(() => { loadOrders(); loadWarehouses() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
</style>
