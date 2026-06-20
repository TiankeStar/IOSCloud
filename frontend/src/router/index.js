import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', redirect: '/dashboard' },
  { path: '/dashboard', component: () => import('../views/Dashboard.vue') },
  
  { path: '/purchase/requests', component: () => import('../views/purchase/PurchaseRequests.vue') },
  { path: '/purchase/orders', component: () => import('../views/purchase/PurchaseOrders.vue') },
  { path: '/purchase/suppliers', component: () => import('../views/purchase/Suppliers.vue') },
  { path: '/purchase/receipts', component: () => import('../views/purchase/PurchaseReceipts.vue') },
  { path: '/purchase/returns', component: () => import('../views/purchase/PurchaseReturns.vue') },
  
  { path: '/inventory/products', component: () => import('../views/inventory/Products.vue') },
  { path: '/inventory/categories', component: () => import('../views/inventory/Categories.vue') },
  { path: '/inventory/warehouses', component: () => import('../views/inventory/Warehouses.vue') },
  { path: '/inventory/list', component: () => import('../views/inventory/InventoryList.vue') },
  { path: '/inventory/check', component: () => import('../views/inventory/InventoryCheck.vue') },
  { path: '/inventory/transfer', component: () => import('../views/inventory/InventoryTransfer.vue') },
  { path: '/inventory/loss-gain', component: () => import('../views/inventory/InventoryLossGain.vue') },
  { path: '/inventory/alerts', component: () => import('../views/inventory/InventoryAlerts.vue') },
  
  { path: '/sales/orders', component: () => import('../views/sales/SalesOrders.vue') },
  { path: '/sales/customers', component: () => import('../views/sales/Customers.vue') },
  { path: '/sales/deliveries', component: () => import('../views/sales/SalesDeliveries.vue') },
  { path: '/sales/returns', component: () => import('../views/sales/SalesReturns.vue') },
  { path: '/sales/payments', component: () => import('../views/sales/SalesPayments.vue') },
  
  { path: '/report/purchase', component: () => import('../views/report/PurchaseReport.vue') },
  { path: '/report/sales', component: () => import('../views/report/SalesReport.vue') },
  { path: '/report/inventory', component: () => import('../views/report/InventoryReport.vue') },
  { path: '/report/profit', component: () => import('../views/report/ProfitReport.vue') },
  
  { path: '/system/users', component: () => import('../views/system/Users.vue') },
  { path: '/system/roles', component: () => import('../views/system/Roles.vue') },
  { path: '/system/logs', component: () => import('../views/system/Logs.vue') },
  
  { path: '/base/units', component: () => import('../views/base/Units.vue') }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router