from flask import request, jsonify
from models.admin_model import Admin, admin_schema, admins_schema
from flask_jwt_extended import create_access_token, jwt_required
import bcrypt

# POST /api/admins/signup
def signup_controller():
    try:
        data = request.get_json()
        hashed = bcrypt.hashpw(data.get('password').encode(), bcrypt.gensalt())
        admin = Admin(
            nom=data.get('nom'),
            email=data.get('email'),
            password_hash=hashed.decode(),
            role='admin'
        )
        admin.save()
        return jsonify({"status":"success","admin":admin_schema.dump(admin)}),201
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}),500

# POST /api/admins/signin
def signin_controller():
    try:
        data = request.get_json()
        admin = Admin.objects(email=data.get('email')).first()
        if not admin or not bcrypt.checkpw(data.get('password').encode(), admin.password_hash.encode()):
            return jsonify({"status":"error","message":"Identifiants invalides"}),401
        access_token = create_access_token(identity=str(admin.id))
        return jsonify({"status":"success","access_token":access_token}),200
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}),500

# GET /api/admins
@jwt_required()
def get_admins_controller():
    try:
        admins = Admin.objects()
        return jsonify({"status":"success","count":len(admins_schema.dump(admins)),"admins":admins_schema.dump(admins)}),200
    except Exception as e:
        return jsonify({"status":"error","message": str(e)}),500

# GET /api/admins/<id>
@jwt_required()
def get_admin_controller(admin_id):
    try:
        admin = Admin.objects(id=admin_id).first()
        if not admin:
            return jsonify({"status":"error","message":"Admin non trouvé"}),404
        return jsonify({"status":"success","admin":admin_schema.dump(admin)}),200
    except Exception as e:
        return jsonify({"status":"error","message": str(e)}),500

# PUT /api/admins/<id>
@jwt_required()
def update_admin_controller(admin_id):
    try:
        data = request.get_json()
        admin = Admin.objects(id=admin_id).first()
        if not admin:
            return jsonify({"status":"error","message":"Admin non trouvé"}),404
        admin.update(
            nom=data.get('nom', admin.nom),
            email=data.get('email', admin.email),
            role=data.get('role', admin.role)
        )
        admin.reload()
        return jsonify({"status":"success","admin":admin_schema.dump(admin)}),200
    except Exception as e:
        return jsonify({"status":"error","message": str(e)}),500

# DELETE /api/admins/<id>
@jwt_required()
def delete_admin_controller(admin_id):
    try:
        admin = Admin.objects(id=admin_id).first()
        if not admin:
            return jsonify({"status":"error","message":"Admin non trouvé"}),404
        admin.delete()
        return jsonify({"status":"success","message":"Admin supprimé"}),200
    except Exception as e:
        return jsonify({"status":"error","message": str(e)}),500
