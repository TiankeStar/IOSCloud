<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>商品分类管理</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增分类
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-tree :data="categories" :props="treeProps" class="glass-tree">
          <template #default="{ node, data }">
            <span class="tree-node">
              <span>{{ data.name }}</span>
              <span class="tree-actions">
                <el-button size="small" class="glass-btn-ghost" @click.stop="editCategory(data)">编辑</el-button>
                <el-button size="small" class="glass-btn-danger" @click.stop="deleteCategory(data.id)">删除</el-button>
              </span>
            </span>
          </template>
        </el-tree>
      </div>
    </div>

    <el-dialog
      :title="isEdit ? '编辑分类' : '新增分类'"
      :model-value="showAddForm"
      @update:model-value="showAddForm = $event"
      width="480px" class="glass-dialog" :close-on-click-modal="false"
    >
      <el-form :model="form" label-width="80px" label-position="top">
        <el-form-item label="分类名称">
          <el-input v-model="form.name" class="glass-input" />
        </el-form-item>
        <el-form-item label="父分类">
          <el-select v-model="form.parent_id" placeholder="请选择父分类" class="glass-select" style="width: 100%">
            <el-option label="无（顶级分类）" :value="null" />
            <el-option v-for="c in allCategories" :key="c.id" :label="c.name" :value="c.id" />
          </el-select>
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
import { ref, onMounted, computed } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { inventory } from '../../utils/api'

const categories = ref([])
const showAddForm = ref(false)
const isEdit = ref(false)
const currentId = ref(null)

const form = ref({ name: '', parent_id: null })

const treeProps = { children: 'children', label: 'name' }

const allCategories = computed(() => {
  const flatten = (cats) => { let result = []; cats.forEach(c => { result.push(c); if (c.children) result.push(...flatten(c.children)) }); return result }
  return flatten(categories.value)
})

const loadCategories = async () => { try { const r = await inventory.getCategories(); if (r.code === 200) categories.value = r.data } catch (e) {} }
const openAddForm = () => { showAddForm.value = true }
const editCategory = (row) => { currentId.value = row.id; form.value = { name: row.name, parent_id: row.parent_id || null }; isEdit.value = true; showAddForm.value = true }
const deleteCategory = async (id) => { if (!confirm('确定删除此分类？')) return; try { const r = await inventory.deleteCategory(id); if (r.code === 200) { alert('删除成功'); loadCategories() } else { alert(r.message) } } catch (e) { alert('操作失败') } }
const submitForm = async () => {
  try {
    let response
    if (isEdit.value) response = await inventory.updateCategory(currentId.value, form.value)
    else response = await inventory.createCategory(form.value)
    if (response.code === 200) { alert(isEdit.value ? '更新成功' : '创建成功'); showAddForm.value = false; isEdit.value = false; form.value = { name: '', parent_id: null }; loadCategories() }
    else { alert(response.message) }
  } catch (e) { alert('操作失败') }
}

onMounted(() => { loadCategories() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.glass-tree { background: transparent; }
.glass-tree :deep(.el-tree-node__content) { background: rgba(255,255,255,0.3); border-radius: 10px; margin: 2px 0; padding: 4px 8px; transition: all 0.3s; }
.glass-tree :deep(.el-tree-node__content:hover) { background: rgba(255,255,255,0.6); }
.tree-node { display: flex; align-items: center; justify-content: space-between; width: 100%; font-weight: 600; color: #374151; }
.tree-actions { display: flex; gap: 6px; }
</style>
