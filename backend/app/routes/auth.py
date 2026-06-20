from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Role
from datetime import datetime

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'code': 400, 'message': '用户名或密码不能为空'}), 400

    user = User.query.filter_by(username=username).first()

    if not user or not user.check_password(password):
        return jsonify({'code': 401, 'message': '用户名或密码错误'}), 401

    if not user.status:
        return jsonify({'code': 401, 'message': '用户已被禁用'}), 401

    return jsonify({
        'code': 200,
        'message': '登录成功',
        'data': {
            'id': user.id,
            'username': user.username,
            'name': user.name,
            'role_id': user.role_id,
            'department': user.department
        }
    })

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    username = data.get('username')
    password = data.get('password')
    name = data.get('name')
    phone = data.get('phone')
    department = data.get('department')

    if not username or not password:
        return jsonify({'code': 400, 'message': '用户名和密码不能为空'}), 400

    if len(username) < 3 or len(username) > 20:
        return jsonify({'code': 400, 'message': '用户名长度为3-20个字符'}), 400

    if len(password) < 6 or len(password) > 20:
        return jsonify({'code': 400, 'message': '密码长度为6-20个字符'}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({'code': 400, 'message': '用户名已存在'}), 400

    default_role = Role.query.first()
    if not default_role:
        default_role = Role(
            name='普通用户',
            description='系统普通用户',
            permissions='{"purchase": true, "inventory": true, "sales": true, "report": true}'
        )
        db.session.add(default_role)
        db.session.commit()
        print('已创建默认角色')

    user = User(
        username=username,
        name=name or username,
        phone=phone,
        department=department,
        role_id=default_role.id,
        status=True
    )
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    return jsonify({
        'code': 200,
        'message': '注册成功',
        'data': {
            'id': user.id,
            'username': user.username,
            'name': user.name
        }
    })

@auth_bp.route('/users', methods=['GET'])
def get_users():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    username = request.args.get('username')
    name = request.args.get('name')

    query = User.query

    if username:
        query = query.filter(User.username.like(f'%{username}%'))
    if name:
        query = query.filter(User.name.like(f'%{name}%'))

    users = query.paginate(page=page, per_page=size)

    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': u.id,
                'username': u.username,
                'name': u.name,
                'phone': u.phone,
                'department': u.department,
                'role_id': u.role_id,
                'status': u.status,
                'created_at': u.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for u in users.items],
            'total': users.total
        }
    })

@auth_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    if User.query.filter_by(username=data['username']).first():
        return jsonify({'code': 400, 'message': '用户名已存在'}), 400

    user = User(
        username=data['username'],
        name=data.get('name'),
        phone=data.get('phone'),
        department=data.get('department'),
        role_id=data.get('role_id', 1),
        status=data.get('status', True)
    )
    user.set_password(data['password'])

    db.session.add(user)
    db.session.commit()

    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': user.id}})

@auth_bp.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    user = User.query.get(id)
    if not user:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404

    data = request.get_json()

    if 'username' in data and data['username'] != user.username:
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'code': 400, 'message': '用户名已存在'}), 400
        user.username = data['username']

    if 'name' in data:
        user.name = data['name']
    if 'phone' in data:
        user.phone = data['phone']
    if 'department' in data:
        user.department = data['department']
    if 'role_id' in data:
        user.role_id = data['role_id']
    if 'status' in data:
        user.status = data['status']
    if 'password' in data:
        user.set_password(data['password'])

    db.session.commit()

    return jsonify({'code': 200, 'message': '更新成功'})

@auth_bp.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    user = User.query.get(id)
    if not user:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404

    db.session.delete(user)
    db.session.commit()

    return jsonify({'code': 200, 'message': '删除成功'})