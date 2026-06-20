from app import create_app, db
from app.models import User, Role

app = create_app()

with app.app_context():
    if not Role.query.first():
        admin_role = Role(name='管理员', description='系统管理员', permissions='{"purchase": true, "inventory": true, "sales": true, "report": true, "system": true, "base": true}')
        user_role = Role(name='普通用户', description='普通用户', permissions='{"purchase": true, "inventory": true, "sales": true, "report": true}')
        db.session.add(admin_role)
        db.session.add(user_role)
        db.session.commit()
        print('已创建角色数据')

    if not User.query.first():
        admin = User(username='admin', name='系统管理员', role_id=1)
        admin.set_password('123456')
        user = User(username='user', name='普通用户', role_id=2)
        user.set_password('123456')
        db.session.add(admin)
        db.session.add(user)
        db.session.commit()
        print('已创建用户: admin/123456, user/123456')
    else:
        print('用户已存在')
        for u in User.query.all():
            print(f'  - {u.username}: role_id={u.role_id}')

    print('\n数据库状态检查完成！')
