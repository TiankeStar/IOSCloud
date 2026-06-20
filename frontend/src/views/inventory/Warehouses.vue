<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>仓库管理</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增仓库
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="warehouses" class="glass-table" style="width: 100%">
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="name" label="仓库名称" />
          <el-table-column prop="address" label="地址" min-width="160" />
          <el-table-column prop="manager" label="负责人" width="100" />
          <el-table-column prop="phone" label="联系电话" width="140" />
          <el-table-column prop="is_default" label="默认仓库" width="100">
            <template #default="scope">
              <span :class="['glass-tag', scope.row.is_default ? 'tag-success' : 'tag-primary']">{{ scope.row.is_default ? '是' : '否' }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="160" fixed="right">
            <template #default="scope">
              <el-button size="small" class="glass-btn-ghost" @click="editWarehouse(scope.row)">编辑</el-button>
              <el-button size="small" class="glass-btn-danger" @click="deleteWarehouse(scope.row.id)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <el-dialog :title="isEdit ? '编辑仓库' : '新增仓库'" :model-value="showAddForm" @update:model-value="showAddForm = $event" width="520px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="仓库名称"><el-input v-model="form.name" class="glass-input" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="负责人"><el-input v-model="form.manager" class="glass-input" /></el-form-item></el-col>
        </el-row>
        <el-form-item label="地址"><el-input v-model="form.address" class="glass-input" /></el-form-item>
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="联系电话"><el-input v-model="form.phone" class="glass-input" /></el-form-item></el-col>
          <el-col :span="12">
            <el-form-item label="默认仓库">
              <div class="switch-wrapper"><span class="switch-label">{{ form.is_default ? '是' : '否' }}</span><el-switch v-model="form.is_default" /></div>
            </el-form-item>
          </el-col>
        </el-row>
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
import { inventory } from '../../utils/api'

const warehouses = ref([])
const showAddForm = ref(false)
const isEdit = ref(false)
const currentId = ref(null)

const form = ref({ name: '', address: '', manager: '', phone: '', is_default: false })

const loadWarehouses = async () => { try { const r = await inventory.getWarehouses(); if (r.code === 200) warehouses.value = r.data } catch (e) {} }
const submitForm = async () => {
  try {
    let response
    if (isEdit.value) response = await inventory.updateWarehouse(currentId.value, form.value)
    else response = await inventory.createWarehouse(form.value)
    if (response.code === 200) { alert(isEdit.value ? '更新成功' : '创建成功'); showAddForm.value = false; isEdit.value = false; form.value = { name: '', address: '', manager: '', phone: '', is_default: false }; loadWarehouses() }
    else { alert(response.message) }
  } catch (e) { alert('操作失败') }
}

const openAddForm = () => { showAddForm.value = true }
const editWarehouse = (row) => { currentId.value = row.id; form.value = { ...row }; isEdit.value = true; showAddForm.value = true }
const deleteWarehouse = async (id) => { if (!confirm('确定删除此仓库？')) return; try { const r = await inventory.deleteWarehouse(id); if (r.code === 200) { alert('删除成功'); loadWarehouses() } else { alert(r.message) } } catch (e) { alert('操作失败') } }

onMounted(() => { loadWarehouses() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.switch-wrapper { display: flex; align-items: center; gap: 12px; background: rgba(255,255,255,0.4); padding: 8px 16px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.6); margin-top: 8px; }
.switch-label { font-weight: 600; color: #4b5563; font-size: 14px; }
</style>
