<template>
  <div class="dashboard">
    <!-- Stats Grid -->
    <div class="stats-grid">
      <div class="stat-card glass-tile hover-lift fade-in-up">
        <div class="stat-icon inventory-icon">
          <el-icon :size="24"><component :is="ElementIcons.Package" /></el-icon>
        </div>
        <div class="stat-info">
          <div class="stat-value">{{ dashboard.total_inventory }}</div>
          <div class="stat-label">当前库存总量</div>
        </div>
      </div>
      <div class="stat-card glass-tile hover-lift fade-in-up" style="animation-delay: 0.05s;">
        <div class="stat-icon purchase-icon">
          <el-icon :size="24"><component :is="ElementIcons.ShoppingCart" /></el-icon>
        </div>
        <div class="stat-info">
          <div class="stat-value">{{ dashboard.today_purchase_amount.toFixed(2) }}</div>
          <div class="stat-label">今日采购金额</div>
        </div>
      </div>
      <div class="stat-card glass-tile hover-lift fade-in-up" style="animation-delay: 0.1s;">
        <div class="stat-icon sales-icon">
          <el-icon :size="24"><component :is="ElementIcons.Wallet" /></el-icon>
        </div>
        <div class="stat-info">
          <div class="stat-value">{{ dashboard.today_sales_amount.toFixed(2) }}</div>
          <div class="stat-label">今日销售金额</div>
        </div>
      </div>
      <div class="stat-card glass-tile hover-lift fade-in-up" style="animation-delay: 0.15s;">
        <div class="stat-icon alert-icon">
          <el-icon :size="24"><component :is="ElementIcons.Warning" /></el-icon>
        </div>
        <div class="stat-info">
          <div class="stat-value">{{ dashboard.alert_count }}</div>
          <div class="stat-label">库存预警商品</div>
        </div>
      </div>
      <div class="stat-card glass-tile hover-lift fade-in-up" style="animation-delay: 0.2s;">
        <div class="stat-icon pending-icon">
          <el-icon :size="24"><component :is="ElementIcons.Clock" /></el-icon>
        </div>
        <div class="stat-info">
          <div class="stat-value">{{ dashboard.pending_purchase }}</div>
          <div class="stat-label">待审核采购订单</div>
        </div>
      </div>
      <div class="stat-card glass-tile hover-lift fade-in-up" style="animation-delay: 0.25s;">
        <div class="stat-icon sales-pending-icon">
          <el-icon :size="24"><component :is="ElementIcons.Clock" /></el-icon>
        </div>
        <div class="stat-info">
          <div class="stat-value">{{ dashboard.pending_sales }}</div>
          <div class="stat-label">待审核销售订单</div>
        </div>
      </div>
    </div>

    <!-- Quick Actions -->
    <div class="quick-actions glass-panel fade-in-up" style="animation-delay: 0.3s;">
      <div class="panel-header">
        <h3 class="header-title">快速操作</h3>
      </div>
      <div class="action-buttons">
        <el-button class="glass-btn-primary" @click="navigateTo('/purchase/orders')">
          <el-icon><component :is="ElementIcons.ShoppingCart" /></el-icon>
          新增采购订单
        </el-button>
        <el-button class="glass-btn-primary" @click="navigateTo('/sales/orders')">
          <el-icon><component :is="ElementIcons.Wallet" /></el-icon>
          新增销售订单
        </el-button>
        <el-button class="glass-btn-ghost" @click="navigateTo('/inventory/list')">
          <el-icon><component :is="ElementIcons.Package" /></el-icon>
          商品入库
        </el-button>
        <el-button class="glass-btn-ghost" @click="navigateTo('/sales/deliveries')">
          <el-icon><component :is="ElementIcons.Truck" /></el-icon>
          商品出库
        </el-button>
        <el-button class="glass-btn-ghost" @click="navigateTo('/inventory/check')">
          <el-icon><component :is="ElementIcons.List" /></el-icon>
          库存盘点
        </el-button>
      </div>
    </div>

    <!-- Recent Orders -->
    <div class="recent-orders glass-panel fade-in-up" style="animation-delay: 0.35s;">
      <div class="panel-header">
        <h3 class="header-title">待办提醒</h3>
      </div>
      <div class="panel-body">
        <el-table :data="pendingOrders" class="glass-table" style="width: 100%">
          <el-table-column prop="order_no" label="订单编号" />
          <el-table-column prop="type" label="类型">
            <template #default="scope">
              <span :class="['glass-tag', scope.row.type === '采购订单' ? 'tag-primary' : 'tag-success']">
                {{ scope.row.type }}
              </span>
            </template>
          </el-table-column>
          <el-table-column prop="status" label="状态" />
          <el-table-column prop="created_at" label="创建时间" />
          <el-table-column label="操作">
            <template #default="scope">
              <el-button size="small" class="glass-btn-ghost" @click="handleOrder(scope.row)">处理</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import * as ElementIcons from '@element-plus/icons-vue'
import { report, purchase, sales } from '../utils/api'

const router = useRouter()

const dashboard = ref({
  total_inventory: 0,
  today_purchase_amount: 0,
  today_purchase_count: 0,
  today_sales_amount: 0,
  today_sales_count: 0,
  alert_count: 0,
  pending_purchase: 0,
  pending_sales: 0
})

const pendingOrders = ref([])

const navigateTo = (path) => {
  router.push(path)
}

const handleOrder = (row) => {
  if (row.type === '采购订单') {
    router.push('/purchase/orders')
  } else {
    router.push('/sales/orders')
  }
}

const loadDashboard = async () => {
  try {
    const response = await report.getDashboard()
    if (response.code === 200) {
      dashboard.value = response.data
    }
  } catch (error) {
    console.error('加载仪表盘数据失败', error)
  }
}

const loadPendingOrders = async () => {
  try {
    const [purchaseRes, salesRes] = await Promise.all([
      purchase.getOrders({ status: 'pending', size: 5 }),
      sales.getOrders({ status: 'pending', size: 5 })
    ])

    const purchaseOrders = purchaseRes.data.list.map(o => ({
      ...o,
      type: '采购订单'
    }))
    const salesOrders = salesRes.data.list.map(o => ({
      ...o,
      type: '销售订单'
    }))

    pendingOrders.value = [...purchaseOrders, ...salesOrders].slice(0, 10)
  } catch (error) {
    console.error('加载待办订单失败', error)
  }
}

onMounted(() => {
  loadDashboard()
  loadPendingOrders()
})
</script>

<style scoped>
.dashboard {
  max-width: 1400px;
  margin: 0 auto;
}

.panel-header {
  padding: 20px 28px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.3);
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.4) 0%, rgba(255, 255, 255, 0.1) 100%);
}
.header-title {
  font-size: 18px;
  font-weight: 800;
  color: #1f2937;
  margin: 0;
  display: flex;
  align-items: center;
}
.header-title::before {
  content: '';
  display: inline-block;
  width: 4px;
  height: 18px;
  background: linear-gradient(180deg, #667eea, #764ba2);
  border-radius: 2px;
  margin-right: 10px;
}

.panel-body {
  padding: 20px 28px;
}

/* Stats Grid */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 24px;
}

.stat-card {
  display: flex;
  align-items: center;
  padding: 24px;
  cursor: pointer;
}

.stat-icon {
  width: 56px;
  height: 56px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 18px;
  color: white;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}
.inventory-icon   { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
.purchase-icon    { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); }
.sales-icon       { background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); }
.alert-icon       { background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); }
.pending-icon     { background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); }
.sales-pending-icon { background: linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%); }

.stat-value {
  font-size: 28px;
  font-weight: 800;
  color: #1f2937;
}
.stat-label {
  color: #6b7280;
  font-size: 14px;
  font-weight: 500;
  margin-top: 2px;
}

/* Quick Actions */
.quick-actions {
  margin-bottom: 24px;
  overflow: hidden;
}
.action-buttons {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  padding: 20px 28px;
}

/* Recent Orders */
.recent-orders {
  overflow: hidden;
}

/* Responsive */
@media (max-width: 1024px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
@media (max-width: 640px) {
  .stats-grid {
    grid-template-columns: 1fr;
  }
  .action-buttons {
    flex-direction: column;
  }
}
</style>
