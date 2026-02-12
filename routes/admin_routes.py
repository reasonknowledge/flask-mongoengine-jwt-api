from flask import Blueprint
from controllers.admin_controller import signup_controller, signin_controller
from flask_jwt_extended import jwt_required

admin_bp = Blueprint('admin', __name__)

admin_bp.route('/signup', methods=['POST'])(signup_controller)
admin_bp.route('/signin', methods=['POST'])(signin_controller)
