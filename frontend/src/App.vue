<template>
  <!-- Ambient light blobs -->
  <div class="ambient-background">
    <div class="color-blob blob-1"></div>
    <div class="color-blob blob-2"></div>
    <div class="color-blob blob-3"></div>
    <div class="color-blob blob-4"></div>
  </div>

  <div class="app-layout">
    <!-- Glass Sidebar -->
    <aside class="glass-sidebar">
      <div class="sidebar-logo">
        <img src="/tubiao.jpg" alt="Logo" class="logo-image">
        <span class="logo-text">进销存管理</span>
      </div>

      <div class="sidebar-divider"></div>

      <el-menu
        :default-active="activeMenu"
        class="glass-menu"
        router
        :collapse="false"
      >
        <el-menu-item index="/dashboard">
          <template #title>
            <el-icon><component :is="ElementIcons.HomeFilled" /></el-icon>
            <span>首页概览</span>
          </template>
        </el-menu-item>

        <el-sub-menu index="/purchase">
          <template #title>
            <el-icon><component :is="ElementIcons.ShoppingCart" /></el-icon>
            <span>采购管理</span>
          </template>
          <el-menu-item index="/purchase/requests">采购申请</el-menu-item>
          <el-menu-item index="/purchase/orders">采购订单</el-menu-item>
          <el-menu-item index="/purchase/suppliers">供应商管理</el-menu-item>
          <el-menu-item index="/purchase/receipts">采购验收</el-menu-item>
          <el-menu-item index="/purchase/returns">采购退货</el-menu-item>
        </el-sub-menu>

        <el-sub-menu index="/inventory">
          <template #title>
            <el-icon><component :is="ElementIcons.Package" /></el-icon>
            <span>库存管理</span>
          </template>
          <el-menu-item index="/inventory/products">商品管理</el-menu-item>
          <el-menu-item index="/inventory/categories">分类管理</el-menu-item>
          <el-menu-item index="/inventory/warehouses">仓库管理</el-menu-item>
          <el-menu-item index="/inventory/list">库存台账</el-menu-item>
          <el-menu-item index="/inventory/check">库存盘点</el-menu-item>
          <el-menu-item index="/inventory/transfer">库存调拨</el-menu-item>
          <el-menu-item index="/inventory/loss-gain">报损报溢</el-menu-item>
          <el-menu-item index="/inventory/alerts">库存预警</el-menu-item>
        </el-sub-menu>

        <el-sub-menu index="/sales">
          <template #title>
            <el-icon><component :is="ElementIcons.Wallet" /></el-icon>
            <span>销售管理</span>
          </template>
          <el-menu-item index="/sales/orders">销售订单</el-menu-item>
          <el-menu-item index="/sales/customers">客户管理</el-menu-item>
          <el-menu-item index="/sales/deliveries">发货管理</el-menu-item>
          <el-menu-item index="/sales/returns">销售退货</el-menu-item>
          <el-menu-item index="/sales/payments">回款管理</el-menu-item>
        </el-sub-menu>

        <el-sub-menu index="/report">
          <template #title>
            <el-icon><component :is="ElementIcons.PieChart" /></el-icon>
            <span>统计报表</span>
          </template>
          <el-menu-item index="/report/purchase">采购报表</el-menu-item>
          <el-menu-item index="/report/sales">销售报表</el-menu-item>
          <el-menu-item index="/report/inventory">库存报表</el-menu-item>
          <el-menu-item index="/report/profit">利润报表</el-menu-item>
        </el-sub-menu>

        <el-sub-menu index="/system">
          <template #title>
            <el-icon><component :is="ElementIcons.Setting" /></el-icon>
            <span>系统管理</span>
          </template>
          <el-menu-item index="/system/users">用户管理</el-menu-item>
          <el-menu-item index="/system/roles">角色管理</el-menu-item>
          <el-menu-item index="/system/logs">操作日志</el-menu-item>
        </el-sub-menu>

        <el-sub-menu index="/base">
          <template #title>
            <el-icon><component :is="ElementIcons.Edit" /></el-icon>
            <span>基础设置</span>
          </template>
          <el-menu-item index="/base/units">计量单位</el-menu-item>
        </el-sub-menu>
      </el-menu>

      <div class="sidebar-footer">
        <span class="version-text">v1.0.0</span>
      </div>
    </aside>

    <!-- Main Content Area -->
    <div class="main-area">
      <!-- Glass Header -->
      <header class="glass-header">
        <div class="header-left">
          <h2 class="gradient-text header-title">进销存管理系统</h2>
        </div>
        <div class="header-right">
          <div class="user-info-wrapper">
            <div class="user-avatar">
              {{ (userInfo.name || 'U').charAt(0) }}
            </div>
            <span class="user-name">{{ userInfo.name }}</span>
          </div>
          <el-button class="glass-btn-ghost logout-btn" @click="logout" size="small">
            <el-icon><component :is="ElementIcons.SwitchButton" /></el-icon>
            退出登录
          </el-button>
        </div>
      </header>

      <!-- Main Content -->
      <main class="main-content">
        <router-view v-if="isLoggedIn" />
        <Login v-else @login="handleLogin" />
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import * as ElementIcons from '@element-plus/icons-vue'
import Login from './components/Login.vue'

const route = useRoute()

const isLoggedIn = ref(false)
const userInfo = ref({ name: '' })

const activeMenu = computed(() => route.path)

const handleLogin = (user) => {
  isLoggedIn.value = true
  userInfo.value = user
  localStorage.setItem('user', JSON.stringify(user))
}

const logout = () => {
  isLoggedIn.value = false
  userInfo.value = { name: '' }
  localStorage.removeItem('user')
}

onMounted(() => {
  const savedUser = localStorage.getItem('user')
  if (savedUser) {
    userInfo.value = JSON.parse(savedUser)
    isLoggedIn.value = true
  }
})
</script>

<style scoped>
/* =========== Layout =========== */
.app-layout {
  position: relative;
  z-index: 1;
  display: flex;
  height: 100vh;
  overflow: hidden;
}

/* =========== Glass Sidebar =========== */
.glass-sidebar {
  width: 240px;
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  background: rgba(255, 255, 255, 0.25);
  backdrop-filter: blur(24px);
  -webkit-backdrop-filter: blur(24px);
  border-right: 1px solid rgba(255, 255, 255, 0.4);
  box-shadow: 4px 0 24px rgba(31, 38, 135, 0.04);
  overflow-y: auto;
}

.sidebar-logo {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 24px 20px;
}

.logo-image {
  width: 42px;
  height: 42px;
  border-radius: 12px;
  object-fit: cover;
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

.logo-text {
  font-size: 18px;
  font-weight: 800;
  color: #1f2937;
  letter-spacing: 0.5px;
}

.sidebar-divider {
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(0, 0, 0, 0.06), transparent);
  margin: 0 20px;
}

/* -- Glass Menu Overrides -- */
.glass-menu {
  flex: 1;
  background: transparent !important;
  border-right: none !important;
  padding: 8px 0;
}

.glass-menu :deep(.el-menu-item),
.glass-menu :deep(.el-sub-menu__title) {
  color: #4b5563 !important;
  font-weight: 500;
  margin: 2px 12px;
  border-radius: 12px;
  transition: all 0.25s ease;
  height: 44px;
  line-height: 44px;
}

.glass-menu :deep(.el-menu-item:hover),
.glass-menu :deep(.el-sub-menu__title:hover) {
  background: rgba(255, 255, 255, 0.5) !important;
  color: #667eea !important;
}

.glass-menu :deep(.el-menu-item.is-active) {
  background: linear-gradient(135deg, rgba(102, 126, 234, 0.15) 0%, rgba(118, 75, 162, 0.1) 100%) !important;
  color: #667eea !important;
  font-weight: 700;
  border-right: 3px solid #667eea;
}

.glass-menu :deep(.el-sub-menu .el-menu) {
  background: transparent !important;
}

.glass-menu :deep(.el-sub-menu .el-menu .el-menu-item) {
  padding-left: 56px !important;
  font-size: 13px;
  height: 38px;
  line-height: 38px;
}

.sidebar-footer {
  padding: 16px 20px;
  border-top: 1px solid rgba(255, 255, 255, 0.3);
}

.version-text {
  font-size: 12px;
  color: #9ca3af;
  font-weight: 500;
}

/* =========== Main Area =========== */
.main-area {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

/* =========== Glass Header =========== */
.glass-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 64px;
  padding: 0 32px;
  background: rgba(255, 255, 255, 0.3);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.4);
  box-shadow: 0 4px 20px rgba(31, 38, 135, 0.03);
  flex-shrink: 0;
}

.header-title {
  font-size: 20px;
  font-weight: 800;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 16px;
}

.user-info-wrapper {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 6px 16px 6px 6px;
  background: rgba(255, 255, 255, 0.5);
  border: 1px solid rgba(255, 255, 255, 0.6);
  border-radius: 30px;
}

.user-avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 14px;
}

.user-name {
  font-weight: 600;
  color: #374151;
  font-size: 14px;
}

.logout-btn {
  font-size: 13px !important;
  padding: 6px 16px !important;
}

/* =========== Main Content =========== */
.main-content {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  background: transparent;
}

/* =========== Responsive =========== */
@media (max-width: 768px) {
  .glass-sidebar {
    width: 200px;
  }
  .glass-header {
    padding: 0 16px;
  }
  .header-title {
    font-size: 16px;
  }
}
</style>
