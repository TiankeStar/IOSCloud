<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>采购退货</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增退货
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="orders" class="glass-table" style="width: 100%">
          <el-table-column prop="order_no" label="订单编号" />
          <el-table-column prop="supplier_name" label="供应商" />
          <el-table-column prop="product_name" label="商品名称" />
          <el-table-column prop="quantity" label="订单数量" width="90" />
          <el-table-column prop="status" label="状态" width="80">
            <template #default="scope">
              <span :class="['glass-tag', scope.row.status === 'received' ? 'tag-success' : '']">{{ scope.row.status }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="100">
            <template #default="scope">
              <el-button v-if="scope.row.status === 'received'" size="small" class="glass-btn-danger" @click="showReturnForm(scope.row)">退货</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <el-dialog title="采购退货" :model-value="showAddForm" @update:model-value="showAddForm = $event" width="520px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-form-item label="采购订单">
          <el-select v-model="form.purchase_order_id" placeholder="请选择订单" class="glass-select" style="width: 100%">
            <el-option v-for="o in receivedOrders" :key="o.id" :label="o.order_no" :value="o.id" />
          </el-select>
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="退货数量">
              <el-input type="number" v-model="form.quantity" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="退货金额">
              <el-input type="number" v-model="form.return_amount" class="glass-input" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="退货原因">
          <el-input type="textarea" v-model="form.reason" class="glass-textarea" :rows="3" />
        </el-form-item>
        <el-form-item label="操作人ID">
          <el-input type="number" v-model="form.operator_id" class="glass-input" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showAddForm = false">取消</el-button>
        <el-button class="glass-btn-danger" @click="submitForm">提交退货</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { purchase } from '../../utils/api'

const orders = ref([])
const showAddForm = ref(false)
const receivedOrders = ref([])

const form = ref({ purchase_order_id: '', quantity: '', reason: '', return_amount: '', operator_id: 1 })

const loadOrders = async () => {
  try { const response = await purchase.getOrders({ size: 100 }); if (response.code === 200) orders.value = response.data.list } catch (error) {}
}
const loadReceivedOrders = async () => {
  try { const response = await purchase.getOrders({ status: 'received', size: 100 }); if (response.code === 200) receivedOrders.value = response.data.list } catch (error) {}
}

const openAddForm = () => { showAddForm.value = true }
const showReturnForm = (row) => { form.value.purchase_order_id = row.id; form.value.quantity = row.quantity; showAddForm.value = true }
const submitForm = async () => {
  try {
    const response = await purchase.createReturn(form.value)
    if (response.code === 200) { alert('退货成功'); showAddForm.value = false; form.value = { purchase_order_id: '', quantity: '', reason: '', return_amount: '', operator_id: 1 }; loadOrders(); loadReceivedOrders() }
    else { alert(response.message) }
  } catch (error) { alert('操作失败') }
}

onMounted(() => { loadOrders(); loadReceivedOrders() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
</style>
