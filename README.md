# 进销存管理系统

基于 **Vue 3 + Element Plus + Flask + MySQL** 的全栈进销存管理系统，覆盖采购、销售、库存、报表、权限管理等核心业务流程，采用毛玻璃（Glassmorphism）视觉风格。

## 项目结构

```
进销存管理系统/
├── backend/                          # Flask REST API 后端
│   ├── run.py                        # 应用入口
│   ├── requirements.txt              # Python 依赖
│   ├── .env                          # 环境变量（数据库连接、密钥）
│   ├── init_full_data.py             # 初始化演示数据
│   ├── create_test_user.py           # 创建测试用户
│   ├── reset_password.py             # 重置管理员密码
│   └── app/
│       ├── __init__.py               # Flask 工厂函数（create_app）
│       ├── models.py                 # SQLAlchemy ORM 模型（18 张表）
│       └── routes/
│           ├── auth.py               # 认证与用户管理
│           ├── base.py               # 基础数据（计量单位）
│           ├── purchase.py           # 采购管理
│           ├── sales.py              # 销售管理
│           ├── inventory.py          # 库存管理
│           ├── report.py             # 报表与分析
│           └── system.py             # 角色与操作日志
├── frontend/                         # Vue 3 SPA 前端
│   ├── index.html                    # HTML 入口
│   ├── vite.config.js                # Vite 构建配置（API 代理）
│   ├── package.json                  # Node 依赖
│   └── src/
│       ├── main.js                   # Vue 应用启动
│       ├── App.vue                   # 根组件（侧边栏 + 布局）
│       ├── style.css                 # 全局毛玻璃样式系统
│       ├── router/index.js           # 路由配置（27 个路由）
│       ├── utils/api.js              # Axios HTTP 封装
│       ├── components/Login.vue      # 登录/注册页
│       └── views/
│           ├── Dashboard.vue         # 首页仪表盘
│           ├── purchase/             # 采购模块（5 个页面）
│           ├── inventory/            # 库存模块（8 个页面）
│           ├── sales/                # 销售模块（5 个页面）
│           ├── report/               # 报表模块（4 个页面）
│           ├── system/               # 系统管理（3 个页面）
│           └── base/                 # 基础数据（1 个页面）
└── .idea/                            # IDE 配置
```

## 技术栈

### 后端

| 技术 | 版本 | 用途 |
|------|------|------|
| Python | 3.12+ | 运行环境 |
| Flask | 2.3.3 | Web 框架 |
| SQLAlchemy | 3.0.5（Flask-SQLAlchemy） | ORM |
| Flask-Migrate | 4.0.5 | 数据库迁移 |
| Flask-CORS | 4.0.0 | 跨域支持 |
| MySQLclient | 2.2.5 | MySQL 驱动 |
| passlib | 1.7.4 | 密码哈希（sha256_crypt） |

### 前端

| 技术 | 版本 | 用途 |
|------|------|------|
| Vue 3 | 3.4 | UI 框架 |
| Element Plus | 2.13 | 组件库 |
| Vue Router | 4.3 | 路由管理 |
| Axios | 1.6 | HTTP 客户端 |
| ECharts | 5.5 | 数据可视化 |
| Vite | 5.1 | 构建工具 |

### 数据库

- **MySQL** 8.x（生产环境）
- **SQLite**（未配置 MySQL 时自动降级使用）

## 功能模块

### 采购管理
- 采购申请：创建、提交、审批、驳回
- 采购订单：自动生成订单号（PO + 日期 + 随机码），支持增删改查与审批
- 采购收货：记录入库验收，自动更新库存并生成库存变动记录
- 采购退货：创建退货单并扣减库存
- 供应商管理：维护供应商基本信息与银行账户

### 销售管理
- 销售订单：自动生成订单号（SO + 日期 + 随机码），支持全流程管理
- 销售发货：记录出库信息，校验库存余量，扣减库存并跟踪物流
- 销售退货：创建退货单并回补库存
- 回款管理：记录回款金额，自动标记订单回款状态
- 客户管理：维护客户信息与类型分类

### 库存管理
- 商品管理：商品主数据（名称、规格、型号、单位、分类、成本价、售价、条码、库存上下限）
- 商品分类：树形层级分类
- 仓库管理：多仓库支持，可设默认仓库
- 库存台账：按商品 × 仓库维度查看实时库存与总成本
- 库存盘点：创建盘点单，自动计算差异并生成调整记录
- 库存调拨：仓库间调拨，生成出库 + 入库双向记录
- 报损报溢：记录库存损耗或盈余并说明原因
- 库存预警：列出库存低于下限或高于上限的商品

### 报表与分析
- 首页仪表盘：实时 KPI 卡片（总库存、今日采购额、今日销售额、预警数、待审批数）
- 采购报表：按日期范围统计供应商/商品采购排名与明细
- 销售报表：按日期范围统计客户/商品销售排名与明细
- 库存报表：按仓库/分类汇总，含库存估值与异常统计
- 利润报表：总销售 vs 总采购对比，计算净利润与利润率

### 系统管理
- 用户管理：用户增删改查，启用/禁用
- 角色管理：基于 JSON 的权限配置
- 操作日志：系统操作审计记录（分页查询）

### 基础数据
- 计量单位：维护商品的计量单位（件、箱、套、米等）

## 数据库设计

系统包含 **18 张数据表**：

| 模型 | 表名 | 说明 |
|------|------|------|
| User | user | 系统用户 |
| Role | role | 角色（含 JSON 权限配置） |
| ProductCategory | product_category | 商品分类（树形结构） |
| Unit | unit | 计量单位 |
| Warehouse | warehouse | 仓库 |
| Product | product | 商品主数据 |
| Supplier | supplier | 供应商 |
| Customer | customer | 客户 |
| PurchaseRequest | purchase_request | 采购申请 |
| PurchaseOrder | purchase_order | 采购订单 |
| PurchaseReceipt | purchase_receipt | 采购收货 |
| PurchaseReturn | purchase_return | 采购退货 |
| SalesOrder | sales_order | 销售订单 |
| SalesDelivery | sales_delivery | 销售发货 |
| SalesReturn | sales_return | 销售退货 |
| PaymentRecord | payment_record | 回款记录 |
| Inventory | inventory | 库存台账 |
| InventoryChange | inventory_change | 库存变动日志 |
| InventoryCheck | inventory_check | 盘点单 |
| InventoryTransfer | inventory_transfer | 调拨单 |
| InventoryLossGain | inventory_loss_gain | 报损报溢单 |
| OperationLog | operation_log | 操作日志 |

每次库存变动均记录 `InventoryChange`（含变动前后数量），确保完整的审计追踪。

## 快速开始

### 环境要求

- Python 3.12+
- Node.js 18+ / npm
- MySQL 8.x（可选，未配置则使用 SQLite）

### 1. 后端启动

```bash
cd backend

# 创建虚拟环境
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 配置数据库（编辑 .env 文件）
# 不配置则默认使用 SQLite
# DATABASE_URL=mysql://root:密码@localhost:3306/inventory_system

# 初始化数据库与演示数据
python init_full_data.py

# 启动服务
python run.py
```

API 服务运行在 `http://localhost:5000`。

### 2. 前端启动

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端运行在 `http://localhost:3000`，API 请求通过 Vite 代理转发至后端 5000 端口。

### 3. 生产构建

```bash
cd frontend
npm run build
```

构建产物输出到 `frontend/dist/`，可直接部署到 Nginx 等 Web 服务器。

## 默认账户

运行 `init_full_data.py` 后会创建以下测试账户（密码均为 `123456`）：

| 用户名 | 角色 | 所属部门 |
|--------|------|----------|
| admin | 管理员 | 信息中心 |
| buyer01 | 普通用户 | 采购部 |
| seller01 | 普通用户 | 销售部 |
| warehouse01 | 普通用户 | 仓储部 |
| account01 | 普通用户 | 财务部 |

## API 架构

所有接口均以 `/api/` 为前缀，分为 7 个蓝图模块：

| 蓝图 | 路由前缀 | 职责 |
|------|----------|------|
| auth_bp | `/api/auth` | 登录、注册、用户管理 |
| base_bp | `/api/base` | 计量单位 |
| purchase_bp | `/api/purchase` | 采购全流程 |
| sales_bp | `/api/sales` | 销售全流程 |
| inventory_bp | `/api/inventory` | 库存全流程 |
| report_bp | `/api/report` | 报表与分析 |
| system_bp | `/api/system` | 角色与操作日志 |

统一响应格式：

```json
{
  "code": 200,
  "message": "操作成功",
  "data": { ... }
}
```

## 视觉设计

前端采用 **毛玻璃（Glassmorphism）** 设计风格：

- 半透明面板 + `backdrop-filter: blur()` 模糊背景
- 渐变背景 + 浮动色彩气泡动画
- 统一的设计令牌（CSS 自定义属性）
- `glass-panel`、`glass-btn-primary`、`glass-table` 等专用样式类
- 淡入上浮（`fade-in-up`）、浮动（`float`）等过渡动效

## 工具脚本

| 脚本 | 用途 |
|------|------|
| `init_full_data.py` | 创建全部数据表并填充演示数据 |
| `create_test_user.py` | 创建测试用账户 |
| `reset_password.py` | 重置管理员密码 |
