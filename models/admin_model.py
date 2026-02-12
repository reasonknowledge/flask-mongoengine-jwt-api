from mongoengine import Document, StringField, EmailField, DateTimeField
from marshmallow import Schema, fields
from datetime import datetime

class Admin(Document):
    nom = StringField(required=True, max_length=50)
    email = EmailField(required=True, unique=True)
    password_hash = StringField(required=True)
    role = StringField(required=True, max_length=10)
    created_at = DateTimeField(default=datetime.utcnow)
    updated_at = DateTimeField(default=datetime.utcnow)

class AdminSchema(Schema):
    id = fields.String()
    nom = fields.String()
    email = fields.Email()
    role = fields.String()
    created_at = fields.DateTime()
    updated_at = fields.DateTime()

admin_schema = AdminSchema()
admins_schema = AdminSchema(many=True)
