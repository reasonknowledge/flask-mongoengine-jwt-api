from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
from datetime import timedelta
from config.db import connect_db
from routes.admin_routes import admin_bp
from routes.student_routes import student_bp
import os

load_dotenv()
app = Flask(__name__)

app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)
jwt = JWTManager(app)

CORS(app, resources={r"/api/*": {"origins": os.getenv('FRONTEND_URL', '*'), "supports_credentials": True}})

connect_db()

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
