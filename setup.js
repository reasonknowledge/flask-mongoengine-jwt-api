const fs = require('fs');
const path = require('path');

const projectRoot = process.cwd();

// Structure des dossiers
const folders = [
    'config',
    'controllers',
    'models',
    'routes',
];

// Fichiers et leur contenu
const files = [
    {
        file: '.env',
        content: `MONGO_URI=mongodb://localhost:27017/flaskmongo
SECRET_KEY=super_secret_app_key_123
JWT_SECRET_KEY=super_secret_jwt_key_456
FRONTEND_URL=http://localhost:5173
PORT=3000
`
    },
    {
        file: 'app.py',
        content: `from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
from datetime import timedelta
from config.db import connect_db
from models.student_model import configure_ma as configure_ma_student
from models.admin_model import configure_ma as configure_ma_admin
from routes.admin_routes import admin_bp
from routes.student_routes import student_bp
import os

load_dotenv()
app = Flask(__name__)

# JWT
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)
jwt = JWTManager(app)

# CORS
CORS(app, resources={r"/api/*": {"origins": os.getenv('FRONTEND_URL', '*'), "supports_credentials": True}})

# Connect MongoDB
connect_db()

# Init Marshmallow
configure_ma_student(app)
configure_ma_admin(app)

# Blueprints
app.register_blueprint(admin_bp, url_prefix='/api/admins')
app.register_blueprint(student_bp, url_prefix='/api/students')

@app.route('/')
def index():
    return jsonify({"message": "Bienvenue sur l'API MongoEngine (Admins & Students) !"})

@app.route('/api/admins/logout', methods=['POST'])
def logout():
    return jsonify({"message": "Déconnexion réussie côté client, supprimez le token JWT"}), 200

@app.errorhandler(Exception)
def handle_error(error):
    return jsonify({"message": "Quelque chose s'est mal passé !", "error": str(error)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 3000)), debug=True)
`
    },
    {
        file: 'config/db.py',
        content: `from mongoengine import connect
import os
from dotenv import load_dotenv

load_dotenv()

def connect_db():
    try:
        connect(host=os.getenv('MONGO_URI'))
        print("Connexion à MongoDB réussie !")
    except Exception as e:
        print(f"Échec de connexion à MongoDB : {e}")
`
    },
    {
        file: 'models/student_model.py',
        content: `from mongoengine import Document, StringField, EmailField, DateField
from flask_marshmallow import Marshmallow
from datetime import datetime

ma = Marshmallow()

def configure_ma(app):
    ma.init_app(app)

class Student(Document):
    nom = StringField(required=True, max_length=50)
    prenom = StringField(required=True, max_length=50)
    filiere = StringField(max_length=100)
    email = EmailField(required=True, unique=True)
    annee = DateField()
    created_at = DateField(default=datetime.utcnow)
    updated_at = DateField(default=datetime.utcnow)

class StudentSchema(ma.Schema):
    class Meta:
        fields = ("id","nom","prenom","filiere","email","annee","created_at","updated_at")

student_schema = StudentSchema()
students_schema = StudentSchema(many=True)
`
    },
    {
        file: 'models/admin_model.py',
        content: `from mongoengine import Document, StringField, EmailField
from flask_marshmallow import Marshmallow
from datetime import datetime

ma = Marshmallow()

def configure_ma(app):
    ma.init_app(app)

class Admin(Document):
    nom = StringField(required=True, max_length=50)
    email = EmailField(required=True, unique=True)
    password_hash = StringField(required=True)
    role = StringField(required=True, max_length=10)
    created_at = DateField(default=datetime.utcnow)
    updated_at = DateField(default=datetime.utcnow)

class AdminSchema(ma.Schema):
    class Meta:
        fields = ("id","nom","email","role","created_at","updated_at")

admin_schema = AdminSchema()
admins_schema = AdminSchema(many=True)
`
    },
    {
        file: 'controllers/student_controller.py',
        content: `from flask import request, jsonify
from models.student_model import Student, student_schema, students_schema
from datetime import datetime

def get_students_controller():
    try:
        students = Student.objects()
        return jsonify({"status":"success","count":len(students_schema.dump(students)),"students":students_schema.dump(students)}),200
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}),500

def create_student_controller():
    try:
        data = request.get_json()
        student = Student(
            nom=data.get('nom'),
            prenom=data.get('prenom'),
            filiere=data.get('filiere'),
            email=data.get('email'),
            annee=datetime.strptime(data.get('annee'), "%Y-%m-%d")
        )
        student.save()
        return jsonify({"status":"success","student":student_schema.dump(student)}),201
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}),500
`
    },
    {
        file: 'controllers/admin_controller.py',
        content: `from flask import request, jsonify
from models.admin_model import Admin, admin_schema
from flask_jwt_extended import create_access_token
import bcrypt

def signup_controller():
    try:
        data = request.get_json()
        hashed = bcrypt.hashpw(data.get('password').encode(), bcrypt.gensalt())
        admin = Admin(nom=data.get('nom'), email=data.get('email'), password_hash=hashed.decode(), role='admin')
        admin.save()
        return jsonify({"status":"success","admin":admin_schema.dump(admin)}),201
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}),500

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
`
    },
    {
        file: 'routes/student_routes.py',
        content: `from flask import Blueprint
from controllers.student_controller import get_students_controller, create_student_controller
from flask_jwt_extended import jwt_required

student_bp = Blueprint('student', __name__)

student_bp.route('/', methods=['GET'])(jwt_required()(get_students_controller))
student_bp.route('/', methods=['POST'])(jwt_required()(create_student_controller))
`
    },
    {
        file: 'routes/admin_routes.py',
        content: `from flask import Blueprint
from controllers.admin_controller import signup_controller, signin_controller
from flask_jwt_extended import jwt_required

admin_bp = Blueprint('admin', __name__)

admin_bp.route('/signup', methods=['POST'])(signup_controller)
admin_bp.route('/signin', methods=['POST'])(signin_controller)
`
    },
];

// Créer les dossiers
folders.forEach(folder => {
    const folderPath = path.join(projectRoot, folder);
    if (!fs.existsSync(folderPath)) fs.mkdirSync(folderPath, { recursive: true });
});

// Créer les fichiers
files.forEach(f => {
    const filePath = path.join(projectRoot, f.file);
    fs.writeFileSync(filePath, f.content, { encoding: 'utf8' });
});

console.log("Structure du projet Flask + MongoEngine créée avec succès !");
