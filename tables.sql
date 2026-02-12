-- Structure des collections MongoDB pour l'API Flask MongoEngine JWT

-- Collection des administrateurs
db.createCollection("admins")

-- Insérer un document admin par défaut
db.admins.insertOne({
    "nom": "Admin Principal",
    "email": "admin@ecole.com",
    "pass": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/RK.s.",
    "role": "admin",
    "created_at": new Date(),
    "updated_at": new Date()
})

-- Collection des étudiants
db.createCollection("students")

-- Insérer des documents étudiants de test
db.students.insertMany([
    {
        "nom": "Dupont",
        "prenom": "Jean",
        "email": "jean.dupont@email.com",
        "filiere": "Informatique",
        "annee": 2023,
        "created_at": new Date(),
        "updated_at": new Date()
    },
    {
        "nom": "Martin",
        "prenom": "Sophie",
        "email": "sophie.martin@email.com",
        "filiere": "Mathématiques",
        "annee": 2022,
        "created_at": new Date(),
        "updated_at": new Date()
    },
    {
        "nom": "Bernard",
        "prenom": "Pierre",
        "email": "pierre.bernard@email.com",
        "filiere": "Physique",
        "annee": 2023,
        "created_at": new Date(),
        "updated_at": new Date()
    },
    {
        "nom": "Durand",
        "prenom": "Marie",
        "email": "marie.durand@email.com",
        "filiere": "Chimie",
        "annee": 2021,
        "created_at": new Date(),
        "updated_at": new Date()
    },
    {
        "nom": "Lefebvre",
        "prenom": "Thomas",
        "email": "thomas.lefebvre@email.com",
        "filiere": "Biologie",
        "annee": 2024,
        "created_at": new Date(),
        "updated_at": new Date()
    }
])

-- Créer des index pour optimiser les performances
db.admins.createIndex({ "email": 1 }, { unique: true })
db.students.createIndex({ "email": 1 })
db.students.createIndex({ "nom": 1 })
db.students.createIndex({ "prenom": 1 })
db.students.createIndex({ "filiere": 1 })
db.students.createIndex({ "annee": 1 })

-- Afficher les données insérées
print("=== Collection Admins ===")
db.admins.find().forEach(function(doc) {
    print(JSON.stringify(doc, null, 2))
})

print("\n=== Collection Students ===")
db.students.find().forEach(function(doc) {
    print(JSON.stringify(doc, null, 2))
})

-- Statistiques
print("\n=== Statistiques ===")
print("Nombre d'admins: " + db.admins.countDocuments())
print("Nombre d'étudiants: " + db.students.countDocuments())
