from flask import Blueprint, request, jsonify
from app import db
from app.models import SalesOrder, SalesDelivery, SalesReturn, PaymentRecord, Customer, Product, Inventory, InventoryChange
from datetime import datetime
import random

sales_bp = Blueprint('sales', __name__)

@sales_bp.route('/orders', methods=['GET'])
def get_sales_orders():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    order_no = request.args.get('order_no')
    customer_id = request.args.get('customer_id')
    status = request.args.get('status')
    
    query = SalesOrder.query
    
    if order_no:
        query = query.filter(SalesOrder.order_no.like(f'%{order_no}%'))
    if customer_id:
        query = query.filter_by(customer_id=customer_id)
    if status:
        query = query.filter_by(status=status)
    
    orders = query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': o.id,
                'order_no': o.order_no,
                'customer_id': o.customer_id,
                'customer_name': o.customer.name if o.customer else '',
                'product_id': o.product_id,
                'product_name': o.product.name if o.product else '',
                'quantity': o.quantity,
                'unit_price': o.unit_price,
                'total_amount': o.total_amount,
                'delivery_date': o.delivery_date.strftime('%Y-%m-%d') if o.delivery_date else '',
                'payment_method': o.payment_method,
                'remark': o.remark,
                'status': o.status,
                'created_at': o.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for o in orders.items],
            'total': orders.total
        }
    })

@sales_bp.route('/orders', methods=['POST'])
def create_sales_order():
    data = request.get_json()
    
    order_no = 'SO' + datetime.now().strftime('%Y%m%d') + str(random.randint(1000, 9999))
    
    order = SalesOrder(
        order_no=order_no,
        customer_id=data['customer_id'],
        product_id=data['product_id'],
        quantity=data['quantity'],
        unit_price=data['unit_price'],
        total_amount=data['total_amount'],
        delivery_date=datetime.strptime(data['delivery_date'], '%Y-%m-%d').date() if data.get('delivery_date') else None,
        payment_method=data.get('payment_method'),
        remark=data.get('remark')
    )
    
    db.session.add(order)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': order.id, 'order_no': order.order_no}})

@sales_bp.route('/orders/<int:id>/approve', methods=['PUT'])
def approve_order(id):
    order = SalesOrder.query.get(id)
    if not order:
        return jsonify({'code': 404, 'message': '销售订单不存在'}), 404
    
    order.status = 'approved'
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '审核通过'})

@sales_bp.route('/orders/<int:id>', methods=['PUT'])
def update_order(id):
    order = SalesOrder.query.get(id)
    if not order:
        return jsonify({'code': 404, 'message': '销售订单不存在'}), 404
    
    data = request.get_json()
    
    if 'customer_id' in data:
        order.customer_id = data['customer_id']
    if 'product_id' in data:
        order.product_id = data['product_id']
    if 'quantity' in data:
        order.quantity = data['quantity']
    if 'unit_price' in data:
        order.unit_price = data['unit_price']
    if 'total_amount' in data:
        order.total_amount = data['total_amount']
    if 'delivery_date' in data:
        order.delivery_date = datetime.strptime(data['delivery_date'], '%Y-%m-%d').date()
    if 'payment_method' in data:
        order.payment_method = data['payment_method']
    if 'remark' in data:
        order.remark = data['remark']
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '更新成功'})

@sales_bp.route('/orders/<int:id>', methods=['DELETE'])
def delete_order(id):
    order = SalesOrder.query.get(id)
    if not order:
        return jsonify({'code': 404, 'message': '销售订单不存在'}), 404
    
    db.session.delete(order)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '删除成功'})

@sales_bp.route('/deliveries', methods=['POST'])
def create_delivery():
    data = request.get_json()
    
    order = SalesOrder.query.get(data['sales_order_id'])
    if not order:
        return jsonify({'code': 404, 'message': '销售订单不存在'}), 404
    
    inventory = Inventory.query.filter_by(product_id=order.product_id, warehouse_id=data.get('warehouse_id', 1)).first()
    if not inventory or inventory.quantity < data['quantity']:
        return jsonify({'code': 400, 'message': '库存不足'}), 400
    
    delivery = SalesDelivery(
        sales_order_id=data['sales_order_id'],
        quantity=data['quantity'],
        warehouse_id=data.get('warehouse_id', 1),
        shipper_id=data['shipper_id'],
        logistics_no=data.get('logistics_no'),
        logistics_company=data.get('logistics_company'),
        remark=data.get('remark')
    )
    
    db.session.add(delivery)
    
    before_qty = inventory.quantity
    inventory.quantity -= data['quantity']
    
    change = InventoryChange(
        product_id=order.product_id,
        warehouse_id=delivery.warehouse_id,
        change_type='sales_out',
        quantity=-data['quantity'],
        before_quantity=before_qty,
        after_quantity=inventory.quantity,
        related_order_id=order.id,
        operator_id=data['shipper_id'],
        remark=f'销售出库: {order.order_no}'
    )
    db.session.add(change)
    
    order.status = 'delivered'
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '发货成功', 'data': {'id': delivery.id}})

@sales_bp.route('/deliveries', methods=['GET'])
def get_deliveries():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    
    deliveries = SalesDelivery.query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': d.id,
                'sales_order_id': d.sales_order_id,
                'order_no': d.sales_order.order_no if d.sales_order else '',
                'quantity': d.quantity,
                'warehouse_id': d.warehouse_id,
                'warehouse_name': d.warehouse.name if d.warehouse else '',
                'shipper_id': d.shipper_id,
                'logistics_no': d.logistics_no,
                'logistics_company': d.logistics_company,
                'remark': d.remark,
                'created_at': d.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for d in deliveries.items],
            'total': deliveries.total
        }
    })

@sales_bp.route('/returns', methods=['GET'])
def get_returns():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    
    returns = SalesReturn.query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': r.id,
                'sales_order_id': r.sales_order_id,
                'order_no': r.sales_order.order_no if r.sales_order else '',
                'quantity': r.quantity,
                'reason': r.reason,
                'return_amount': r.return_amount,
                'status': r.status,
                'created_at': r.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for r in returns.items],
            'total': returns.total
        }
    })

@sales_bp.route('/payments', methods=['GET'])
def get_payments():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    
    payments = PaymentRecord.query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': p.id,
                'sales_order_id': p.sales_order_id,
                'order_no': p.sales_order.order_no if p.sales_order else '',
                'amount': p.amount,
                'payment_date': p.payment_date.strftime('%Y-%m-%d'),
                'payment_method': p.payment_method,
                'payer_id': p.payer_id,
                'remark': p.remark,
                'created_at': p.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for p in payments.items],
            'total': payments.total
        }
    })

@sales_bp.route('/returns', methods=['POST'])
def create_return():
    data = request.get_json()
    
    order = SalesOrder.query.get(data['sales_order_id'])
    if not order:
        return jsonify({'code': 404, 'message': '销售订单不存在'}), 404
    
    return_data = SalesReturn(
        sales_order_id=data['sales_order_id'],
        quantity=data['quantity'],
        reason=data.get('reason'),
        return_amount=data.get('return_amount'),
        status='approved'
    )
    
    db.session.add(return_data)
    
    inventory = Inventory.query.filter_by(product_id=order.product_id, warehouse_id=1).first()
    if not inventory:
        inventory = Inventory(product_id=order.product_id, warehouse_id=1, quantity=0)
        db.session.add(inventory)
    
    before_qty = inventory.quantity
    inventory.quantity += return_data.quantity
    
    change = InventoryChange(
        product_id=order.product_id,
        warehouse_id=1,
        change_type='sales_return',
        quantity=return_data.quantity,
        before_quantity=before_qty,
        after_quantity=inventory.quantity,
        related_order_id=order.id,
        operator_id=data.get('operator_id', 1),
        remark=f'销售退货: {order.order_no}'
    )
    db.session.add(change)
    
    order.status = 'returned'
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '退货成功', 'data': {'id': return_data.id}})

@sales_bp.route('/payments', methods=['POST'])
def create_payment():
    data = request.get_json()
    
    order = SalesOrder.query.get(data['sales_order_id'])
    if not order:
        return jsonify({'code': 404, 'message': '销售订单不存在'}), 404
    
    payment = PaymentRecord(
        sales_order_id=data['sales_order_id'],
        amount=data['amount'],
        payment_date=datetime.strptime(data['payment_date'], '%Y-%m-%d').date() if data.get('payment_date') else datetime.now().date(),
        payment_method=data.get('payment_method'),
        payer_id=data['payer_id'],
        remark=data.get('remark')
    )
    
    db.session.add(payment)
    
    total_paid = sum(p.amount for p in order.payments) + payment.amount
    if total_paid >= order.total_amount:
        order.status = 'paid'
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '回款成功', 'data': {'id': payment.id}})

@sales_bp.route('/customers', methods=['GET'])
def get_customers():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    name = request.args.get('name')
    status = request.args.get('status')
    
    query = Customer.query
    
    if name:
        query = query.filter(Customer.name.like(f'%{name}%'))
    if status is not None:
        query = query.filter_by(status=status == 'true')
    
    customers = query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': c.id,
                'name': c.name,
                'contact': c.contact,
                'phone': c.phone,
                'address': c.address,
                'bank': c.bank,
                'customer_type': c.customer_type,
                'status': c.status,
                'created_at': c.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for c in customers.items],
            'total': customers.total
        }
    })

@sales_bp.route('/customers', methods=['POST'])
def create_customer():
    data = request.get_json()
    
    customer = Customer(
        name=data['name'],
        contact=data.get('contact'),
        phone=data.get('phone'),
        address=data.get('address'),
        bank=data.get('bank'),
        customer_type=data.get('customer_type'),
        status=data.get('status', True)
    )
    
    db.session.add(customer)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': customer.id}})

@sales_bp.route('/customers/<int:id>', methods=['PUT'])
def update_customer(id):
    customer = Customer.query.get(id)
    if not customer:
        return jsonify({'code': 404, 'message': '客户不存在'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        customer.name = data['name']
    if 'contact' in data:
        customer.contact = data['contact']
    if 'phone' in data:
        customer.phone = data['phone']
    if 'address' in data:
        customer.address = data['address']
    if 'bank' in data:
        customer.bank = data['bank']
    if 'customer_type' in data:
        customer.customer_type = data['customer_type']
    if 'status' in data:
        customer.status = data['status']
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '更新成功'})

@sales_bp.route('/customers/<int:id>', methods=['DELETE'])
def delete_customer(id):
    customer = Customer.query.get(id)
    if not customer:
        return jsonify({'code': 404, 'message': '客户不存在'}), 404
    
    db.session.delete(customer)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '删除成功'})