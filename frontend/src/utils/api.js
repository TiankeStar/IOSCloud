import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000
})

api.interceptors.response.use(
  response => {
    return response.data
  },
  error => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

export const auth = {
  login: (data) => api.post('/auth/login', data),
  register: (data) => api.post('/auth/register', data),
  getUsers: (params) => api.get('/auth/users', { params }),
  createUser: (data) => api.post('/auth/users', data),
  updateUser: (id, data) => api.put(`/auth/users/${id}`, data),
  deleteUser: (id) => api.delete(`/auth/users/${id}`)
}

export const purchase = {
  getRequests: (params) => api.get('/purchase/requests', { params }),
  createRequest: (data) => api.post('/purchase/requests', data),
  approveRequest: (id) => api.put(`/purchase/requests/${id}/approve`),
  rejectRequest: (id, data) => api.put(`/purchase/requests/${id}/reject`, data),
  getOrders: (params) => api.get('/purchase/orders', { params }),
  createOrder: (data) => api.post('/purchase/orders', data),
  updateOrder: (id, data) => api.put(`/purchase/orders/${id}`, data),
  deleteOrder: (id) => api.delete(`/purchase/orders/${id}`),
  getReceipts: (params) => api.get('/purchase/receipts', { params }),
  createReceipt: (data) => api.post('/purchase/receipts', data),
  getReturns: (params) => api.get('/purchase/returns', { params }),
  createReturn: (data) => api.post('/purchase/returns', data),
  getSuppliers: (params) => api.get('/purchase/suppliers', { params }),
  createSupplier: (data) => api.post('/purchase/suppliers', data),
  updateSupplier: (id, data) => api.put(`/purchase/suppliers/${id}`, data),
  deleteSupplier: (id) => api.delete(`/purchase/suppliers/${id}`)
}

export const inventory = {
  getProducts: (params) => api.get('/inventory/products', { params }),
  createProduct: (data) => api.post('/inventory/products', data),
  updateProduct: (id, data) => api.put(`/inventory/products/${id}`, data),
  deleteProduct: (id) => api.delete(`/inventory/products/${id}`),
  getStock: (params) => api.get('/inventory/stock', { params }),
  getCategories: (params) => api.get('/inventory/categories', { params }),
  createCategory: (data) => api.post('/inventory/categories', data),
  updateCategory: (id, data) => api.put(`/inventory/categories/${id}`, data),
  deleteCategory: (id) => api.delete(`/inventory/categories/${id}`),
  getUnits: (params) => api.get('/inventory/units', { params }),
  createUnit: (data) => api.post('/inventory/units', data),
  updateUnit: (id, data) => api.put(`/inventory/units/${id}`, data),
  deleteUnit: (id) => api.delete(`/inventory/units/${id}`),
  getWarehouses: (params) => api.get('/inventory/warehouses', { params }),
  createWarehouse: (data) => api.post('/inventory/warehouses', data),
  updateWarehouse: (id, data) => api.put(`/inventory/warehouses/${id}`, data),
  deleteWarehouse: (id) => api.delete(`/inventory/warehouses/${id}`),
  getCheck: (params) => api.get('/inventory/checks', { params }),
  createCheck: (data) => api.post('/inventory/checks', data),
  submitCheck: (id) => api.put(`/inventory/checks/${id}/submit`),
  getTransfer: (params) => api.get('/inventory/transfers', { params }),
  createTransfer: (data) => api.post('/inventory/transfers', data),
  getLossGain: (params) => api.get('/inventory/loss-gains', { params }),
  createLossGain: (data) => api.post('/inventory/loss-gains', data),
  getAlerts: () => api.get('/inventory/alerts')
}

export const sales = {
  getOrders: (params) => api.get('/sales/orders', { params }),
  createOrder: (data) => api.post('/sales/orders', data),
  updateOrder: (id, data) => api.put(`/sales/orders/${id}`, data),
  deleteOrder: (id) => api.delete(`/sales/orders/${id}`),
  getDeliveries: (params) => api.get('/sales/deliveries', { params }),
  createDelivery: (data) => api.post('/sales/deliveries', data),
  getReturns: (params) => api.get('/sales/returns', { params }),
  createReturn: (data) => api.post('/sales/returns', data),
  getPayments: (params) => api.get('/sales/payments', { params }),
  createPayment: (data) => api.post('/sales/payments', data),
  getCustomers: (params) => api.get('/sales/customers', { params }),
  createCustomer: (data) => api.post('/sales/customers', data),
  updateCustomer: (id, data) => api.put(`/sales/customers/${id}`, data),
  deleteCustomer: (id) => api.delete(`/sales/customers/${id}`)
}

export const system = {
  getRoles: (params) => api.get('/system/roles', { params }),
  createRole: (data) => api.post('/system/roles', data),
  updateRole: (id, data) => api.put(`/system/roles/${id}`, data),
  deleteRole: (id) => api.delete(`/system/roles/${id}`),
  getMenus: () => api.get('/system/menus')
}

export const base = {
  getUnits: (params) => api.get('/base/units', { params }),
  createUnit: (data) => api.post('/base/units', data),
  updateUnit: (id, data) => api.put(`/base/units/${id}`, data),
  deleteUnit: (id) => api.delete(`/base/units/${id}`)
}

export const report = {
  getDashboard: () => api.get('/report/dashboard'),
  getPurchaseReport: (params) => api.get('/report/purchase', { params }),
  getSalesReport: (params) => api.get('/report/sales', { params }),
  getInventoryReport: (params) => api.get('/report/inventory', { params }),
  getProfitReport: (params) => api.get('/report/profit', { params })
}

export default api