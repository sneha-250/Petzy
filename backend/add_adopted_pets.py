from pymongo import MongoClient
from datetime import datetime

client = MongoClient('mongodb://localhost:27017/')
db = client.petzy

adopted_pets = [
    {
        'name': 'Cheeto',
        'species': 'Cat',
        'breed': 'Orange Tabby',
        'age': 2,
        'gender': 'Male',
        'description': 'Cheeto found his forever home and is living his best life!',
        'image': 'assets/Cheeto.jpg',
        'status': 'adopted',
        'created_at': datetime.utcnow(),
        'created_by': 'admin'
    },
    {
        'name': 'Teddy',
        'species': 'Dog',
        'breed': 'Shih Tzu',
        'age': 3,
        'gender': 'Male',
        'description': 'Teddy found a loving family and is now living happily ever after!',
        'image': 'assets/Teddy.jpg',
        'status': 'adopted',
        'created_at': datetime.utcnow(),
        'created_by': 'admin'
    }
]

for pet in adopted_pets:
    db.pets.insert_one(pet)
    print(f"✓ Added {pet['name']} as adopted")

print("\nDone! Refresh the adopt page to see them in the adopted section.")
