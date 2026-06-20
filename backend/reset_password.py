from app import create_app, db
from app.models import User, Role

app = create_app()

with app.app_context():
    admin = User.query.filter_by(username='admin').first()
    if admin:
        admin.set_password('123456')
        admin.name = '系统管理员'
        admin.role_id = 1
        admin.status = True
        db.session.commit()
        print(f'已重置 admin 密码为: 123456')
        print(f'  - username: {admin.username}')
        print(f'  - name: {admin.name}')
        print(f'  - role_id: {admin.role_id}')
        print(f'  - status: {admin.status}')
    else:
        print('admin 用户不存在')

    user = User.query.filter_by(username='user').first()
    if not user:
        user = User(username='user', name='普通用户', role_id=2)
        user.set_password('123456')
        db.session.add(user)
        db.session.commit()
        print(f'已创建 user 用户: 123456')
    else:
        user.set_password('123456')
        user.status = True
        db.session.commit()
        print(f'已重置 user 密码为: 123456')

    print('\n密码重置完成！')
