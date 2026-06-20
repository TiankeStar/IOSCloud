<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>采购订单</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增订单
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="orders" class="glass-table" style="width: 100%">
          <el-table-column prop="order_no" label="订单编号" />
          <el-table-column prop="supplier_name" label="供应商" />
          <el-table-column prop="product_name" label="商品名称" />
          <el-table-column prop="quantity" label="数量" width="80" />
          <el-table-column prop="unit_price" label="单价" width="90" />
          <el-table-column prop="total_amount" label="总价" width="100" />
          <el-table-column prop="delivery_date" label="交货日期" width="120" />
          <el-table-column prop="payment_method" label="付款方式" width="100" />
          <el-table-column prop="status" label="状态" width="90">
            <template #default="scope">
              <span :class="['glass-tag', getStatusTagClass(scope.row.status)]">{{ getStatusText(scope.row.status) }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="220" fixed="right">
            <template #default="scope">
              <el-button v-if="scope.row.status === 'pending'" size="small" class="glass-btn-primary" @click="approveOrder(scope.row.id)">审核</el-button>
              <el-button size="small" class="glass-btn-ghost" @click="editOrder(scope.row)">编辑</el-button>
              <el-button size="small" class="glass-btn-danger" @click="deleteOrder(scope.row.id)">删除</el-button>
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

    <el-dialog
      title="采购订单"
      :model-value="showAddForm"
      @update:model-value="showAddForm = $event"
      width="600px"
      class="glass-dialog"
      :close-on-click-modal="false"
    >
      <el-form :model="form" label-width="80px" label-position="top">
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="供应商">
              <el-select v-model="form.supplier_id" placeholder="请选择供应商" class="glass-select" style="width: 100%">
                <el-option v-for="s in suppliers" :key="s.id" :label="s.name" :value="s.id" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="商品">
              <el-select v-model="form.product_id" placeholder="请选择商品" class="glass-select" style="width: 100%">
                <el-option v-for="p in products" :key="p.id" :label="p.name" :value="p.id" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="8">
            <el-form-item label="数量">
              <el-input type="number" v-model="form.quantity" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="单价">
              <el-input type="number" v-model="form.unit_price" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="总价">
              <el-input type="number" v-model="form.total_amount" class="glass-input" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="交货日期">
              <el-date-picker v-model="form.delivery_date" type="date" style="width: 100%" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="付款方式">
              <el-select v-model="form.payment_method" class="glass-select" style="width: 100%">
                <el-option label="现金" value="cash" />
                <el-option label="转账" value="transfer" />
                <el-option label="支票" value="check" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="备注">
          <el-input type="textarea" v-model="form.remark" class="glass-textarea" :rows="3" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showAddForm = false">取消</el-button>
        <el-button class="glass-btn-primary" @click="submitForm">提交</el-button>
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
const suppliers = ref([])
const products = ref([])

const form = ref({
  supplier_id: '', product_id: '', quantity: '', unit_price: '',
  total_amount: '', delivery_date: '', payment_method: '', remark: ''
})

const getStatusType = (status) => {
  switch (status) {
    case 'pending': return 'warning'
    case 'approved': return 'success'
    case 'received': return 'info'
    default: return 'info'
  }
}
const getStatusText = (status) => {
  switch (status) {
    case 'pending': return '待审核'
    case 'approved': return '已审核'
    case 'received': return '已验收'
    default: return status
  }
}
const getStatusTagClass = (status) => {
  switch (status) {
    case 'pending': return 'tag-danger'
    case 'approved': return 'tag-primary'
    case 'received': return 'tag-success'
    default: return ''
  }
}

const loadOrders = async () => {
  try {
    const response = await purchase.getOrders({ page: page.value, size: size.value })
    if (response.code === 200) { orders.value = response.data.list; total.value = response.data.total }
  } catch (error) { console.error('加载采购订单失败', error) }
}
const loadSuppliers = async () => {
  try { const response = await purchase.getSuppliers({ size: 100 }); if (response.code === 200) suppliers.value = response.data.list } catch (error) {}
}
const loadProducts = async () => {
  try { const response = await inventory.getProducts({ size: 100 }); if (response.code === 200) products.value = response.data.list } catch (error) {}
}

const handleSizeChange = (val) => { size.value = val; loadOrders() }
const handleCurrentChange = (val) => { page.value = val; loadOrders() }

const submitForm = async () => {
  try {
    const response = await purchase.createOrder(form.value)
    if (response.code === 200) {
      alert('创建成功')
      showAddForm.value = false
      form.value = { supplier_id: '', product_id: '', quantity: '', unit_price: '', total_amount: '', delivery_date: '', payment_method: '', remark: '' }
      loadOrders()
    } else { alert(response.message) }
  } catch (error) { alert('创建失败') }
}

const approveOrder = async (id) => {
  try { const response = await purchase.approveOrder(id); if (response.code === 200) { alert('审核通过'); loadOrders() } else { alert(response.message) } } catch (error) { alert('操作失败') }
}
const openAddForm = () => { showAddForm.value = true }
const editOrder = async (row) => { form.value = { ...row }; showAddForm.value = true }
const deleteOrder = async (id) => {
  if (!confirm('确定删除此订单？')) return
  try { const response = await purchase.deleteOrder(id); if (response.code === 200) { alert('删除成功'); loadOrders() } else { alert(response.message) } } catch (error) { alert('操作失败') }
}

onMounted(() => { loadOrders(); loadSuppliers(); loadProducts() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.pagination-wrap { display: flex; justify-content: center; margin-top: 24px; }
</style>
