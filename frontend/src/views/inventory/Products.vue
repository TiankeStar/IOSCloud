<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up">
      <h2>商品管理</h2>
      <el-button class="glass-btn-primary" @click="openAddForm">
        <el-icon><Plus /></el-icon>
        新增商品
      </el-button>
    </div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="products" class="glass-table" style="width: 100%">
          <el-table-column prop="id" label="ID" width="60" />
          <el-table-column prop="name" label="商品名称" min-width="140" />
          <el-table-column prop="spec" label="规格" width="100" />
          <el-table-column prop="model" label="型号" width="120" />
          <el-table-column prop="unit_name" label="单位" width="80" />
          <el-table-column prop="category_name" label="分类" width="100" />
          <el-table-column prop="cost_price" label="成本价" width="90" />
          <el-table-column prop="sell_price" label="售价" width="90" />
          <el-table-column prop="min_stock" label="库存下限" width="90" />
          <el-table-column prop="max_stock" label="库存上限" width="90" />
          <el-table-column prop="barcode" label="条码" width="140" />
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作" width="160" fixed="right">
            <template #default="scope">
              <el-button size="small" class="glass-btn-ghost" @click="editProduct(scope.row)">编辑</el-button>
              <el-button size="small" class="glass-btn-danger" @click="deleteProduct(scope.row.id)">删除</el-button>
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
      :title="isEdit ? '编辑商品' : '新增商品'"
      :model-value="showAddForm"
      @update:model-value="showAddForm = $event"
      width="620px"
      class="glass-dialog"
      :close-on-click-modal="false"
    >
      <el-form :model="form" label-width="80px" label-position="top">
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="商品名称">
              <el-input v-model="form.name" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="条码">
              <el-input v-model="form.barcode" class="glass-input" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="规格">
              <el-input v-model="form.spec" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="型号">
              <el-input v-model="form.model" class="glass-input" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="单位">
              <el-select v-model="form.unit_id" class="glass-select" style="width: 100%">
                <el-option v-for="u in units" :key="u.id" :label="u.name" :value="u.id" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="分类">
              <el-select v-model="form.category_id" class="glass-select" style="width: 100%">
                <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="成本价">
              <el-input type="number" v-model="form.cost_price" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="售价">
              <el-input type="number" v-model="form.sell_price" class="glass-input" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="库存下限">
              <el-input type="number" v-model="form.min_stock" class="glass-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="库存上限">
              <el-input type="number" v-model="form.max_stock" class="glass-input" />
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
import { inventory, base } from '../../utils/api'

const products = ref([])
const page = ref(1)
const size = ref(10)
const total = ref(0)
const showAddForm = ref(false)
const isEdit = ref(false)
const currentId = ref(null)
const units = ref([])
const categories = ref([])

const form = ref({
  name: '', spec: '', model: '', unit_id: '', category_id: '',
  cost_price: 0, sell_price: 0, min_stock: 0, max_stock: 1000, barcode: ''
})

const loadProducts = async () => {
  try {
    const response = await inventory.getProducts({ page: page.value, size: size.value })
    if (response.code === 200) {
      products.value = response.data.list
      total.value = response.data.total
    }
  } catch (error) { console.error('加载商品失败', error) }
}
const loadUnits = async () => {
  try { const response = await base.getUnits(); if (response.code === 200) units.value = response.data } catch (error) {}
}
const loadCategories = async () => {
  try {
    const response = await inventory.getCategories()
    if (response.code === 200) {
      const flatten = (cats) => { let result = []; cats.forEach(c => { result.push(c); if (c.children) result.push(...flatten(c.children)) }); return result }
      categories.value = flatten(response.data)
    }
  } catch (error) {}
}

const handleSizeChange = (val) => { size.value = val; loadProducts() }
const handleCurrentChange = (val) => { page.value = val; loadProducts() }

const submitForm = async () => {
  try {
    let response
    if (isEdit.value) { response = await inventory.updateProduct(currentId.value, form.value) }
    else { response = await inventory.createProduct(form.value) }
    if (response.code === 200) {
      alert(isEdit.value ? '更新成功' : '创建成功')
      showAddForm.value = false; isEdit.value = false
      form.value = { name: '', spec: '', model: '', unit_id: '', category_id: '', cost_price: 0, sell_price: 0, min_stock: 0, max_stock: 1000, barcode: '' }
      loadProducts()
    } else { alert(response.message) }
  } catch (error) { alert('操作失败') }
}

const openAddForm = () => { showAddForm.value = true }
const editProduct = (row) => { currentId.value = row.id; form.value = { ...row }; isEdit.value = true; showAddForm.value = true }
const deleteProduct = async (id) => {
  if (!confirm('确定删除此商品？')) return
  try { const response = await inventory.deleteProduct(id); if (response.code === 200) { alert('删除成功'); loadProducts() } else { alert(response.message) } } catch (error) { alert('操作失败') }
}

onMounted(() => { loadProducts(); loadUnits(); loadCategories() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.pagination-wrap { display: flex; justify-content: center; margin-top: 24px; }
</style>
