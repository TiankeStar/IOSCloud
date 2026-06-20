from flask import Blueprint, request, jsonify
from app import db
from app.models import PurchaseOrder, SalesOrder, Inventory, Product, Supplier, Customer, PaymentRecord
from datetime import datetime

report_bp = Blueprint('report', __name__)

@report_bp.route('/purchase', methods=['GET'])
def get_purchase_report():
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    supplier_id = request.args.get('supplier_id')
    
    query = PurchaseOrder.query
    
    if start_date:
        query = query.filter(PurchaseOrder.created_at >= datetime.strptime(start_date, '%Y-%m-%d'))
    if end_date:
        query = query.filter(PurchaseOrder.created_at <= datetime.strptime(end_date, '%Y-%m-%d'))
    if supplier_id:
        query = query.filter_by(supplier_id=supplier_id)
    
    orders = query.all()
    
    total_amount = sum(o.total_amount for o in orders)
    total_quantity = sum(o.quantity for o in orders)
    
    supplier_stats = {}
    for o in orders:
        key = o.supplier_id
        if key not in supplier_stats:
            supplier_stats[key] = {'name': o.supplier.name if o.supplier else '', 'amount': 0, 'quantity': 0}
        supplier_stats[key]['amount'] += o.total_amount
        supplier_stats[key]['quantity'] += o.quantity
    
    product_stats = {}
    for o in orders:
        key = o.product_id
        if key not in product_stats:
            product_stats[key] = {'name': o.product.name if o.product else '', 'quantity': 0}
        product_stats[key]['quantity'] += o.quantity
    
    return jsonify({
        'code': 200,
        'data': {
            'summary': {
                'total_amount': total_amount,
                'total_quantity': total_quantity,
                'order_count': len(orders)
            },
            'supplier_ranking': sorted(supplier_stats.values(), key=lambda x: x['amount'], reverse=True)[:10],
            'product_ranking': sorted(product_stats.values(), key=lambda x: x['quantity'], reverse=True)[:10],
            'details': [{
                'order_no': o.order_no,
                'supplier_name': o.supplier.name if o.supplier else '',
                'product_name': o.product.name if o.product else '',
                'quantity': o.quantity,
                'unit_price': o.unit_price,
                'total_amount': o.total_amount,
                'created_at': o.created_at.strftime('%Y-%m-%d')
            } for o in orders]
        }
    })

@report_bp.route('/sales', methods=['GET'])
def get_sales_report():
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    customer_id = request.args.get('customer_id')
    
    query = SalesOrder.query
    
    if start_date:
        query = query.filter(SalesOrder.created_at >= datetime.strptime(start_date, '%Y-%m-%d'))
    if end_date:
        query = query.filter(SalesOrder.created_at <= datetime.strptime(end_date, '%Y-%m-%d'))
    if customer_id:
        query = query.filter_by(customer_id=customer_id)
    
    orders = query.all()
    
    total_amount = sum(o.total_amount for o in orders)
    total_quantity = sum(o.quantity for o in orders)
    
    customer_stats = {}
    for o in orders:
        key = o.customer_id
        if key not in customer_stats:
            customer_stats[key] = {'name': o.customer.name if o.customer else '', 'amount': 0, 'quantity': 0}
        customer_stats[key]['amount'] += o.total_amount
        customer_stats[key]['quantity'] += o.quantity
    
    product_stats = {}
    for o in orders:
        key = o.product_id
        if key not in product_stats:
            product_stats[key] = {'name': o.product.name if o.product else '', 'quantity': 0, 'amount': 0}
        product_stats[key]['quantity'] += o.quantity
        product_stats[key]['amount'] += o.total_amount
    
    return jsonify({
        'code': 200,
        'data': {
            'summary': {
                'total_amount': total_amount,
                'total_quantity': total_quantity,
                'order_count': len(orders)
            },
            'customer_ranking': sorted(customer_stats.values(), key=lambda x: x['amount'], reverse=True)[:10],
            'product_ranking': sorted(product_stats.values(), key=lambda x: x['amount'], reverse=True)[:10],
            'details': [{
                'order_no': o.order_no,
                'customer_name': o.customer.name if o.customer else '',
                'product_name': o.product.name if o.product else '',
                'quantity': o.quantity,
                'unit_price': o.unit_price,
                'total_amount': o.total_amount,
                'created_at': o.created_at.strftime('%Y-%m-%d')
            } for o in orders]
        }
    })

@report_bp.route('/inventory', methods=['GET'])
def get_inventory_report():
    warehouse_id = request.args.get('warehouse_id')
    category_id = request.args.get('category_id')
    
    query = Inventory.query
    
    if warehouse_id:
        query = query.filter_by(warehouse_id=warehouse_id)
    
    inventories = query.all()
    
    total_quantity = sum(i.quantity for i in inventories)
    total_cost = sum(i.quantity * (i.product.cost_price if i.product else 0) for i in inventories)
    
    low_stock_count = sum(1 for i in inventories if i.product and i.quantity < i.product.min_stock)
    high_stock_count = sum(1 for i in inventories if i.product and i.quantity > i.product.max_stock)
    
    product_stats = []
    for i in inventories:
        product_stats.append({
            'id': i.product_id,
            'name': i.product.name if i.product else '',
            'spec': i.product.spec if i.product else '',
            'warehouse_name': i.warehouse.name if i.warehouse else '',
            'quantity': i.quantity,
            'cost_price': i.product.cost_price if i.product else 0,
            'total_cost': i.quantity * (i.product.cost_price if i.product else 0),
            'min_stock': i.product.min_stock if i.product else 0,
            'max_stock': i.product.max_stock if i.product else 0
        })
    
    return jsonify({
        'code': 200,
        'data': {
            'summary': {
                'total_quantity': total_quantity,
                'total_cost': total_cost,
                'product_count': len(inventories),
                'low_stock_count': low_stock_count,
                'high_stock_count': high_stock_count
            },
            'details': product_stats
        }
    })

@report_bp.route('/profit', methods=['GET'])
def get_profit_report():
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    sales_query = SalesOrder.query
    purchase_query = PurchaseOrder.query
    
    if start_date:
        sales_query = sales_query.filter(SalesOrder.created_at >= datetime.strptime(start_date, '%Y-%m-%d'))
        purchase_query = purchase_query.filter(PurchaseOrder.created_at >= datetime.strptime(start_date, '%Y-%m-%d'))
    if end_date:
        sales_query = sales_query.filter(SalesOrder.created_at <= datetime.strptime(end_date, '%Y-%m-%d'))
        purchase_query = purchase_query.filter(PurchaseOrder.created_at <= datetime.strptime(end_date, '%Y-%m-%d'))
    
    sales_orders = sales_query.all()
    purchase_orders = purchase_query.all()
    
    total_sales = sum(o.total_amount for o in sales_orders)
    total_purchase = sum(o.total_amount for o in purchase_orders)
    
    profit = total_sales - total_purchase
    
    return jsonify({
        'code': 200,
        'data': {
            'total_sales': total_sales,
            'total_purchase': total_purchase,
            'profit': profit,
            'profit_margin': (profit / total_sales * 100) if total_sales > 0 else 0
        }
    })

@report_bp.route('/dashboard', methods=['GET'])
def get_dashboard():
    today = datetime.now().date()
    
    today_purchase = PurchaseOrder.query.filter(PurchaseOrder.created_at >= datetime.combine(today, datetime.min.time())).all()
    today_sales = SalesOrder.query.filter(SalesOrder.created_at >= datetime.combine(today, datetime.min.time())).all()
    
    pending_purchase = PurchaseOrder.query.filter_by(status='pending').count()
    pending_sales = SalesOrder.query.filter_by(status='pending').count()
    
    alerts = Inventory.query.join(Product).filter((Inventory.quantity < Product.min_stock) | (Inventory.quantity > Product.max_stock)).count()
    
    total_inventory = sum(i.quantity for i in Inventory.query.all())
    
    return jsonify({
        'code': 200,
        'data': {
            'total_inventory': total_inventory,
            'today_purchase_amount': sum(o.total_amount for o in today_purchase),
            'today_purchase_count': len(today_purchase),
            'today_sales_amount': sum(o.total_amount for o in today_sales),
            'today_sales_count': len(today_sales),
            'alert_count': alerts,
            'pending_purchase': pending_purchase,
            'pending_sales': pending_sales
        }
    })