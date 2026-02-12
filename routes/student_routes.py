from flask import Blueprint
from controllers.student_controller import get_students_controller, create_student_controller
from flask_jwt_extended import jwt_required

student_bp = Blueprint('student', __name__)

student_bp.route('/', methods=['GET'])(jwt_required()(get_students_controller))
student_bp.route('/', methods=['POST'])(jwt_required()(create_student_controller))
