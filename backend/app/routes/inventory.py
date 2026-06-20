from flask import Blueprint, request, jsonify
from app import db
from app.models import Product, ProductCategory, Unit, Warehouse, Inventory, InventoryChange, InventoryCheck, InventoryTransfer, InventoryLossGain
from datetime import datetime
import random

inventory_bp = Blueprint('inventory', __name__)

@inventory_bp.route('/products', methods=['GET'])
def get_products():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    name = request.args.get('name')
    category_id = request.args.get('category_id')
    
    query = Product.query
    
    if name:
        query = query.filter(Product.name.like(f'%{name}%'))
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    products = query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': p.id,
                'name': p.name,
                'spec': p.spec,
                'model': p.model,
                'unit_id': p.unit_id,
                'unit_name': p.unit.name if p.unit else '',
                'category_id': p.category_id,
                'category_name': p.category.name if p.category else '',
                'cost_price': p.cost_price,
                'sell_price': p.sell_price,
                'min_stock': p.min_stock,
                'max_stock': p.max_stock,
                'barcode': p.barcode,
                'image': p.image,
                'created_at': p.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for p in products.items],
            'total': products.total
        }
    })

@inventory_bp.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
    
    product = Product(
        name=data['name'],
        spec=data.get('spec'),
        model=data.get('model'),
        unit_id=data.get('unit_id'),
        category_id=data.get('category_id'),
        cost_price=data.get('cost_price', 0.0),
        sell_price=data.get('sell_price', 0.0),
        min_stock=data.get('min_stock', 0),
        max_stock=data.get('max_stock', 1000),
        barcode=data.get('barcode'),
        image=data.get('image')
    )
    
    db.session.add(product)
    db.session.commit()
    
    inventory = Inventory(product_id=product.id, warehouse_id=1, quantity=0)
    db.session.add(inventory)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': product.id}})

@inventory_bp.route('/products/<int:id>', methods=['PUT'])
def update_product(id):
    product = Product.query.get(id)
    if not product:
        return jsonify({'code': 404, 'message': '商品不存在'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        product.name = data['name']
    if 'spec' in data:
        product.spec = data['spec']
    if 'model' in data:
        product.model = data['model']
    if 'unit_id' in data:
        product.unit_id = data['unit_id']
    if 'category_id' in data:
        product.category_id = data['category_id']
    if 'cost_price' in data:
        product.cost_price = data['cost_price']
    if 'sell_price' in data:
        product.sell_price = data['sell_price']
    if 'min_stock' in data:
        product.min_stock = data['min_stock']
    if 'max_stock' in data:
        product.max_stock = data['max_stock']
    if 'barcode' in data:
        product.barcode = data['barcode']
    if 'image' in data:
        product.image = data['image']
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '更新成功'})

@inventory_bp.route('/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    product = Product.query.get(id)
    if not product:
        return jsonify({'code': 404, 'message': '商品不存在'}), 404
    
    db.session.delete(product)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '删除成功'})

@inventory_bp.route('/categories', methods=['GET'])
def get_categories():
    categories = ProductCategory.query.all()
    
    def build_tree(categories, parent_id=None):
        result = []
        for cat in categories:
            if cat.parent_id == parent_id:
                children = build_tree(categories, cat.id)
                result.append({
                    'id': cat.id,
                    'name': cat.name,
                    'parent_id': cat.parent_id,
                    'children': children
                })
        return result
    
    return jsonify({'code': 200, 'data': build_tree(categories)})

@inventory_bp.route('/categories', methods=['POST'])
def create_category():
    data = request.get_json()
    
    category = ProductCategory(
        name=data['name'],
        parent_id=data.get('parent_id')
    )
    
    db.session.add(category)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': category.id}})

@inventory_bp.route('/categories/<int:id>', methods=['PUT'])
def update_category(id):
    category = ProductCategory.query.get(id)
    if not category:
        return jsonify({'code': 404, 'message': '分类不存在'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        category.name = data['name']
    if 'parent_id' in data:
        category.parent_id = data['parent_id']
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '更新成功'})

@inventory_bp.route('/categories/<int:id>', methods=['DELETE'])
def delete_category(id):
    category = ProductCategory.query.get(id)
    if not category:
        return jsonify({'code': 404, 'message': '分类不存在'}), 404
    
    db.session.delete(category)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '删除成功'})

@inventory_bp.route('/warehouses', methods=['GET'])
def get_warehouses():
    warehouses = Warehouse.query.all()
    
    return jsonify({
        'code': 200,
        'data': [{
            'id': w.id,
            'name': w.name,
            'address': w.address,
            'manager': w.manager,
            'phone': w.phone,
            'is_default': w.is_default,
            'created_at': w.created_at.strftime('%Y-%m-%d %H:%M:%S')
        } for w in warehouses]
    })

@inventory_bp.route('/warehouses', methods=['POST'])
def create_warehouse():
    data = request.get_json()
    
    warehouse = Warehouse(
        name=data['name'],
        address=data.get('address'),
        manager=data.get('manager'),
        phone=data.get('phone'),
        is_default=data.get('is_default', False)
    )
    
    db.session.add(warehouse)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': warehouse.id}})

@inventory_bp.route('/warehouses/<int:id>', methods=['PUT'])
def update_warehouse(id):
    warehouse = Warehouse.query.get(id)
    if not warehouse:
        return jsonify({'code': 404, 'message': '仓库不存在'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        warehouse.name = data['name']
    if 'address' in data:
        warehouse.address = data['address']
    if 'manager' in data:
        warehouse.manager = data['manager']
    if 'phone' in data:
        warehouse.phone = data['phone']
    if 'is_default' in data:
        warehouse.is_default = data['is_default']
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '更新成功'})

@inventory_bp.route('/warehouses/<int:id>', methods=['DELETE'])
def delete_warehouse(id):
    warehouse = Warehouse.query.get(id)
    if not warehouse:
        return jsonify({'code': 404, 'message': '仓库不存在'}), 404
    
    db.session.delete(warehouse)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '删除成功'})

@inventory_bp.route('/inventory', methods=['GET'])
def get_inventory():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    product_id = request.args.get('product_id')
    warehouse_id = request.args.get('warehouse_id')
    
    query = Inventory.query
    
    if product_id:
        query = query.filter_by(product_id=product_id)
    if warehouse_id:
        query = query.filter_by(warehouse_id=warehouse_id)
    
    inventories = query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': i.id,
                'product_id': i.product_id,
                'product_name': i.product.name if i.product else '',
                'product_spec': i.product.spec if i.product else '',
                'warehouse_id': i.warehouse_id,
                'warehouse_name': i.warehouse.name if i.warehouse else '',
                'quantity': i.quantity,
                'min_stock': i.product.min_stock if i.product else 0,
                'max_stock': i.product.max_stock if i.product else 0,
                'cost_price': i.product.cost_price if i.product else 0,
                'total_cost': i.quantity * (i.product.cost_price if i.product else 0)
            } for i in inventories.items],
            'total': inventories.total
        }
    })

@inventory_bp.route('/checks', methods=['GET'])
def get_checks():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    
    checks = InventoryCheck.query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': c.id,
                'check_no': c.check_no,
                'product_id': c.product_id,
                'product_name': c.product.name if c.product else '',
                'product_spec': c.product.spec if c.product else '',
                'warehouse_id': c.warehouse_id,
                'warehouse_name': c.warehouse.name if c.warehouse else '',
                'system_quantity': c.system_quantity,
                'actual_quantity': c.actual_quantity,
                'diff_quantity': c.diff_quantity,
                'diff_amount': c.diff_amount,
                'status': c.status,
                'remark': c.remark,
                'created_at': c.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for c in checks.items],
            'total': checks.total
        }
    })

@inventory_bp.route('/checks', methods=['POST'])
def create_check():
    data = request.get_json()
    
    check_no = 'CK' + datetime.now().strftime('%Y%m%d') + str(random.randint(1000, 9999))
    
    check = InventoryCheck(
        check_no=check_no,
        product_id=data['product_id'],
        warehouse_id=data.get('warehouse_id', 1),
        system_quantity=data['system_quantity'],
        actual_quantity=data['actual_quantity'],
        diff_quantity=data['actual_quantity'] - data['system_quantity'],
        diff_amount=(data['actual_quantity'] - data['system_quantity']) * data.get('cost_price', 0),
        checker_id=data['checker_id'],
        remark=data.get('remark'),
        status='approved'
    )
    
    db.session.add(check)
    
    inventory = Inventory.query.filter_by(product_id=data['product_id'], warehouse_id=check.warehouse_id).first()
    if inventory:
        before_qty = inventory.quantity
        inventory.quantity = check.actual_quantity
        
        change_type = 'check_gain' if check.diff_quantity > 0 else 'check_loss' if check.diff_quantity < 0 else 'check'
        
        change = InventoryChange(
            product_id=data['product_id'],
            warehouse_id=check.warehouse_id,
            change_type=change_type,
            quantity=check.diff_quantity,
            before_quantity=before_qty,
            after_quantity=inventory.quantity,
            related_order_id=check.id,
            operator_id=data['checker_id'],
            remark=f'盘点: {check_no}'
        )
        db.session.add(change)
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '盘点成功', 'data': {'id': check.id}})

@inventory_bp.route('/transfers', methods=['GET'])
def get_transfers():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    
    transfers = InventoryTransfer.query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': t.id,
                'transfer_no': t.transfer_no,
                'product_id': t.product_id,
                'product_name': t.product.name if t.product else '',
                'product_spec': t.product.spec if t.product else '',
                'from_warehouse_id': t.from_warehouse_id,
                'from_warehouse_name': t.from_warehouse.name if t.from_warehouse else '',
                'to_warehouse_id': t.to_warehouse_id,
                'to_warehouse_name': t.to_warehouse.name if t.to_warehouse else '',
                'quantity': t.quantity,
                'remark': t.remark,
                'created_at': t.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for t in transfers.items],
            'total': transfers.total
        }
    })

@inventory_bp.route('/transfers', methods=['POST'])
def create_transfer():
    data = request.get_json()
    
    transfer_no = 'TF' + datetime.now().strftime('%Y%m%d') + str(random.randint(1000, 9999))
    
    from_inv = Inventory.query.filter_by(product_id=data['product_id'], warehouse_id=data['from_warehouse_id']).first()
    if not from_inv or from_inv.quantity < data['quantity']:
        return jsonify({'code': 400, 'message': '调出仓库库存不足'}), 400
    
    transfer = InventoryTransfer(
        transfer_no=transfer_no,
        product_id=data['product_id'],
        from_warehouse_id=data['from_warehouse_id'],
        to_warehouse_id=data['to_warehouse_id'],
        quantity=data['quantity'],
        operator_id=data['operator_id'],
        remark=data.get('remark')
    )
    
    db.session.add(transfer)
    
    before_from = from_inv.quantity
    from_inv.quantity -= data['quantity']
    
    to_inv = Inventory.query.filter_by(product_id=data['product_id'], warehouse_id=data['to_warehouse_id']).first()
    if not to_inv:
        to_inv = Inventory(product_id=data['product_id'], warehouse_id=data['to_warehouse_id'], quantity=0)
        db.session.add(to_inv)
    
    before_to = to_inv.quantity
    to_inv.quantity += data['quantity']
    
    change_from = InventoryChange(
        product_id=data['product_id'],
        warehouse_id=data['from_warehouse_id'],
        change_type='transfer_out',
        quantity=-data['quantity'],
        before_quantity=before_from,
        after_quantity=from_inv.quantity,
        related_order_id=transfer.id,
        operator_id=data['operator_id'],
        remark=f'调拨出: {transfer_no}'
    )
    db.session.add(change_from)
    
    change_to = InventoryChange(
        product_id=data['product_id'],
        warehouse_id=data['to_warehouse_id'],
        change_type='transfer_in',
        quantity=data['quantity'],
        before_quantity=before_to,
        after_quantity=to_inv.quantity,
        related_order_id=transfer.id,
        operator_id=data['operator_id'],
        remark=f'调拨入: {transfer_no}'
    )
    db.session.add(change_to)
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '调拨成功', 'data': {'id': transfer.id}})

@inventory_bp.route('/loss-gains', methods=['GET'])
def get_loss_gains():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    
    loss_gains = InventoryLossGain.query.paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': lg.id,
                'product_id': lg.product_id,
                'product_name': lg.product.name if lg.product else '',
                'product_spec': lg.product.spec if lg.product else '',
                'warehouse_id': lg.warehouse_id,
                'warehouse_name': lg.warehouse.name if lg.warehouse else '',
                'type': lg.type,
                'quantity': lg.quantity,
                'reason': lg.reason,
                'status': lg.status,
                'created_at': lg.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for lg in loss_gains.items],
            'total': loss_gains.total
        }
    })

@inventory_bp.route('/loss-gains', methods=['POST'])
def create_loss_gain():
    data = request.get_json()
    
    loss_gain = InventoryLossGain(
        product_id=data['product_id'],
        warehouse_id=data.get('warehouse_id', 1),
        type=data['type'],
        quantity=data['quantity'],
        reason=data.get('reason'),
        applicant_id=data['applicant_id'],
        status='approved'
    )
    
    db.session.add(loss_gain)
    
    inventory = Inventory.query.filter_by(product_id=data['product_id'], warehouse_id=loss_gain.warehouse_id).first()
    if inventory:
        before_qty = inventory.quantity
        
        if loss_gain.type == 'loss':
            inventory.quantity = max(0, inventory.quantity - loss_gain.quantity)
            change_qty = -loss_gain.quantity
        else:
            inventory.quantity += loss_gain.quantity
            change_qty = loss_gain.quantity
        
        change = InventoryChange(
            product_id=data['product_id'],
            warehouse_id=loss_gain.warehouse_id,
            change_type=loss_gain.type,
            quantity=change_qty,
            before_quantity=before_qty,
            after_quantity=inventory.quantity,
            related_order_id=loss_gain.id,
            operator_id=data['applicant_id'],
            remark=f'报损报溢: {loss_gain.type}'
        )
        db.session.add(change)
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '操作成功', 'data': {'id': loss_gain.id}})

@inventory_bp.route('/alerts', methods=['GET'])
def get_alerts():
    inventories = Inventory.query.all()
    alerts = []
    
    for inv in inventories:
        if inv.product:
            if inv.quantity < inv.product.min_stock:
                alerts.append({
                    'id': inv.id,
                    'product_id': inv.product_id,
                    'product_name': inv.product.name,
                    'product_spec': inv.product.spec,
                    'warehouse_name': inv.warehouse.name,
                    'current_stock': inv.quantity,
                    'min_stock': inv.product.min_stock,
                    'type': 'low'
                })
            elif inv.quantity > inv.product.max_stock:
                alerts.append({
                    'id': inv.id,
                    'product_id': inv.product_id,
                    'product_name': inv.product.name,
                    'product_spec': inv.product.spec,
                    'warehouse_name': inv.warehouse.name,
                    'current_stock': inv.quantity,
                    'max_stock': inv.product.max_stock,
                    'type': 'high'
                })
    
    return jsonify({'code': 200, 'data': alerts})