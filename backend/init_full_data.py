from app import create_app, db
from app.models import (
    User, Role, Unit, ProductCategory, Warehouse, Product,
    Supplier, Customer, Inventory, PurchaseOrder, SalesOrder,
    PurchaseReceipt, SalesDelivery, PaymentRecord,
    InventoryCheck, InventoryTransfer, InventoryLossGain
)
from datetime import datetime, timedelta
import random

def init_full_database():
    app = create_app()

    with app.app_context():
        print("=" * 60)
        print("开始初始化完整数据库...")
        print("=" * 60)

        # 1. 清空所有表数据
        print("\n[1/15] 清空数据库...")
        db.drop_all()
        db.create_all()
        print("    [OK] 所有表已清空并重建")

        # 2. 创建角色
        print("\n[2/15] 创建角色数据...")
        admin_role = Role(
            name='管理员',
            description='系统管理员，拥有所有权限',
            permissions='{"purchase": true, "inventory": true, "sales": true, "report": true, "system": true, "base": true}'
        )
        user_role = Role(
            name='普通用户',
            description='普通用户，拥有基础业务权限',
            permissions='{"purchase": true, "inventory": true, "sales": true, "report": true}'
        )
        db.session.add_all([admin_role, user_role])
        db.session.commit()
        print("    [OK] 角色: 管理员、普通用户")

        # 3. 创建用户
        print("\n[3/15] 创建用户数据...")
        users = [
            User(username='admin', name='张明', phone='13812345601', department='信息中心', role_id=1),
            User(username='buyer01', name='李华', phone='13812345602', department='采购部', role_id=2),
            User(username='seller01', name='王芳', phone='13812345603', department='销售部', role_id=2),
            User(username='warehouse01', name='赵强', phone='13812345604', department='仓储部', role_id=2),
            User(username='account01', name='陈静', phone='13812345605', department='财务部', role_id=2),
        ]
        for u in users:
            u.set_password('123456')
        db.session.add_all(users)
        db.session.commit()
        print("    [OK] 用户: admin, buyer01(采购), seller01(销售), warehouse01(仓储), account01(财务)")

        # 4. 创建单位
        print("\n[4/15] 创建单位数据...")
        units = [Unit(name='个'), Unit(name='台'), Unit(name='箱'), Unit(name='件'), 
                 Unit(name='套'), Unit(name='米'), Unit(name='卷'), Unit(name='桶')]
        db.session.add_all(units)
        db.session.commit()
        print(f"    [OK] 单位: {', '.join([u.name for u in units])}")

        # 5. 创建商品分类
        print("\n[5/15] 创建商品分类数据...")
        categories = [
            ProductCategory(name='电子产品'),
            ProductCategory(name='办公用品'),
            ProductCategory(name='五金工具'),
            ProductCategory(name='劳保用品'),
            ProductCategory(name='包装材料')
        ]
        db.session.add_all(categories)
        db.session.commit()
        
        cat_ids = {c.name: c.id for c in categories}
        print(f"    [OK] 分类: {', '.join(cat_ids.keys())}")

        # 6. 创建仓库
        print("\n[6/15] 创建仓库数据...")
        warehouses = [
            Warehouse(name='中心仓库', address='北京市朝阳区建国路88号', manager='赵强', phone='010-12345601', is_default=True),
            Warehouse(name='东区分仓', address='北京市朝阳区东三环中路', manager='刘伟', phone='010-12345602', is_default=False),
            Warehouse(name='西区分仓', address='北京市海淀区西二旗', manager='陈刚', phone='010-12345603', is_default=False)
        ]
        db.session.add_all(warehouses)
        db.session.commit()
        print(f"    [OK] 仓库: 中心仓库(默认), 东区分仓, 西区分仓")

        # 7. 创建商品（真实商品，与供应商有关联）
        print("\n[7/15] 创建商品数据...")
        products = [
            # 电子产品类 - 联想、华为、罗技等供应商提供
            Product(name='联想ThinkPad笔记本', spec='14英寸/i5/8GB/512GB', model='T490', unit_id=1, category_id=cat_ids['电子产品'], 
                   cost_price=4500.00, sell_price=5299.00, min_stock=5, max_stock=50, barcode='693123456001'),
            Product(name='戴尔U2720Q显示器', spec='27英寸/2K/IPS', model='U2720Q', unit_id=1, category_id=cat_ids['电子产品'],
                   cost_price=1800.00, sell_price=2499.00, min_stock=10, max_stock=100, barcode='693123456002'),
            Product(name='罗技M590无线鼠标', spec='静音/蓝牙双模', model='M590', unit_id=1, category_id=cat_ids['电子产品'],
                   cost_price=120.00, sell_price=199.00, min_stock=20, max_stock=200, barcode='693123456003'),
            Product(name='华为AX3 Pro路由器', spec='双频/WiFi6/穿墙', model='AX3 Pro', unit_id=1, category_id=cat_ids['电子产品'],
                   cost_price=220.00, sell_price=329.00, min_stock=15, max_stock=150, barcode='693123456004'),
            Product(name='HP M281fdw打印机', spec='彩色激光/多功能', model='M281fdw', unit_id=1, category_id=cat_ids['电子产品'],
                   cost_price=1600.00, sell_price=2199.00, min_stock=8, max_stock=50, barcode='693123456005'),
            
            # 办公用品类 - 得力、晨光等供应商提供
            Product(name='得力0388订书机', spec='省力型/装订25页', model='0388', unit_id=1, category_id=cat_ids['办公用品'],
                   cost_price=18.00, sell_price=28.00, min_stock=50, max_stock=500, barcode='693123456006'),
            Product(name='得力A4复印纸', spec='70g/500张/包', model='DL-7080', unit_id=2, category_id=cat_ids['办公用品'],
                   cost_price=16.00, sell_price=22.00, min_stock=100, max_stock=1000, barcode='693123456007'),
            Product(name='晨光MG-2100中性笔', spec='0.5mm/黑色/12支装', model='MG-2100', unit_id=2, category_id=cat_ids['办公用品'],
                   cost_price=8.00, sell_price=12.00, min_stock=100, max_stock=1000, barcode='693123456008'),
            Product(name='得力5层文件柜', spec='塑料/5层/大号', model='DL-9088', unit_id=1, category_id=cat_ids['办公用品'],
                   cost_price=85.00, sell_price=128.00, min_stock=15, max_stock=120, barcode='693123456009'),
            Product(name='齐心文件夹', spec='A4/PP材质/10个装', model='QX-330', unit_id=2, category_id=cat_ids['办公用品'],
                   cost_price=15.00, sell_price=22.00, min_stock=50, max_stock=500, barcode='693123456010'),
            
            # 五金工具类 - 世达等供应商提供
            Product(name='世达SD-9821电动螺丝刀', spec='充电式/起子机', model='SD-9821', unit_id=1, category_id=cat_ids['五金工具'],
                   cost_price=180.00, sell_price=268.00, min_stock=10, max_stock=80, barcode='693123456011'),
            Product(name='博世GSB180电钻', spec='18V/充电式', model='GSB180', unit_id=1, category_id=cat_ids['五金工具'],
                   cost_price=380.00, sell_price=528.00, min_stock=8, max_stock=50, barcode='693123456012'),
            Product(name='得力卷尺', spec='5米/钢卷尺', model='DL-9005', unit_id=1, category_id=cat_ids['五金工具'],
                   cost_price=12.00, sell_price=18.00, min_stock=50, max_stock=500, barcode='693123456013'),
            
            # 劳保用品类 - 3M等供应商提供
            Product(name='3M 9501VT口罩', spec='N95/20只装', model='9501VT', unit_id=2, category_id=cat_ids['劳保用品'],
                   cost_price=35.00, sell_price=58.00, min_stock=50, max_stock=500, barcode='693123456014'),
            Product(name='耐油乳胶手套', spec='加厚/M码/10双装', model='NR-001', unit_id=2, category_id=cat_ids['劳保用品'],
                   cost_price=12.00, sell_price=18.00, min_stock=50, max_stock=500, barcode='693123456015'),
            Product(name='安全帽', spec='ABS材质/白色', model='SA-001', unit_id=1, category_id=cat_ids['劳保用品'],
                   cost_price=35.00, sell_price=55.00, min_stock=30, max_stock=300, barcode='693123456016'),
            
            # 包装材料类
            Product(name='三层纸箱', spec='50*40*30cm', model='ZX-5440', unit_id=1, category_id=cat_ids['包装材料'],
                   cost_price=3.50, sell_price=5.00, min_stock=200, max_stock=2000, barcode='693123456017'),
            Product(name='气泡膜', spec='宽50cm/100米/卷', model='QPM-50100', unit_id=7, category_id=cat_ids['包装材料'],
                   cost_price=45.00, sell_price=68.00, min_stock=30, max_stock=300, barcode='693123456018'),
            Product(name='打包带', spec='PP材质/宽12mm', model='DB-12', unit_id=7, category_id=cat_ids['包装材料'],
                   cost_price=28.00, sell_price=42.00, min_stock=30, max_stock=300, barcode='693123456019'),
        ]
        db.session.add_all(products)
        db.session.commit()
        print(f"    [OK] 商品: 共创建 {len(products)} 个商品")

        # 8. 创建供应商（与商品有合理关联）
        print("\n[8/15] 创建供应商数据...")
        suppliers = [
            Supplier(name='联想（北京）科技有限公司', contact='陈经理', phone='010-88886666',
                    address='北京市海淀区上地信息路', bank='中国工商银行北京分行', tax_rate=13.00, status=True),
            Supplier(name='戴尔（中国）有限公司', contact='周经理', phone='021-88887777',
                    address='上海市浦东新区张江高科', bank='中国银行上海分行', tax_rate=13.00, status=True),
            Supplier(name='华为技术有限公司', contact='张经理', phone='0755-88889999',
                    address='广东省深圳市龙岗区', bank='招商银行深圳分行', tax_rate=13.00, status=True),
            Supplier(name='得力集团有限公司', contact='王经理', phone='0574-88889999',
                    address='浙江省宁波市鄞州区', bank='中国银行宁波分行', tax_rate=13.00, status=True),
            Supplier(name='3M中国有限公司', contact='李经理', phone='021-12345678',
                    address='上海市漕河泾开发区', bank='中国建设银行上海分行', tax_rate=13.00, status=True),
            Supplier(name='罗技电子（苏州）有限公司', contact='刘经理', phone='0512-88889999',
                    address='江苏省苏州市工业园区', bank='中国农业银行苏州分行', tax_rate=13.00, status=True),
            Supplier(name='博世（中国）投资有限公司', contact='赵经理', phone='021-88880000',
                    address='上海市静安区南京西路', bank='交通银行上海分行', tax_rate=13.00, status=True),
        ]
        db.session.add_all(suppliers)
        db.session.commit()
        print(f"    [OK] 供应商: 共创建 {len(suppliers)} 家")

        # 9. 创建客户
        print("\n[9/15] 创建客户数据...")
        customers = [
            Customer(name='北京华联超市有限公司', contact='孙经理', phone='010-88880001',
                    address='北京市朝阳区建国路', bank='中国工商银行北京朝阳支行', customer_type='连锁超市', status=True),
            Customer(name='上海苏宁易购销售有限公司', contact='周经理', phone='021-88880002',
                    address='上海市浦东新区张江高科', bank='中国建设银行上海浦东分行', customer_type='电器连锁', status=True),
            Customer(name='广州国美电器有限公司', contact='吴经理', phone='020-88880003',
                    address='广州市天河区珠江新城', bank='中国农业银行广州天河支行', customer_type='电器连锁', status=True),
            Customer(name='深圳顺丰速运有限公司', contact='郑经理', phone='0755-88880004',
                    address='深圳市福田区华强北', bank='招商银行深圳福田支行', customer_type='物流企业', status=True),
            Customer(name='杭州阿里巴巴网络技术有限公司', contact='马经理', phone='0571-88880005',
                    address='杭州市余杭区未来科技城', bank='中国银行杭州余杭支行', customer_type='互联网企业', status=True),
            Customer(name='成都伊藤洋华堂有限公司', contact='林经理', phone='028-88880006',
                    address='成都市锦江区春熙路', bank='中国工商银行成都春熙支行', customer_type='百货商场', status=True),
            Customer(name='武汉中百仓储超市有限公司', contact='徐经理', phone='027-88880007',
                    address='武汉市江汉区解放大道', bank='中国建设银行武汉江汉支行', customer_type='连锁超市', status=True),
            Customer(name='京东物流有限公司', contact='陈经理', phone='010-88880008',
                    address='北京市大兴区亦庄', bank='中国农业银行北京分行', customer_type='物流企业', status=True),
        ]
        db.session.add_all(customers)
        db.session.commit()
        print(f"    [OK] 客户: 共创建 {len(customers)} 家")

        # 10. 创建库存记录（每个商品在每个仓库都有库存）
        print("\n[10/15] 创建库存数据...")
        inventory_list = []
        for product in products:
            for warehouse in warehouses:
                quantity = random.randint(20, 300) if warehouse.id == 1 else random.randint(5, 100)
                inv = Inventory(product_id=product.id, warehouse_id=warehouse.id, quantity=quantity)
                inventory_list.append(inv)
        db.session.add_all(inventory_list)
        db.session.commit()
        print(f"    [OK] 库存: 为 {len(products)} 个商品在 {len(warehouses)} 个仓库创建了库存")

        # 11. 创建采购订单（关联供应商和对应商品）
        print("\n[11/15] 创建采购订单数据...")
        purchase_orders = [
            # 从联想采购笔记本
            PurchaseOrder(order_no='PO20260501001', supplier_id=1, product_id=1, quantity=10,
                         unit_price=4500.00, total_amount=45000.00,
                         delivery_date=datetime.now().date() + timedelta(days=7),
                         payment_method='转账', remark='季度采购计划', status='approved',
                         created_at=datetime.now() - timedelta(days=5)),
            # 从戴尔采购显示器
            PurchaseOrder(order_no='PO20260501002', supplier_id=2, product_id=2, quantity=20,
                         unit_price=1800.00, total_amount=36000.00,
                         delivery_date=datetime.now().date() + timedelta(days=5),
                         payment_method='月结', remark='门店扩张采购', status='approved',
                         created_at=datetime.now() - timedelta(days=4)),
            # 从华为采购路由器
            PurchaseOrder(order_no='PO20260502001', supplier_id=3, product_id=4, quantity=30,
                         unit_price=220.00, total_amount=6600.00,
                         delivery_date=datetime.now().date() + timedelta(days=5),
                         payment_method='转账', remark='路由器补货', status='pending',
                         created_at=datetime.now() - timedelta(days=2)),
            # 从得力采购办公用品
            PurchaseOrder(order_no='PO20260502002', supplier_id=4, product_id=6, quantity=200,
                         unit_price=16.00, total_amount=3200.00,
                         delivery_date=datetime.now().date() + timedelta(days=3),
                         payment_method='月结', remark='办公用品月采购', status='approved',
                         created_at=datetime.now() - timedelta(days=3)),
            # 从3M采购劳保用品
            PurchaseOrder(order_no='PO20260502003', supplier_id=5, product_id=14, quantity=100,
                         unit_price=35.00, total_amount=3500.00,
                         delivery_date=datetime.now().date() + timedelta(days=4),
                         payment_method='转账', remark='防护用品采购', status='approved',
                         created_at=datetime.now() - timedelta(days=2)),
            # 从罗技采购鼠标
            PurchaseOrder(order_no='PO20260503001', supplier_id=6, product_id=3, quantity=50,
                         unit_price=120.00, total_amount=6000.00,
                         delivery_date=datetime.now().date() + timedelta(days=6),
                         payment_method='转账', remark='鼠标采购', status='pending',
                         created_at=datetime.now()),
            # 从博世采购电钻
            PurchaseOrder(order_no='PO20260503002', supplier_id=7, product_id=12, quantity=15,
                         unit_price=380.00, total_amount=5700.00,
                         delivery_date=datetime.now().date() + timedelta(days=7),
                         payment_method='转账', remark='五金工具采购', status='pending',
                         created_at=datetime.now()),
        ]
        db.session.add_all(purchase_orders)
        db.session.commit()
        print(f"    [OK] 采购订单: 共创建 {len(purchase_orders)} 条")

        # 12. 创建销售订单（关联客户和商品）
        print("\n[12/15] 创建销售订单数据...")
        sales_orders = [
            # 卖给北京华联超市笔记本
            SalesOrder(order_no='SO20260501001', customer_id=1, product_id=1, quantity=5,
                       unit_price=5299.00, total_amount=26495.00,
                       delivery_date=datetime.now().date() + timedelta(days=3),
                       payment_method='转账', remark='门店采购', status='approved',
                       created_at=datetime.now() - timedelta(days=4)),
            # 卖给苏宁显示器
            SalesOrder(order_no='SO20260501002', customer_id=2, product_id=2, quantity=15,
                       unit_price=2499.00, total_amount=37485.00,
                       delivery_date=datetime.now().date() + timedelta(days=5),
                       payment_method='月结', remark='门店扩张采购', status='approved',
                       created_at=datetime.now() - timedelta(days=3)),
            # 卖给国美路由器
            SalesOrder(order_no='SO20260502001', customer_id=3, product_id=4, quantity=20,
                       unit_price=329.00, total_amount=6580.00,
                       delivery_date=datetime.now().date() + timedelta(days=4),
                       payment_method='转账', remark='门店促销备货', status='pending',
                       created_at=datetime.now() - timedelta(days=2)),
            # 卖给顺丰办公用品
            SalesOrder(order_no='SO20260502002', customer_id=4, product_id=7, quantity=100,
                       unit_price=12.00, total_amount=1200.00,
                       delivery_date=datetime.now().date() + timedelta(days=2),
                       payment_method='转账', remark='办公用品采购', status='approved',
                       created_at=datetime.now() - timedelta(days=1)),
            # 卖给阿里巴巴复印纸
            SalesOrder(order_no='SO20260503001', customer_id=5, product_id=6, quantity=150,
                       unit_price=22.00, total_amount=3300.00,
                       delivery_date=datetime.now().date() + timedelta(days=3),
                       payment_method='月结', remark='办公用品集采', status='pending',
                       created_at=datetime.now()),
            # 卖给京东物流包装材料
            SalesOrder(order_no='SO20260503002', customer_id=8, product_id=17, quantity=500,
                       unit_price=5.00, total_amount=2500.00,
                       delivery_date=datetime.now().date() + timedelta(days=2),
                       payment_method='转账', remark='包装材料采购', status='approved',
                       created_at=datetime.now()),
            # 卖给伊藤洋华堂劳保用品
            SalesOrder(order_no='SO20260503003', customer_id=6, product_id=14, quantity=80,
                       unit_price=58.00, total_amount=4640.00,
                       delivery_date=datetime.now().date() + timedelta(days=3),
                       payment_method='转账', remark='劳保用品采购', status='approved',
                       created_at=datetime.now()),
        ]
        db.session.add_all(sales_orders)
        db.session.commit()
        print(f"    [OK] 销售订单: 共创建 {len(sales_orders)} 条")

        # 13. 创建采购验收记录
        print("\n[13/15] 创建采购验收记录...")
        receipts = [
            PurchaseReceipt(purchase_order_id=1, quantity=10, status='approved', remark='验收合格',
                           warehouse_id=1, receiver_id=4, created_at=datetime.now() - timedelta(days=3)),
            PurchaseReceipt(purchase_order_id=2, quantity=15, status='approved', remark='验收合格',
                           warehouse_id=1, receiver_id=4, created_at=datetime.now() - timedelta(days=2)),
            PurchaseReceipt(purchase_order_id=4, quantity=200, status='pending', remark='待验收',
                           warehouse_id=1, receiver_id=4, created_at=datetime.now() - timedelta(days=1)),
        ]
        db.session.add_all(receipts)
        db.session.commit()
        print(f"    [OK] 采购验收: 共创建 {len(receipts)} 条")

        # 14. 创建销售发货记录
        print("\n[14/15] 创建销售发货记录...")
        deliveries = [
            SalesDelivery(sales_order_id=1, quantity=5, warehouse_id=1, shipper_id=4,
                         logistics_no='SF1234567890', logistics_company='顺丰速运',
                         remark='已发货', created_at=datetime.now() - timedelta(days=2)),
            SalesDelivery(sales_order_id=2, quantity=10, warehouse_id=1, shipper_id=4,
                         logistics_no='JD9876543210', logistics_company='京东物流',
                         remark='已发货', created_at=datetime.now() - timedelta(days=1)),
        ]
        db.session.add_all(deliveries)
        db.session.commit()
        print(f"    [OK] 销售发货: 共创建 {len(deliveries)} 条")

        # 15. 创建库存盘点、调拨、报损报溢记录
        print("\n[15/15] 创建库存盘点、调拨、报损报溢记录...")
        
        # 盘点记录
        checks = [
            InventoryCheck(check_no='CK20260514001', product_id=1, warehouse_id=1,
                          system_quantity=120, actual_quantity=118, diff_quantity=-2, diff_amount=-90.00,
                          checker_id=4, status='approved', remark='盘点发现少2台',
                          created_at=datetime.now() - timedelta(days=3)),
            InventoryCheck(check_no='CK20260515001', product_id=6, warehouse_id=1,
                          system_quantity=280, actual_quantity=285, diff_quantity=5, diff_amount=80.00,
                          checker_id=4, status='approved', remark='盘点发现多5箱',
                          created_at=datetime.now() - timedelta(days=2)),
        ]
        db.session.add_all(checks)
        
        # 调拨记录
        transfers = [
            InventoryTransfer(transfer_no='TF20260514001', product_id=3, from_warehouse_id=1, to_warehouse_id=2,
                             quantity=30, operator_id=4, remark='补充东区分仓库存',
                             created_at=datetime.now() - timedelta(days=4)),
            InventoryTransfer(transfer_no='TF20260515001', product_id=6, from_warehouse_id=1, to_warehouse_id=3,
                             quantity=100, operator_id=4, remark='补充西区分仓办公用纸',
                             created_at=datetime.now() - timedelta(days=2)),
        ]
        db.session.add_all(transfers)
        
        # 报损报溢记录
        loss_gains = [
            InventoryLossGain(product_id=5, warehouse_id=1, type='loss', quantity=5,
                             reason='运输损坏', applicant_id=4, status='approved',
                             created_at=datetime.now() - timedelta(days=5)),
            InventoryLossGain(product_id=17, warehouse_id=1, type='gain', quantity=30,
                             reason='供应商赠送', applicant_id=4, status='pending',
                             created_at=datetime.now() - timedelta(days=1)),
        ]
        db.session.add_all(loss_gains)
        
        db.session.commit()
        print(f"    [OK] 库存盘点: {len(checks)} 条, 调拨: {len(transfers)} 条, 报损报溢: {len(loss_gains)} 条")

        # 打印统计信息
        print("\n" + "=" * 60)
        print("数据库初始化完成!")
        print("=" * 60)
        print("\n数据统计:")
        print(f"  - 角色: 2 个")
        print(f"  - 用户: {len(users)} 个")
        print(f"  - 单位: {len(units)} 个")
        print(f"  - 商品分类: {len(categories)} 个")
        print(f"  - 仓库: {len(warehouses)} 个")
        print(f"  - 商品: {len(products)} 个")
        print(f"  - 供应商: {len(suppliers)} 个")
        print(f"  - 客户: {len(customers)} 个")
        print(f"  - 库存记录: {len(inventory_list)} 条")
        print(f"  - 采购订单: {len(purchase_orders)} 条")
        print(f"  - 销售订单: {len(sales_orders)} 条")
        print(f"  - 采购验收: {len(receipts)} 条")
        print(f"  - 销售发货: {len(deliveries)} 条")
        print("\n默认登录账户:")
        print("  - 用户名: admin, 密码: 123456, 角色: 管理员")
        print("  - 用户名: buyer01, 密码: 123456, 角色: 采购专员")
        print("=" * 60)

if __name__ == '__main__':
    init_full_database()