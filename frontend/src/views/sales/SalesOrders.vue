<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>销售订单</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增订单
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="orders" class="glass-table" style="width: 100%">
          <el-table-column prop="order_no" label="订单编号" />
          <el-table-column prop="customer_name" label="客户" />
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
          <el-table-column label="操作" width="280" fixed="right">
            <template #default="scope">
              <el-button v-if="scope.row.status === 'pending'" size="small" class="glass-btn-primary" @click="approveOrder(scope.row.id)">审核</el-button>
              <el-button v-if="scope.row.status === 'approved'" size="small" class="glass-btn-primary" @click="openDeliveryForm(scope.row)">发货</el-button>
              <el-button size="small" class="glass-btn-ghost" @click="editOrder(scope.row)">编辑</el-button>
              <el-button size="small" class="glass-btn-danger" @click="deleteOrder(scope.row.id)">删除</el-button>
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

    <el-dialog :title="isEdit ? '编辑销售订单' : '新增销售订单'" :model-value="showAddForm" @update:model-value="showAddForm = $event" width="600px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="客户">
              <el-select v-model="form.customer_id" placeholder="请选择客户" class="glass-select" style="width: 100%"><el-option v-for="c in customers" :key="c.id" :label="c.name" :value="c.id" /></el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="商品">
              <el-select v-model="form.product_id" placeholder="请选择商品" class="glass-select" style="width: 100%"><el-option v-for="p in products" :key="p.id" :label="p.name" :value="p.id" /></el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="8"><el-form-item label="数量"><el-input type="number" v-model="form.quantity" class="glass-input" /></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="单价"><el-input type="number" v-model="form.unit_price" class="glass-input" /></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="总价"><el-input type="number" v-model="form.total_amount" class="glass-input" /></el-form-item></el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="交货日期"><el-date-picker v-model="form.delivery_date" type="date" style="width: 100%" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="付款方式"><el-select v-model="form.payment_method" class="glass-select" style="width: 100%"><el-option label="现金" value="cash" /><el-option label="转账" value="transfer" /><el-option label="支票" value="check" /></el-select></el-form-item></el-col>
        </el-row>
        <el-form-item label="备注"><el-input type="textarea" v-model="form.remark" class="glass-textarea" :rows="3" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showAddForm = false">取消</el-button>
        <el-button class="glass-btn-primary" @click="submitForm">提交</el-button>
      </template>
    </el-dialog>

    <el-dialog title="发货" :model-value="showDeliveryForm" @update:model-value="showDeliveryForm = $event" width="520px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="deliveryForm" label-width="80px" label-position="top">
        <el-form-item label="订单编号"><el-input :value="currentOrder.order_no" disabled class="glass-input" /></el-form-item>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="发货数量"><el-input type="number" v-model="deliveryForm.quantity" class="glass-input" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="仓库"><el-select v-model="deliveryForm.warehouse_id" class="glass-select" style="width: 100%"><el-option v-for="w in warehouses" :key="w.id" :label="w.name" :value="w.id" /></el-select></el-form-item></el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="物流单号"><el-input v-model="deliveryForm.logistics_no" class="glass-input" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="物流公司"><el-input v-model="deliveryForm.logistics_company" class="glass-input" /></el-form-item></el-col>
        </el-row>
        <el-form-item label="发货人ID"><el-input type="number" v-model="deliveryForm.shipper_id" class="glass-input" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showDeliveryForm = false">取消</el-button>
        <el-button class="glass-btn-primary" @click="submitDelivery">确认发货</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { sales, inventory } from '../../utils/api'

const orders = ref([])
const page = ref(1); const size = ref(10); const total = ref(0)
const showAddForm = ref(false); const showDeliveryForm = ref(false)
const isEdit = ref(false); const currentId = ref(null)
const customers = ref([]); const products = ref([]); const warehouses = ref([])
const currentOrder = ref({})

const form = ref({ customer_id: '', product_id: '', quantity: '', unit_price: '', total_amount: '', delivery_date: '', payment_method: '', remark: '' })
const deliveryForm = ref({ sales_order_id: '', quantity: '', warehouse_id: 1, shipper_id: 1, logistics_no: '', logistics_company: '' })

const getStatusType = (s) => { switch (s) { case 'pending': return 'warning'; case 'approved': return 'info'; case 'delivered': return 'success'; case 'paid': return 'success'; case 'returned': return 'danger'; default: return 'info' } }
const getStatusText = (s) => { switch (s) { case 'pending': return '待审核'; case 'approved': return '已审核'; case 'delivered': return '已发货'; case 'paid': return '已回款'; case 'returned': return '已退货'; default: return s } }
const getStatusTagClass = (s) => { switch (s) { case 'pending': return 'tag-danger'; case 'approved': return 'tag-primary'; case 'delivered': return 'tag-success'; case 'paid': return 'tag-success'; case 'returned': return 'tag-danger'; default: return '' } }

const loadOrders = async () => { try { const r = await sales.getOrders({ page: page.value, size: size.value }); if (r.code === 200) { orders.value = r.data.list; total.value = r.data.total } } catch (e) { console.error(e) } }
const loadCustomers = async () => { try { const r = await sales.getCustomers({ size: 100 }); if (r.code === 200) customers.value = r.data.list } catch (e) {} }
const loadProducts = async () => { try { const r = await inventory.getProducts({ size: 100 }); if (r.code === 200) products.value = r.data.list } catch (e) {} }
const loadWarehouses = async () => { try { const r = await inventory.getWarehouses(); if (r.code === 200) warehouses.value = r.data } catch (e) {} }

const handleSizeChange = (v) => { size.value = v; loadOrders() }
const handleCurrentChange = (v) => { page.value = v; loadOrders() }

const submitForm = async () => {
  try {
    let response
    if (isEdit.value) response = await sales.updateOrder(currentId.value, form.value)
    else response = await sales.createOrder(form.value)
    if (response.code === 200) { alert(isEdit.value ? '更新成功' : '创建成功'); showAddForm.value = false; isEdit.value = false; form.value = { customer_id: '', product_id: '', quantity: '', unit_price: '', total_amount: '', delivery_date: '', payment_method: '', remark: '' }; loadOrders() }
    else { alert(response.message) }
  } catch (e) { alert('操作失败') }
}
const approveOrder = async (id) => { try { const r = await sales.approveOrder(id); if (r.code === 200) { alert('审核通过'); loadOrders() } else { alert(r.message) } } catch (e) { alert('操作失败') } }
const openDeliveryForm = (row) => { currentOrder.value = row; deliveryForm.value = { sales_order_id: row.id, quantity: row.quantity, warehouse_id: 1, shipper_id: 1, logistics_no: '', logistics_company: '' }; showDeliveryForm.value = true }
const submitDelivery = async () => { try { const r = await sales.createDelivery(deliveryForm.value); if (r.code === 200) { alert('发货成功'); showDeliveryForm.value = false; loadOrders() } else { alert(r.message) } } catch (e) { alert('操作失败') } }
const openAddForm = () => { showAddForm.value = true }
const editOrder = (row) => { currentId.value = row.id; form.value = { ...row }; isEdit.value = true; showAddForm.value = true }
const deleteOrder = async (id) => { if (!confirm('确定删除此订单？')) return; try { const r = await sales.deleteOrder(id); if (r.code === 200) { alert('删除成功'); loadOrders() } else { alert(r.message) } } catch (e) { alert('操作失败') } }

onMounted(() => { loadOrders(); loadCustomers(); loadProducts(); loadWarehouses() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.pagination-wrap { display: flex; justify-content: center; margin-top: 24px; }
</style>
