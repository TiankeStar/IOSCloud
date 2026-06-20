<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>回款管理</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增回款
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="orders" class="glass-table" style="width: 100%">
          <el-table-column prop="order_no" label="订单编号" />
          <el-table-column prop="customer_name" label="客户" />
          <el-table-column prop="total_amount" label="订单金额" width="100" />
          <el-table-column prop="paid_amount" label="已回款" width="90" />
          <el-table-column prop="status" label="状态" width="90">
            <template #default="scope">
              <span :class="['glass-tag', scope.row.status === 'paid' ? 'tag-success' : 'tag-primary']">{{ getStatusText(scope.row.status) }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="100">
            <template #default="scope">
              <el-button v-if="scope.row.status !== 'paid'" size="small" class="glass-btn-primary" @click="showPaymentForm(scope.row)">回款</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <el-dialog title="回款" :model-value="showAddForm" @update:model-value="showAddForm = $event" width="520px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-form-item label="销售订单">
          <el-select v-model="form.sales_order_id" placeholder="请选择订单" class="glass-select" style="width: 100%"><el-option v-for="o in pendingOrders" :key="o.id" :label="o.order_no" :value="o.id" /></el-select>
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="回款金额"><el-input type="number" v-model="form.amount" class="glass-input" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="回款方式"><el-select v-model="form.payment_method" class="glass-select" style="width: 100%"><el-option label="现金" value="cash" /><el-option label="转账" value="transfer" /><el-option label="支票" value="check" /></el-select></el-form-item></el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="回款日期"><el-date-picker v-model="form.payment_date" type="date" style="width: 100%" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="回款人ID"><el-input type="number" v-model="form.payer_id" class="glass-input" /></el-form-item></el-col>
        </el-row>
        <el-form-item label="备注"><el-input type="textarea" v-model="form.remark" class="glass-textarea" :rows="3" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showAddForm = false">取消</el-button>
        <el-button class="glass-btn-primary" @click="submitForm">确认回款</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { sales } from '../../utils/api'

const orders = ref([])
const showAddForm = ref(false)
const pendingOrders = ref([])

const form = ref({ sales_order_id: '', amount: '', payment_date: '', payment_method: '', payer_id: 1, remark: '' })

const getStatusText = (s) => { switch (s) { case 'pending': return '待审核'; case 'approved': return '已审核'; case 'delivered': return '已发货'; case 'paid': return '已回款'; default: return s } }

const loadOrders = async () => { try { const r = await sales.getOrders({ size: 100 }); if (r.code === 200) orders.value = r.data.list.map(o => ({ ...o, paid_amount: 0 })) } catch (e) {} }
const loadPendingOrders = async () => { try { const r = await sales.getOrders({ status: 'delivered', size: 100 }); if (r.code === 200) pendingOrders.value = r.data.list } catch (e) {} }

const openAddForm = () => { showAddForm.value = true }
const showPaymentForm = (row) => { form.value.sales_order_id = row.id; form.value.amount = row.total_amount; showAddForm.value = true }
const submitForm = async () => {
  try { const r = await sales.createPayment(form.value); if (r.code === 200) { alert('回款成功'); showAddForm.value = false; form.value = { sales_order_id: '', amount: '', payment_date: '', payment_method: '', payer_id: 1, remark: '' }; loadOrders(); loadPendingOrders() } else { alert(r.message) } } catch (e) { alert('操作失败') }
}

onMounted(() => { loadOrders(); loadPendingOrders() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
</style>
