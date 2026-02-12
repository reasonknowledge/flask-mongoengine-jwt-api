from mongoengine import Document, StringField, EmailField, DateField, DateTimeField
from marshmallow_mongoengine import ModelSchema
from datetime import datetime

class Student(Document):  # <-- singulier
    nom = StringField(required=True, max_length=50)
    prenom = StringField(required=True, max_length=50)
    filiere = StringField(required=True, max_length=100)
    email = EmailField(required=True, unique=True)
    annee = DateField(required=True)
    created_at = DateTimeField(default=datetime.utcnow)
    updated_at = DateTimeField(default=datetime.utcnow)

class StudentSchema(ModelSchema):
    class Meta:
        model = Student
        fields = ('id', 'nom', 'prenom', 'filiere', 'email', 'annee', 'created_at', 'updated_at')

student_schema = StudentSchema()
students_schema = StudentSchema(many=True)
