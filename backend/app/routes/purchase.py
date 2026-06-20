from flask import Blueprint, request, jsonify
from app import db
from app.models import PurchaseRequest, PurchaseOrder, PurchaseReceipt, PurchaseReturn, Supplier, Product, User, Inventory, InventoryChange
from datetime import datetime
import random

purchase_bp = Blueprint('purchase', __name__)

@purchase_bp.route('/requests', methods=['GET'])
def get_purchase_requests():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    status = request.args.get('status')
    
    query = PurchaseRequest.query
    
    if status:
        query = query.filter_by(status=status)
    
    requests = query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': r.id,
                'product_id': r.product_id,
                'product_name': r.product.name if r.product else '',
                'quantity': r.quantity,
                'estimated_price': r.estimated_price,
                'reason': r.reason,
                'applicant_id': r.applicant_id,
                'applicant_name': r.applicant.name if r.applicant else '',
                'status': r.status,
                'reject_reason': r.reject_reason,
                'created_at': r.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for r in requests.items],
            'total': requests.total
        }
    })

@purchase_bp.route('/requests', methods=['POST'])
def create_purchase_request():
    data = request.get_json()
    
    request_data = PurchaseRequest(
        product_id=data['product_id'],
        quantity=data['quantity'],
        estimated_price=data.get('estimated_price'),
        reason=data.get('reason'),
        applicant_id=data['applicant_id']
    )
    
    db.session.add(request_data)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': request_data.id}})

@purchase_bp.route('/requests/<int:id>/approve', methods=['PUT'])
def approve_request(id):
    pr = PurchaseRequest.query.get(id)
    if not pr:
        return jsonify({'code': 404, 'message': '采购申请不存在'}), 404
    
    pr.status = 'approved'
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '审核通过'})

@purchase_bp.route('/requests/<int:id>/reject', methods=['PUT'])
def reject_request(id):
    pr = PurchaseRequest.query.get(id)
    if not pr:
        return jsonify({'code': 404, 'message': '采购申请不存在'}), 404
    
    data = request.get_json()
    pr.status = 'rejected'
    pr.reject_reason = data.get('reason', '')
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '已驳回'})

@purchase_bp.route('/orders', methods=['GET'])
def get_purchase_orders():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    order_no = request.args.get('order_no')
    supplier_id = request.args.get('supplier_id')
    status = request.args.get('status')
    
    query = PurchaseOrder.query
    
    if order_no:
        query = query.filter(PurchaseOrder.order_no.like(f'%{order_no}%'))
    if supplier_id:
        query = query.filter_by(supplier_id=supplier_id)
    if status:
        query = query.filter_by(status=status)
    
    orders = query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': o.id,
                'order_no': o.order_no,
                'supplier_id': o.supplier_id,
                'supplier_name': o.supplier.name if o.supplier else '',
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

@purchase_bp.route('/orders', methods=['POST'])
def create_purchase_order():
    data = request.get_json()
    
    order_no = 'PO' + datetime.now().strftime('%Y%m%d') + str(random.randint(1000, 9999))
    
    order = PurchaseOrder(
        order_no=order_no,
        supplier_id=data['supplier_id'],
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

@purchase_bp.route('/orders/<int:id>/approve', methods=['PUT'])
def approve_order(id):
    order = PurchaseOrder.query.get(id)
    if not order:
        return jsonify({'code': 404, 'message': '采购订单不存在'}), 404
    
    order.status = 'approved'
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '审核通过'})

@purchase_bp.route('/orders/<int:id>', methods=['PUT'])
def update_order(id):
    order = PurchaseOrder.query.get(id)
    if not order:
        return jsonify({'code': 404, 'message': '采购订单不存在'}), 404
    
    data = request.get_json()
    
    if 'supplier_id' in data:
        order.supplier_id = data['supplier_id']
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

@purchase_bp.route('/orders/<int:id>', methods=['DELETE'])
def delete_order(id):
    order = PurchaseOrder.query.get(id)
    if not order:
        return jsonify({'code': 404, 'message': '采购订单不存在'}), 404
    
    db.session.delete(order)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '删除成功'})

@purchase_bp.route('/receipts', methods=['GET'])
def get_receipts():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    
    receipts = PurchaseReceipt.query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': r.id,
                'purchase_order_id': r.purchase_order_id,
                'order_no': r.purchase_order.order_no if r.purchase_order else '',
                'quantity': r.quantity,
                'status': r.status,
                'remark': r.remark,
                'warehouse_id': r.warehouse_id,
                'warehouse_name': r.warehouse.name if r.warehouse else '',
                'receiver_id': r.receiver_id,
                'created_at': r.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for r in receipts.items],
            'total': receipts.total
        }
    })

@purchase_bp.route('/returns', methods=['GET'])
def get_returns():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    
    returns = PurchaseReturn.query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': r.id,
                'purchase_order_id': r.purchase_order_id,
                'order_no': r.purchase_order.order_no if r.purchase_order else '',
                'quantity': r.quantity,
                'reason': r.reason,
                'return_amount': r.return_amount,
                'status': r.status,
                'created_at': r.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for r in returns.items],
            'total': returns.total
        }
    })

@purchase_bp.route('/receipts', methods=['POST'])
def create_receipt():
    data = request.get_json()
    
    order = PurchaseOrder.query.get(data['purchase_order_id'])
    if not order:
        return jsonify({'code': 404, 'message': '采购订单不存在'}), 404
    
    receipt = PurchaseReceipt(
        purchase_order_id=data['purchase_order_id'],
        quantity=data['quantity'],
        status='approved' if data.get('status') == '合格' else 'pending',
        remark=data.get('remark'),
        warehouse_id=data.get('warehouse_id', 1),
        receiver_id=data['receiver_id']
    )
    
    db.session.add(receipt)
    
    if receipt.status == 'approved':
        inventory = Inventory.query.filter_by(product_id=order.product_id, warehouse_id=receipt.warehouse_id).first()
        if not inventory:
            inventory = Inventory(product_id=order.product_id, warehouse_id=receipt.warehouse_id, quantity=0)
            db.session.add(inventory)
        
        before_qty = inventory.quantity
        inventory.quantity += receipt.quantity
        
        change = InventoryChange(
            product_id=order.product_id,
            warehouse_id=receipt.warehouse_id,
            change_type='purchase_in',
            quantity=receipt.quantity,
            before_quantity=before_qty,
            after_quantity=inventory.quantity,
            related_order_id=order.id,
            operator_id=data['receiver_id'],
            remark=f'采购入库: {order.order_no}'
        )
        db.session.add(change)
        order.status = 'received'
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '验收成功', 'data': {'id': receipt.id}})

@purchase_bp.route('/returns', methods=['POST'])
def create_return():
    data = request.get_json()
    
    order = PurchaseOrder.query.get(data['purchase_order_id'])
    if not order:
        return jsonify({'code': 404, 'message': '采购订单不存在'}), 404
    
    return_data = PurchaseReturn(
        purchase_order_id=data['purchase_order_id'],
        quantity=data['quantity'],
        reason=data.get('reason'),
        return_amount=data.get('return_amount'),
        status='approved'
    )
    
    db.session.add(return_data)
    
    inventory = Inventory.query.filter_by(product_id=order.product_id, warehouse_id=1).first()
    if inventory:
        before_qty = inventory.quantity
        inventory.quantity = max(0, inventory.quantity - return_data.quantity)
        
        change = InventoryChange(
            product_id=order.product_id,
            warehouse_id=1,
            change_type='purchase_return',
            quantity=-return_data.quantity,
            before_quantity=before_qty,
            after_quantity=inventory.quantity,
            related_order_id=order.id,
            operator_id=data.get('operator_id', 1),
            remark=f'采购退货: {order.order_no}'
        )
        db.session.add(change)
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '退货成功', 'data': {'id': return_data.id}})

@purchase_bp.route('/suppliers', methods=['GET'])
def get_suppliers():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    name = request.args.get('name')
    status = request.args.get('status')
    
    query = Supplier.query
    
    if name:
        query = query.filter(Supplier.name.like(f'%{name}%'))
    if status is not None:
        query = query.filter_by(status=status == 'true')
    
    suppliers = query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': s.id,
                'name': s.name,
                'contact': s.contact,
                'phone': s.phone,
                'address': s.address,
                'bank': s.bank,
                'tax_rate': s.tax_rate,
                'status': s.status,
                'created_at': s.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for s in suppliers.items],
            'total': suppliers.total
        }
    })

@purchase_bp.route('/suppliers', methods=['POST'])
def create_supplier():
    data = request.get_json()
    
    supplier = Supplier(
        name=data['name'],
        contact=data.get('contact'),
        phone=data.get('phone'),
        address=data.get('address'),
        bank=data.get('bank'),
        tax_rate=data.get('tax_rate', 0.0),
        status=data.get('status', True)
    )
    
    db.session.add(supplier)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': supplier.id}})

@purchase_bp.route('/suppliers/<int:id>', methods=['PUT'])
def update_supplier(id):
    supplier = Supplier.query.get(id)
    if not supplier:
        return jsonify({'code': 404, 'message': '供应商不存在'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        supplier.name = data['name']
    if 'contact' in data:
        supplier.contact = data['contact']
    if 'phone' in data:
        supplier.phone = data['phone']
    if 'address' in data:
        supplier.address = data['address']
    if 'bank' in data:
        supplier.bank = data['bank']
    if 'tax_rate' in data:
        supplier.tax_rate = data['tax_rate']
    if 'status' in data:
        supplier.status = data['status']
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '更新成功'})

@purchase_bp.route('/suppliers/<int:id>', methods=['DELETE'])
def delete_supplier(id):
    supplier = Supplier.query.get(id)
    if not supplier:
        return jsonify({'code': 404, 'message': '供应商不存在'}), 404
    
    db.session.delete(supplier)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '删除成功'})