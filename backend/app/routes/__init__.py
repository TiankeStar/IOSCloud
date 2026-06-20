def init_routes(app):
    from app.routes.auth import auth_bp
    from app.routes.purchase import purchase_bp
    from app.routes.inventory import inventory_bp
    from app.routes.sales import sales_bp
    from app.routes.report import report_bp
    from app.routes.base import base_bp
    from app.routes.system import system_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(purchase_bp, url_prefix='/api/purchase')
    app.register_blueprint(inventory_bp, url_prefix='/api/inventory')
    app.register_blueprint(sales_bp, url_prefix='/api/sales')
    app.register_blueprint(report_bp, url_prefix='/api/report')
    app.register_blueprint(base_bp, url_prefix='/api/base')
    app.register_blueprint(system_bp, url_prefix='/api/system')