from flask import request, jsonify
from models.student_model import Student, student_schema, students_schema
from datetime import datetime
from mongoengine.errors import DoesNotExist, ValidationError

# Récupérer tous les étudiants
def get_students_controller():
    try:
        students = Student.objects()
        return jsonify({"status":"success","count":len(students_schema.dump(students)),"students":students_schema.dump(students)}), 200
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}), 500

# Récupérer un étudiant par ID
def get_student_controller(student_id):
    try:
        student = Student.objects.get(id=student_id)
        return jsonify({"status":"success","student":student_schema.dump(student)}), 200
    except DoesNotExist:
        return jsonify({"status":"error","message":"Étudiant non trouvé"}), 404
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}), 500

# Ajouter un nouvel étudiant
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
        return jsonify({"status":"success","student":student_schema.dump(student)}), 201
    except ValidationError as ve:
        return jsonify({"status":"error","message":str(ve)}), 400
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}), 500

# Mettre à jour un étudiant existant
def update_student_controller(student_id):
    try:
        data = request.get_json()
        student = Student.objects.get(id=student_id)
        student.nom = data.get('nom', student.nom)
        student.prenom = data.get('prenom', student.prenom)
        student.filiere = data.get('filiere', student.filiere)
        student.email = data.get('email', student.email)
        if data.get('annee'):
            student.annee = datetime.strptime(data.get('annee'), "%Y-%m-%d")
        student.updated_at = datetime.utcnow()
        student.save()
        return jsonify({"status":"success","student":student_schema.dump(student)}), 200
    except DoesNotExist:
        return jsonify({"status":"error","message":"Étudiant non trouvé"}), 404
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}), 500

# Supprimer un étudiant
def delete_student_controller(student_id):
    try:
        student = Student.objects.get(id=student_id)
        student.delete()
        return jsonify({"status":"success","message":"Étudiant supprimé avec succès"}), 200
    except DoesNotExist:
        return jsonify({"status":"error","message":"Étudiant non trouvé"}), 404
    except Exception as e:
        return jsonify({"status":"error","message":str(e)}), 500
