from datetime import datetime
from app import db
from passlib.hash import sha256_crypt

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    department = db.Column(db.String(100))
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'))
    status = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    role = db.relationship('Role', backref='users')
    
    def set_password(self, password):
        self.password_hash = sha256_crypt.hash(password)
    
    def check_password(self, password):
        return sha256_crypt.verify(password, self.password_hash)

class Role(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(200))
    permissions = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class ProductCategory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    parent_id = db.Column(db.Integer, db.ForeignKey('product_category.id'))
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    parent = db.relationship('ProductCategory', remote_side=[id], backref='children')

class Unit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class Warehouse(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    address = db.Column(db.String(200))
    manager = db.Column(db.String(50))
    phone = db.Column(db.String(20))
    is_default = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    spec = db.Column(db.String(100))
    model = db.Column(db.String(100))
    unit_id = db.Column(db.Integer, db.ForeignKey('unit.id'))
    category_id = db.Column(db.Integer, db.ForeignKey('product_category.id'))
    cost_price = db.Column(db.Float, default=0.0)
    sell_price = db.Column(db.Float, default=0.0)
    min_stock = db.Column(db.Integer, default=0)
    max_stock = db.Column(db.Integer, default=1000)
    barcode = db.Column(db.String(100))
    image = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    unit = db.relationship('Unit', backref='products')
    category = db.relationship('ProductCategory', backref='products')

class Supplier(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    contact = db.Column(db.String(50))
    phone = db.Column(db.String(20))
    address = db.Column(db.String(200))
    bank = db.Column(db.String(100))
    tax_rate = db.Column(db.Float, default=0.0)
    status = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    contact = db.Column(db.String(50))
    phone = db.Column(db.String(20))
    address = db.Column(db.String(200))
    bank = db.Column(db.String(100))
    customer_type = db.Column(db.String(50))
    status = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class PurchaseRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    quantity = db.Column(db.Integer, nullable=False)
    estimated_price = db.Column(db.Float)
    reason = db.Column(db.String(500))
    applicant_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    status = db.Column(db.String(20), default='pending')
    reject_reason = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    product = db.relationship('Product', backref='purchase_requests')
    applicant = db.relationship('User', backref='purchase_requests')

class PurchaseOrder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_no = db.Column(db.String(50), unique=True, nullable=False)
    supplier_id = db.Column(db.Integer, db.ForeignKey('supplier.id'))
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    delivery_date = db.Column(db.Date)
    payment_method = db.Column(db.String(50))
    remark = db.Column(db.String(500))
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    supplier = db.relationship('Supplier', backref='purchase_orders')
    product = db.relationship('Product', backref='purchase_orders')

class PurchaseReceipt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    purchase_order_id = db.Column(db.Integer, db.ForeignKey('purchase_order.id'))
    quantity = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), default='pending')
    remark = db.Column(db.String(500))
    warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouse.id'))
    receiver_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    purchase_order = db.relationship('PurchaseOrder', backref='receipts')
    warehouse = db.relationship('Warehouse', backref='receipts')
    receiver = db.relationship('User', backref='receipts')

class PurchaseReturn(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    purchase_order_id = db.Column(db.Integer, db.ForeignKey('purchase_order.id'))
    quantity = db.Column(db.Integer, nullable=False)
    reason = db.Column(db.String(500))
    return_amount = db.Column(db.Float)
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    purchase_order = db.relationship('PurchaseOrder', backref='returns')

class SalesOrder(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_no = db.Column(db.String(50), unique=True, nullable=False)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'))
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    delivery_date = db.Column(db.Date)
    payment_method = db.Column(db.String(50))
    remark = db.Column(db.String(500))
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    customer = db.relationship('Customer', backref='sales_orders')
    product = db.relationship('Product', backref='sales_orders')

class SalesDelivery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sales_order_id = db.Column(db.Integer, db.ForeignKey('sales_order.id'))
    quantity = db.Column(db.Integer, nullable=False)
    warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouse.id'))
    shipper_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    logistics_no = db.Column(db.String(100))
    logistics_company = db.Column(db.String(100))
    remark = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    sales_order = db.relationship('SalesOrder', backref='deliveries')
    warehouse = db.relationship('Warehouse', backref='deliveries')
    shipper = db.relationship('User', backref='deliveries')

class SalesReturn(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sales_order_id = db.Column(db.Integer, db.ForeignKey('sales_order.id'))
    quantity = db.Column(db.Integer, nullable=False)
    reason = db.Column(db.String(500))
    return_amount = db.Column(db.Float)
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    sales_order = db.relationship('SalesOrder', backref='returns')

class PaymentRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sales_order_id = db.Column(db.Integer, db.ForeignKey('sales_order.id'))
    amount = db.Column(db.Float, nullable=False)
    payment_date = db.Column(db.Date)
    payment_method = db.Column(db.String(50))
    payer_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    remark = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    sales_order = db.relationship('SalesOrder', backref='payments')
    payer = db.relationship('User', backref='payments')

class Inventory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouse.id'))
    quantity = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    product = db.relationship('Product', backref='inventories')
    warehouse = db.relationship('Warehouse', backref='inventories')

class InventoryChange(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouse.id'))
    change_type = db.Column(db.String(20))
    quantity = db.Column(db.Integer, nullable=False)
    before_quantity = db.Column(db.Integer)
    after_quantity = db.Column(db.Integer)
    related_order_id = db.Column(db.Integer)
    operator_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    remark = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.now)
    
    product = db.relationship('Product', backref='changes')
    warehouse = db.relationship('Warehouse', backref='changes')
    operator = db.relationship('User', backref='changes')

class InventoryCheck(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    check_no = db.Column(db.String(50), unique=True, nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouse.id'))
    system_quantity = db.Column(db.Integer)
    actual_quantity = db.Column(db.Integer)
    diff_quantity = db.Column(db.Integer)
    diff_amount = db.Column(db.Float)
    checker_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    status = db.Column(db.String(20), default='pending')
    remark = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    product = db.relationship('Product', backref='checks')
    warehouse = db.relationship('Warehouse', backref='checks')
    checker = db.relationship('User', backref='checks')

class InventoryTransfer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    transfer_no = db.Column(db.String(50), unique=True, nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    from_warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouse.id'))
    to_warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouse.id'))
    quantity = db.Column(db.Integer, nullable=False)
    operator_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    remark = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    product = db.relationship('Product', backref='transfers')
    from_warehouse = db.relationship('Warehouse', foreign_keys=[from_warehouse_id], backref='out_transfers')
    to_warehouse = db.relationship('Warehouse', foreign_keys=[to_warehouse_id], backref='in_transfers')
    operator = db.relationship('User', backref='transfers')

class InventoryLossGain(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouse.id'))
    type = db.Column(db.String(20))
    quantity = db.Column(db.Integer, nullable=False)
    reason = db.Column(db.String(500))
    applicant_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    product = db.relationship('Product', backref='loss_gains')
    warehouse = db.relationship('Warehouse', backref='loss_gains')
    applicant = db.relationship('User', backref='loss_gains')

class OperationLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    operation = db.Column(db.String(200))
    module = db.Column(db.String(50))
    result = db.Column(db.String(20))
    remark = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.now)
    
    user = db.relationship('User', backref='logs')