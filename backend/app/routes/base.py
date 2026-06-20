from flask import Blueprint, request, jsonify
from app import db
from app.models import Unit

base_bp = Blueprint('base', __name__)

@base_bp.route('/units', methods=['GET'])
def get_units():
    units = Unit.query.all()
    
    return jsonify({
        'code': 200,
        'data': [{
            'id': u.id,
            'name': u.name,
            'created_at': u.created_at.strftime('%Y-%m-%d %H:%M:%S')
        } for u in units]
    })

@base_bp.route('/units', methods=['POST'])
def create_unit():
    data = request.get_json()
    
    if Unit.query.filter_by(name=data['name']).first():
        return jsonify({'code': 400, 'message': '单位已存在'}), 400
    
    unit = Unit(name=data['name'])
    
    db.session.add(unit)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '创建成功', 'data': {'id': unit.id}})

@base_bp.route('/units/<int:id>', methods=['PUT'])
def update_unit(id):
    unit = Unit.query.get(id)
    if not unit:
        return jsonify({'code': 404, 'message': '单位不存在'}), 404
    
    data = request.get_json()
    
    if Unit.query.filter(Unit.name == data['name'], Unit.id != id).first():
        return jsonify({'code': 400, 'message': '单位已存在'}), 400
    
    unit.name = data['name']
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '更新成功'})

@base_bp.route('/units/<int:id>', methods=['DELETE'])
def delete_unit(id):
    unit = Unit.query.get(id)
    if not unit:
        return jsonify({'code': 404, 'message': '单位不存在'}), 404
    
    db.session.delete(unit)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '删除成功'})