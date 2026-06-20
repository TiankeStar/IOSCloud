from flask import Blueprint, request, jsonify
from app import db
from app.models import Role, OperationLog
import json

system_bp = Blueprint('system', __name__)

@system_bp.route('/roles', methods=['GET'])
def get_roles():
    roles = Role.query.all()
    
    return jsonify({
        'code': 200,
        'data': [{
            'id': r.id,
            'name': r.name,
            'description': r.description,
            'permissions': json.loads(r.permissions) if r.permissions else {},
            'created_at': r.created_at.strftime('%Y-%m-%d %H:%M:%S')
        } for r in roles]
    })

@system_bp.route('/roles', methods=['POST'])
def create_role():
    data = request.get_json()
    
    if Role.query.filter_by(name=data['name']).first():
        return jsonify({'code': 400, 'message': '角色已存在'}), 400
    
    role = Role(
        name=data['name'],
        description=data.get('description'),
        permissions=json.dumps(data.get('permissions', {}))
    )
    
    db.session.add(role)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': role.id}})

@system_bp.route('/roles/<int:id>', methods=['PUT'])
def update_role(id):
    role = Role.query.get(id)
    if not role:
        return jsonify({'code': 404, 'message': '角色不存在'}), 404
    
    data = request.get_json()
    
    if Role.query.filter(Role.name == data['name'], Role.id != id).first():
        return jsonify({'code': 400, 'message': '角色已存在'}), 400
    
    if 'name' in data:
        role.name = data['name']
    if 'description' in data:
        role.description = data['description']
    if 'permissions' in data:
        role.permissions = json.dumps(data['permissions'])
    
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '更新成功'})

@system_bp.route('/roles/<int:id>', methods=['DELETE'])
def delete_role(id):
    role = Role.query.get(id)
    if not role:
        return jsonify({'code': 404, 'message': '角色不存在'}), 404
    
    db.session.delete(role)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '删除成功'})

@system_bp.route('/logs', methods=['GET'])
def get_logs():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    user_id = request.args.get('user_id')
    
    query = OperationLog.query
    
    if user_id:
        query = query.filter_by(user_id=user_id)
    
    logs = query.order_by(OperationLog.created_at.desc()).paginate(page=page, per_page=size)
    
    return jsonify({
        'code': 200,
        'data': {
            'list': [{
                'id': l.id,
                'user_id': l.user_id,
                'user_name': l.user.name if l.user else '',
                'operation': l.operation,
                'module': l.module,
                'result': l.result,
                'remark': l.remark,
                'created_at': l.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for l in logs.items],
            'total': logs.total
        }
    })