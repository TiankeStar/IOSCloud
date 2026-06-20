<template>
  <div class="crud-page">
    <div class="glass-page-header fade-in-up"><h2>操作日志</h2></div>

    <div class="glass-panel fade-in-up" style="animation-delay: 0.1s;">
      <div class="panel-body">
        <el-table :data="logs" class="glass-table" style="width: 100%">
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="user_name" label="操作人" />
          <el-table-column prop="module" label="模块" width="100" />
          <el-table-column prop="operation" label="操作内容" min-width="200" />
          <el-table-column prop="result" label="操作结果" width="100">
            <template #default="scope">
              <span :class="['glass-tag', scope.row.result === 'success' ? 'tag-success' : 'tag-danger']">{{ scope.row.result === 'success' ? '成功' : '失败' }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="操作时间" width="180" />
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
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { system } from '../../utils/api'

const logs = ref([])
const page = ref(1); const size = ref(10); const total = ref(0)

const loadLogs = async () => { try { const r = await system.getLogs({ page: page.value, size: size.value }); if (r.code === 200) { logs.value = r.data.list; total.value = r.data.total } } catch (e) {} }
const handleSizeChange = (v) => { size.value = v; loadLogs() }
const handleCurrentChange = (v) => { page.value = v; loadLogs() }

onMounted(() => { loadLogs() })
</script>

<style scoped>
.crud-page { max-width: 1400px; margin: 0 auto; }
.glass-page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.glass-page-header h2 { font-size: 26px; font-weight: 800; margin: 0; background: linear-gradient(120deg, #1f2937, #3730a3); -webkit-background-clip: text; color: transparent; }
.panel-body { padding: 24px 28px; }
.pagination-wrap { display: flex; justify-content: center; margin-top: 24px; }
</style>
