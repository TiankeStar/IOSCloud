<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>用户管理</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增用户
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="users" class="glass-table" style="width: 100%">
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="username" label="用户名" />
          <el-table-column prop="name" label="姓名" />
          <el-table-column prop="phone" label="联系电话" />
          <el-table-column prop="department" label="部门" />
          <el-table-column prop="role_id" label="角色ID" width="80" />
          <el-table-column prop="status" label="状态" width="80">
            <template #default="scope">
              <span :class="['glass-tag', scope.row.status ? 'tag-success' : 'tag-danger']">
                {{ scope.row.status ? '启用' : '禁用' }}
              </span>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="160" fixed="right">
            <template #default="scope">
              <el-button size="small" class="glass-btn-ghost" @click="editUser(scope.row)">编辑</el-button>
              <el-button size="small" class="glass-btn-danger" @click="deleteUser(scope.row.id)">删除</el-button>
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
      :title="isEdit ? '编辑用户' : '新增用户'"
      :model-value="showAddForm"
      @update:model-value="showAddForm = $event"
      width="520px"
      class="glass-dialog"
      :close-on-click-modal="false"
    >
      <el-form :model="form" label-width="80px" label-position="top">
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="用户名">
              <el-input v-model="form.username" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="姓名">
              <el-input v-model="form.name" class="glass-input" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item v-if="!isEdit" label="密码">
          <el-input v-model="form.password" type="password" show-password class="glass-input" />
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="联系电话">
              <el-input v-model="form.phone" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="部门">
              <el-input v-model="form.department" class="glass-input" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="角色ID">
              <el-input type="number" v-model="form.role_id" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="状态">
              <div class="switch-wrapper">
                <span class="switch-label">{{ form.status ? '启用' : '禁用' }}</span>
                <el-switch v-model="form.status" />
              </div>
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
import { auth } from '../../utils/api'

const users = ref([])
const page = ref(1)
const size = ref(10)
const total = ref(0)
const showAddForm = ref(false)
const isEdit = ref(false)
const currentId = ref(null)

const form = ref({
  username: '', password: '', name: '', phone: '',
  department: '', role_id: 1, status: true
})

const loadUsers = async () => {
  try {
    const response = await auth.getUsers({ page: page.value, size: size.value })
    if (response.code === 200) {
      users.value = response.data.list
      total.value = response.data.total
    }
  } catch (error) { console.error('加载用户失败', error) }
}

const handleSizeChange = (val) => { size.value = val; loadUsers() }
const handleCurrentChange = (val) => { page.value = val; loadUsers() }

const submitForm = async () => {
  try {
    let response
    if (isEdit.value) { response = await auth.updateUser(currentId.value, form.value) }
    else { response = await auth.createUser(form.value) }
    if (response.code === 200) {
      alert(isEdit.value ? '更新成功' : '创建成功')
      showAddForm.value = false; isEdit.value = false
      form.value = { username: '', password: '', name: '', phone: '', department: '', role_id: 1, status: true }
      loadUsers()
    } else { alert(response.message) }
  } catch (error) { alert('操作失败') }
}

const openAddForm = () => { showAddForm.value = true }
const editUser = (row) => { currentId.value = row.id; form.value = { ...row, password: '' }; isEdit.value = true; showAddForm.value = true }
const deleteUser = async (id) => {
  if (!confirm('确定删除此用户？')) return
  try { const response = await auth.deleteUser(id); if (response.code === 200) { alert('删除成功'); loadUsers() } else { alert(response.message) } } catch (error) { alert('操作失败') }
}

onMounted(() => { loadUsers() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.pagination-wrap { display: flex; justify-content: center; margin-top: 24px; }
.switch-wrapper { display: flex; align-items: center; gap: 12px; background: rgba(255, 255, 255, 0.4); padding: 8px 16px; border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.6); margin-top: 8px; }
.switch-label { font-weight: 600; color: #4b5563; font-size: 14px; }
</style>
