from mongoengine import connect
import os
from dotenv import load_dotenv

load_dotenv()

def connect_db():
    try:
        connect(host=os.getenv('MONGO_URI'))
        print("Connexion à MongoDB réussie !")
    except Exception as e:
        print(f"Échec de connexion à MongoDB : {e}")
