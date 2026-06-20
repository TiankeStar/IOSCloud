<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>角色管理</h2>
      <el-button class="glass-btn-primary" @click="openAddForm"><el-icon><Plus /></el-icon> 新增角色</el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="roles" class="glass-table" style="width: 100%">
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="name" label="角色名称" />
          <el-table-column prop="description" label="描述" />
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="160" fixed="right">
            <template #default="scope">
              <el-button size="small" class="glass-btn-ghost" @click="editRole(scope.row)">编辑</el-button>
              <el-button size="small" class="glass-btn-danger" @click="deleteRole(scope.row.id)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <el-dialog :title="isEdit ? '编辑角色' : '新增角色'" :model-value="showAddForm" @update:model-value="showAddForm = $event" width="520px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-form-item label="角色名称"><el-input v-model="form.name" class="glass-input" /></el-form-item>
        <el-form-item label="描述"><el-input type="textarea" v-model="form.description" class="glass-textarea" :rows="3" /></el-form-item>
        <el-form-item label="权限">
          <el-checkbox-group v-model="form.permissions" class="glass-checkbox-group">
            <el-checkbox label="采购管理" />
            <el-checkbox label="库存管理" />
            <el-checkbox label="销售管理" />
            <el-checkbox label="报表管理" />
            <el-checkbox label="系统管理" />
          </el-checkbox-group>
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
import { system } from '../../utils/api'

const roles = ref([])
const showAddForm = ref(false)
const isEdit = ref(false)
const currentId = ref(null)

const form = ref({ name: '', description: '', permissions: [] })

const loadRoles = async () => { try { const r = await system.getRoles(); if (r.code === 200) roles.value = r.data } catch (e) {} }
const openAddForm = () => { showAddForm.value = true }
const editRole = (row) => { currentId.value = row.id; form.value = { name: row.name, description: row.description, permissions: row.permissions || [] }; isEdit.value = true; showAddForm.value = true }
const deleteRole = async (id) => { if (!confirm('确定删除此角色？')) return; try { const r = await system.deleteRole(id); if (r.code === 200) { alert('删除成功'); loadRoles() } else { alert(r.message) } } catch (e) { alert('操作失败') } }
const submitForm = async () => {
  try {
    let response
    if (isEdit.value) response = await system.updateRole(currentId.value, { name: form.value.name, description: form.value.description, permissions: form.value.permissions })
    else response = await system.createRole({ name: form.value.name, description: form.value.description, permissions: form.value.permissions })
    if (response.code === 200) { alert(isEdit.value ? '更新成功' : '创建成功'); showAddForm.value = false; isEdit.value = false; form.value = { name: '', description: '', permissions: [] }; loadRoles() }
    else { alert(response.message) }
  } catch (e) { alert('操作失败') }
}

onMounted(() => { loadRoles() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.glass-checkbox-group { background: rgba(255,255,255,0.4); padding: 16px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.6); }
.glass-checkbox-group :deep(.el-checkbox) { margin-bottom: 8px; }
</style>
