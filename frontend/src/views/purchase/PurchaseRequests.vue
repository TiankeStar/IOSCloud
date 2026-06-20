<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>采购申请</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增申请
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="requests" class="glass-table" style="width: 100%">
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="product_name" label="商品名称" />
          <el-table-column prop="quantity" label="申请数量" width="90" />
          <el-table-column prop="estimated_price" label="预估单价" width="90" />
          <el-table-column prop="reason" label="申请理由" min-width="140" />
          <el-table-column prop="applicant_name" label="申请人" width="100" />
          <el-table-column prop="status" label="状态" width="90">
            <template #default="scope">
              <span :class="['glass-tag', getStatusTagClass(scope.row.status)]">{{ getStatusText(scope.row.status) }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="reject_reason" label="驳回理由" min-width="120" />
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="180" fixed="right">
            <template #default="scope">
              <el-button v-if="scope.row.status === 'pending'" size="small" class="glass-btn-primary" @click="approveRequest(scope.row.id)">审核通过</el-button>
              <el-button v-if="scope.row.status === 'pending'" size="small" class="glass-btn-danger" @click="openRejectForm(scope.row)">驳回</el-button>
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

    <el-dialog title="新增采购申请" :model-value="showAddForm" @update:model-value="showAddForm = $event" width="520px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-form-item label="商品">
          <el-select v-model="form.product_id" placeholder="请选择商品" class="glass-select" style="width: 100%">
            <el-option v-for="p in products" :key="p.id" :label="p.name" :value="p.id" />
          </el-select>
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="申请数量">
              <el-input type="number" v-model="form.quantity" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="预估单价">
              <el-input type="number" v-model="form.estimated_price" class="glass-input" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="申请理由">
          <el-input type="textarea" v-model="form.reason" class="glass-textarea" :rows="3" />
        </el-form-item>
        <el-form-item label="申请人ID">
          <el-input type="number" v-model="form.applicant_id" class="glass-input" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showAddForm = false">取消</el-button>
        <el-button class="glass-btn-primary" @click="submitForm">提交</el-button>
      </template>
    </el-dialog>

    <el-dialog title="驳回申请" :model-value="showRejectForm" @update:model-value="showRejectForm = $event" width="460px" class="glass-dialog">
      <el-form :model="rejectForm" label-width="80px" label-position="top">
        <el-form-item label="驳回理由">
          <el-input type="textarea" v-model="rejectForm.reason" class="glass-textarea" :rows="4" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button class="glass-btn-ghost" @click="showRejectForm = false">取消</el-button>
        <el-button class="glass-btn-danger" @click="submitReject">确认驳回</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { purchase, inventory } from '../../utils/api'

const requests = ref([])
const page = ref(1)
const size = ref(10)
const total = ref(0)
const showAddForm = ref(false)
const showRejectForm = ref(false)
const products = ref([])
const currentRejectId = ref(null)

const form = ref({ product_id: '', quantity: '', estimated_price: '', reason: '', applicant_id: 1 })
const rejectForm = ref({ reason: '' })

const getStatusType = (status) => {
  switch (status) { case 'pending': return 'warning'; case 'approved': return 'success'; case 'rejected': return 'danger'; default: return 'info' }
}
const getStatusText = (status) => {
  switch (status) { case 'pending': return '待审核'; case 'approved': return '已通过'; case 'rejected': return '已驳回'; default: return status }
}
const getStatusTagClass = (status) => {
  switch (status) { case 'pending': return 'tag-danger'; case 'approved': return 'tag-success'; case 'rejected': return 'tag-danger'; default: return '' }
}

const loadRequests = async () => {
  try { const response = await purchase.getRequests({ page: page.value, size: size.value }); if (response.code === 200) { requests.value = response.data.list; total.value = response.data.total } } catch (error) { console.error('加载采购申请失败', error) }
}
const loadProducts = async () => {
  try { const response = await inventory.getProducts({ size: 100 }); if (response.code === 200) products.value = response.data.list } catch (error) {}
}

const handleSizeChange = (val) => { size.value = val; loadRequests() }
const handleCurrentChange = (val) => { page.value = val; loadRequests() }

const submitForm = async () => {
  try {
    const response = await purchase.createRequest(form.value)
    if (response.code === 200) { alert('创建成功'); showAddForm.value = false; form.value = { product_id: '', quantity: '', estimated_price: '', reason: '', applicant_id: 1 }; loadRequests() }
    else { alert(response.message) }
  } catch (error) { alert('创建失败') }
}

const approveRequest = async (id) => {
  try { const response = await purchase.approveRequest(id); if (response.code === 200) { alert('审核通过'); loadRequests() } else { alert(response.message) } } catch (error) { alert('操作失败') }
}
const openAddForm = () => { showAddForm.value = true }
const openRejectForm = (row) => { currentRejectId.value = row.id; showRejectForm.value = true }
const submitReject = async () => {
  try { const response = await purchase.rejectRequest(currentRejectId.value, { reason: rejectForm.value.reason }); if (response.code === 200) { alert('驳回成功'); showRejectForm.value = false; rejectForm.value = { reason: '' }; loadRequests() } else { alert(response.message) } } catch (error) { alert('操作失败') }
}

onMounted(() => { loadRequests(); loadProducts() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.pagination-wrap { display: flex; justify-content: center; margin-top: 24px; }
</style>
