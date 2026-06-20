<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>计量单位管理</h2>
      <el-button class="glass-btn-primary" @click="openAddForm"><el-icon><Plus /></el-icon> 新增单位</el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="units" class="glass-table" style="width: 100%">
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="name" label="单位名称" />
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="160" fixed="right">
            <template #default="scope">
              <el-button size="small" class="glass-btn-ghost" @click="editUnit(scope.row)">编辑</el-button>
              <el-button size="small" class="glass-btn-danger" @click="deleteUnit(scope.row.id)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <el-dialog :title="isEdit ? '编辑单位' : '新增单位'" :model-value="showAddForm" @update:model-value="showAddForm = $event" width="420px" class="glass-dialog" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" label-position="top">
        <el-form-item label="单位名称"><el-input v-model="form.name" class="glass-input" /></el-form-item>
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
import { base } from '../../utils/api'

const units = ref([])
const showAddForm = ref(false)
const isEdit = ref(false)
const currentId = ref(null)

const form = ref({ name: '' })

const loadUnits = async () => { try { const r = await base.getUnits(); if (r.code === 200) units.value = r.data } catch (e) {} }
const openAddForm = () => { showAddForm.value = true }
const editUnit = (row) => { currentId.value = row.id; form.value = { name: row.name }; isEdit.value = true; showAddForm.value = true }
const deleteUnit = async (id) => { if (!confirm('确定删除此单位？')) return; try { const r = await base.deleteUnit(id); if (r.code === 200) { alert('删除成功'); loadUnits() } else { alert(r.message) } } catch (e) { alert('操作失败') } }
const submitForm = async () => {
  try {
    let response
    if (isEdit.value) response = await base.updateUnit(currentId.value, form.value)
    else response = await base.createUnit(form.value)
    if (response.code === 200) { alert(isEdit.value ? '更新成功' : '创建成功'); showAddForm.value = false; isEdit.value = false; form.value = { name: '' }; loadUnits() }
    else { alert(response.message) }
  } catch (e) { alert('操作失败') }
}

onMounted(() => { loadUnits() })
</script>

<style scoped>
.crud-page { max-width: 1000px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
</style>
