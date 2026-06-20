<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>采购验收</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增验收
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="orders" class="glass-table" style="width: 100%">
          <el-table-column prop="order_no" label="订单编号" />
          <el-table-column prop="supplier_name" label="供应商" />
          <el-table-column prop="product_name" label="商品名称" />
          <el-table-column prop="quantity" label="订单数量" width="90" />
          <el-table-column prop="status" label="状态" width="90">
            <template #default="scope">
              <span :class="['glass-tag', getStatusTagClass(scope.row.status)]">{{ getStatusText(scope.row.status) }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="100">
            <template #default="scope">
              <el-button v-if="scope.row.status === 'approved'" size="small" class="glass-btn-primary" @click="showReceiptForm(scope.row)">验收</el-button>
            </template>
          </el-table-column>
        </el-table>

        <div class="pagination-wrap">
          <el-pagination
            @size-change="handleSizeChange"
            @current-change="handleCurrentChange"
            :current-page="page"
            :page-sizes="[10, 20, 50]"
            :page-size="size"
            layout="total, sizes, prev, pager, next, jumper"
            :total="total"
            class="glass-pagination"
          />
        </div>
      </div>
    </div>

    <el-dialog title="采购验收" :model-value="showAddForm" @update:model-value="showAddForm = $event" width="520px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-form-item label="采购订单">
          <el-select v-model="form.purchase_order_id" placeholder="请选择订单" class="glass-select" style="width: 100%">
            <el-option v-for="o in pendingOrders" :key="o.id" :label="o.order_no" :value="o.id" />
          </el-select>
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="验收数量">
              <el-input type="number" v-model="form.quantity" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="验收状态">
              <el-select v-model="form.status" class="glass-select" style="width: 100%">
                <el-option label="合格" value="合格" />
                <el-option label="不合格" value="不合格" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="仓库">
              <el-select v-model="form.warehouse_id" class="glass-select" style="width: 100%">
                <el-option v-for="w in warehouses" :key="w.id" :label="w.name" :value="w.id" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="验收人ID">
              <el-input type="number" v-model="form.receiver_id" class="glass-input" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="备注">
          <el-input type="textarea" v-model="form.remark" class="glass-textarea" :rows="3" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showAddForm = false">取消</el-button>
        <el-button class="glass-btn-primary" @click="submitForm">提交验收</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { purchase, inventory } from '../../utils/api'

const orders = ref([])
const page = ref(1)
const size = ref(10)
const total = ref(0)
const showAddForm = ref(false)
const pendingOrders = ref([])
const warehouses = ref([])

const form = ref({ purchase_order_id: '', quantity: '', status: '合格', warehouse_id: 1, receiver_id: 1, remark: '' })

const getStatusType = (status) => { switch (status) { case 'pending': return 'warning'; case 'approved': return 'info'; case 'received': return 'success'; default: return 'info' } }
const getStatusText = (status) => { switch (status) { case 'pending': return '待审核'; case 'approved': return '已审核'; case 'received': return '已验收'; default: return status } }
const getStatusTagClass = (status) => { switch (status) { case 'pending': return 'tag-danger'; case 'approved': return 'tag-primary'; case 'received': return 'tag-success'; default: return '' } }

const loadOrders = async () => {
  try { const response = await purchase.getOrders({ page: page.value, size: size.value }); if (response.code === 200) { orders.value = response.data.list; total.value = response.data.total } } catch (error) {}
}
const loadPendingOrders = async () => {
  try { const response = await purchase.getOrders({ status: 'approved', size: 100 }); if (response.code === 200) pendingOrders.value = response.data.list } catch (error) {}
}
const loadWarehouses = async () => {
  try { const response = await inventory.getWarehouses(); if (response.code === 200) warehouses.value = response.data } catch (error) {}
}

const handleSizeChange = (val) => { size.value = val; loadOrders() }
const handleCurrentChange = (val) => { page.value = val; loadOrders() }

const openAddForm = () => { showAddForm.value = true }
const showReceiptForm = (row) => { form.value.purchase_order_id = row.id; form.value.quantity = row.quantity; showAddForm.value = true }
const submitForm = async () => {
  try {
    const response = await purchase.createReceipt(form.value)
    if (response.code === 200) { alert('验收成功'); showAddForm.value = false; form.value = { purchase_order_id: '', quantity: '', status: '合格', warehouse_id: 1, receiver_id: 1, remark: '' }; loadOrders(); loadPendingOrders() }
    else { alert(response.message) }
  } catch (error) { alert('操作失败') }
}

onMounted(() => { loadOrders(); loadPendingOrders(); loadWarehouses() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.pagination-wrap { display: flex; justify-content: center; margin-top: 24px; }
</style>
