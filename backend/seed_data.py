from pymongo import MongoClient
from werkzeug.security import generate_password_hash
from datetime import datetime

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client.petzy

# Clear existing data
print("Clearing existing data...")
db.users.delete_many({})
db.pets.delete_many({})
db.bookings.delete_many({})
db.newsletters.delete_many({})
db.contacts.delete_many({})

# Seed Users
print("Seeding users...")
users = [
    {
        'name': 'Admin User',
        'email': 'admin@petzy.com',
        'password': generate_password_hash('12345'),
        'role': 'admin',
        'created_at': datetime.utcnow()
    },
    {
        'name': 'Sneha',
        'email': 'sneha@gmail.com',
        'password': generate_password_hash('password123'),
        'role': 'user',
        'created_at': datetime.utcnow()
    },
    {
        'name': 'Jane Smith',
        'email': 'jane@example.com',
        'password': generate_password_hash('password123'),
        'role': 'user',
        'created_at': datetime.utcnow()
    }
]
db.users.insert_many(users)

# Seed Pets
print("Seeding pets...")
pets = [
    {
        'name': 'Max',
        'species': 'Dog',
        'breed': 'Golden Retriever',
        'age': 3,
        'gender': 'Male',
        'description': 'Friendly and energetic golden retriever looking for a loving home. Great with kids!',
        'image': 'assets/product-1.jpg',
        'status': 'available',
        'created_at': datetime.utcnow()
    },
    {
        'name': 'Luna',
        'species': 'Cat',
        'breed': 'Persian',
        'age': 2,
        'gender': 'Female',
        'description': 'Beautiful Persian cat with a calm temperament. Perfect for apartment living.',
        'image': 'assets/product-2.jpg',
        'status': 'available',
        'created_at': datetime.utcnow()
    },
    {
        'name': 'Charlie',
        'species': 'Dog',
        'breed': 'Beagle',
        'age': 4,
        'gender': 'Male',
        'description': 'Playful beagle who loves outdoor activities. Well-trained and house-broken.',
        'image': 'assets/product-3.jpg',
        'status': 'available',
        'created_at': datetime.utcnow()
    },
    {
        'name': 'Bella',
        'species': 'Cat',
        'breed': 'Siamese',
        'age': 1,
        'gender': 'Female',
        'description': 'Young and curious Siamese kitten. Very affectionate and loves to play.',
        'image': 'assets/client-1.jpg',
        'status': 'available',
        'created_at': datetime.utcnow()
    },
    {
        'name': 'Rocky',
        'species': 'Dog',
        'breed': 'German Shepherd',
        'age': 5,
        'gender': 'Male',
        'description': 'Loyal and protective German Shepherd. Great guard dog and family companion.',
        'image': 'assets/client-2.jpg',
        'status': 'available',
        'created_at': datetime.utcnow()
    },
    {
        'name': 'Mittens',
        'species': 'Cat',
        'breed': 'Tabby',
        'age': 3,
        'gender': 'Female',
        'description': 'Sweet tabby cat who loves cuddles. Independent but affectionate.',
        'image': 'assets/client-3.jpg',
        'status': 'available',
        'created_at': datetime.utcnow()
    }
]
db.pets.insert_many(pets)

# Seed Sample Bookings
print("Seeding bookings...")
admin_user = db.users.find_one({'email': 'admin@petzy.com'})
bookings = [
    {
        'user_id': str(admin_user['_id']),
        'user_name': admin_user['name'],
        'user_email': admin_user['email'],
        'service': 'Grooming Services',
        'date': '2026-03-15',
        'time': '10:00 AM',
        'pet_name': 'Max',
        'notes': 'Full grooming service needed',
        'status': 'pending',
        'created_at': datetime.utcnow()
    }
]
db.bookings.insert_many(bookings)

# Seed Newsletter Subscriptions
print("Seeding newsletter subscriptions...")
newsletters = [
    {
        'email': 'subscriber1@example.com',
        'subscribed_at': datetime.utcnow(),
        'active': True
    },
    {
        'email': 'subscriber2@example.com',
        'subscribed_at': datetime.utcnow(),
        'active': True
    }
]
db.newsletters.insert_many(newsletters)

print("\n✓ Database seeded successfully!")
print("\nTest Credentials:")
print("Admin - Email: admin@petzy.com, Password: 12345")
print("User - Email: sneha@gmail.com, Password: password123")
