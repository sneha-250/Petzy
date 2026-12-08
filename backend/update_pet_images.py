from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client.petzy

# Update each pet with their image path
updates = [
    ('Max',     'assets/max.jpg'),
    ('Luna',    'assets/luna.jpg'),
    ('Charlie', 'assets/charlie.jpg'),
    ('Bella',   'assets/bella.jpg'),
    ('Rocky',   'assets/rocky.jpg'),
    ('Mittens', 'assets/mittens.jpg'),
]

for name, image_path in updates:
    result = db.pets.update_one({'name': name}, {'$set': {'image': image_path}})
    if result.matched_count:
        print(f"✓ Updated {name} → {image_path}")
    else:
        print(f"✗ Pet '{name}' not found in database")

print("\nDone! Restart your server and refresh the adopt page.")
