from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from pymongo import MongoClient
from bson import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import jwt
import base64
import os
from functools import wraps

app = Flask(__name__, static_folder='..', static_url_path='')
CORS(app, resources={
    r"/api/*": {
        "origins": ["*"],
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"],
        "supports_credentials": True
    }
})

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'petzy-secret-key-change-in-production')
app.config['MONGO_URI'] = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/petzy')

# MongoDB Connection
try:
    client = MongoClient(app.config['MONGO_URI'])
    db = client.petzy
    # Test the connection
    client.server_info()
    print("✓ Connected to MongoDB")
except Exception as e:
    print(f"✗ MongoDB connection failed: {e}")
    db = None
    client = None

# Collections
users = db.users if db is not None else None
pets = db.pets if db is not None else None
bookings = db.bookings if db is not None else None
newsletters = db.newsletters if db is not None else None
contacts = db.contacts if db is not None else None

# JWT Token Decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            if token.startswith('Bearer '):
                token = token[7:]
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
            current_user = users.find_one({'_id': ObjectId(data['user_id'])})
            if not current_user:
                return jsonify({'message': 'User not found'}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Invalid token'}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated

# Helper function to serialize MongoDB documents
def serialize_doc(doc):
    if doc is None:
        return None
    doc['_id'] = str(doc['_id'])
    return doc

@app.route("/")
def home():
    return jsonify({
        'message': 'Petzy Backend API',
        'version': '1.0',
        'status': 'running'
    })

# Serve frontend files
@app.route('/login')
def login_page():
    return send_from_directory('..', 'login.html')

@app.route('/login.html')
def login_page_html():
    return send_from_directory('..', 'login.html')

@app.route('/profile')
def profile_page():
    return send_from_directory('..', 'profile.html')

@app.route('/profile.html')
def profile_page_html():
    return send_from_directory('..', 'profile.html')

@app.route('/pets')
def pets_page():
    return send_from_directory('..', 'pets.html')

@app.route('/pets.html')
def pets_page_html():
    return send_from_directory('..', 'pets.html')

@app.route('/index.html')
def index_page():
    return send_from_directory('..', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('..', path)

# ==================== AUTH ROUTES ====================

@app.route("/api/auth/register", methods=['POST'])
def register():
    data = request.get_json()
    
    # Validation
    required_fields = ['email', 'password', 'name']
    if not all(field in data for field in required_fields):
        return jsonify({'message': 'Missing required fields'}), 400
    
    # Check if user exists
    if users.find_one({'email': data['email']}):
        return jsonify({'message': 'Email already registered'}), 409
    
    # Create user
    user = {
        'name': data['name'],
        'email': data['email'],
        'password': generate_password_hash(data['password']),
        'role': data.get('role', 'user'),
        'created_at': datetime.utcnow()
    }
    
    result = users.insert_one(user)
    
    # Generate token
    token = jwt.encode({
        'user_id': str(result.inserted_id),
        'exp': datetime.utcnow() + timedelta(days=7)
    }, app.config['SECRET_KEY'], algorithm="HS256")
    
    return jsonify({
        'message': 'Registration successful',
        'token': token,
        'user': {
            'id': str(result.inserted_id),
            'name': user['name'],
            'email': user['email'],
            'role': user['role']
        }
    }), 201

@app.route("/api/auth/forgot-password", methods=['POST'])
def forgot_password():
    data = request.get_json()
    if not data.get('email'):
        return jsonify({'message': 'Email is required'}), 400

    user = users.find_one({'email': data['email']})
    if not user:
        return jsonify({'message': 'No account found with that email'}), 404

    # Generate a reset token (valid for 1 hour)
    reset_token = jwt.encode({
        'user_id': str(user['_id']),
        'purpose': 'password_reset',
        'exp': datetime.utcnow() + timedelta(hours=1)
    }, app.config['SECRET_KEY'], algorithm="HS256")

    # Store token in db
    users.update_one({'_id': user['_id']}, {'$set': {'reset_token': reset_token}})

    return jsonify({
        'message': 'Password reset token generated',
        'reset_token': reset_token  # In production this would be emailed
    }), 200

@app.route("/api/auth/reset-password", methods=['POST'])
def reset_password():
    data = request.get_json()
    if not data.get('token') or not data.get('new_password'):
        return jsonify({'message': 'Token and new password are required'}), 400

    try:
        decoded = jwt.decode(data['token'], app.config['SECRET_KEY'], algorithms=["HS256"])
        if decoded.get('purpose') != 'password_reset':
            return jsonify({'message': 'Invalid token'}), 400

        user = users.find_one({'_id': ObjectId(decoded['user_id']), 'reset_token': data['token']})
        if not user:
            return jsonify({'message': 'Invalid or already used token'}), 400

        users.update_one(
            {'_id': ObjectId(decoded['user_id'])},
            {'$set': {'password': generate_password_hash(data['new_password'])},
             '$unset': {'reset_token': ''}}
        )
        return jsonify({'message': 'Password reset successful'}), 200

    except jwt.ExpiredSignatureError:
        return jsonify({'message': 'Reset token has expired'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'message': 'Invalid token'}), 401

@app.route("/api/auth/login", methods=['POST'])
def login():
    data = request.get_json()
    
    if not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Email and password required'}), 400
    
    user = users.find_one({'email': data['email']})
    
    if not user or not check_password_hash(user['password'], data['password']):
        return jsonify({'message': 'Invalid email or password'}), 401
    
    # Generate token
    token = jwt.encode({
        'user_id': str(user['_id']),
        'exp': datetime.utcnow() + timedelta(days=7)
    }, app.config['SECRET_KEY'], algorithm="HS256")
    
    return jsonify({
        'message': 'Login successful',
        'token': token,
        'user': {
            'id': str(user['_id']),
            'name': user['name'],
            'email': user['email'],
            'role': user.get('role', 'user')
        }
    }), 200

# ==================== PET ROUTES ====================

@app.route("/api/pets", methods=['GET'])
def get_pets():
    try:
        pet_list = list(pets.find())
        return jsonify([serialize_doc(pet) for pet in pet_list]), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/pets/<pet_id>", methods=['GET'])
def get_pet(pet_id):
    try:
        pet = pets.find_one({'_id': ObjectId(pet_id)})
        if not pet:
            return jsonify({'message': 'Pet not found'}), 404
        return jsonify(serialize_doc(pet)), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/pets", methods=['POST'])
@token_required
def create_pet(current_user):
    data = request.get_json()
    
    required_fields = ['name', 'species', 'breed', 'age']
    if not all(field in data for field in required_fields):
        return jsonify({'message': 'Missing required fields'}), 400
    
    # Handle base64 image - limit to 5MB
    image_data = data.get('image', '')
    if image_data and len(image_data) > 5 * 1024 * 1024:
        return jsonify({'message': 'Image too large. Max size is 5MB'}), 400

    pet = {
        'name': data['name'],
        'species': data['species'],
        'breed': data['breed'],
        'age': data['age'],
        'gender': data.get('gender', 'Unknown'),
        'description': data.get('description', ''),
        'location': data.get('location', 'Bangalore, India'),
        'image': image_data,
        'images': data.get('images', [image_data] if image_data else []),
        'status': data.get('status', 'available'),
        'created_at': datetime.utcnow(),
        'created_by': str(current_user['_id']),
        'owner_name': current_user['name']
    }
    
    result = pets.insert_one(pet)
    pet['_id'] = str(result.inserted_id)
    pet.pop('image', None)  # Don't return full image in response
    
    return jsonify({'message': 'Pet added successfully', 'pet': pet}), 201

@app.route("/api/pets/<pet_id>", methods=['PUT'])
@token_required
def update_pet(current_user, pet_id):
    data = request.get_json()

    try:
        # Validate images size if provided
        images = data.get('images', [])
        if images and len(str(images)) > 15 * 1024 * 1024:
            return jsonify({'message': 'Images too large'}), 400

        query = {'_id': ObjectId(pet_id)}
        if current_user.get('role') != 'admin':
            query['created_by'] = str(current_user['_id'])

        result = pets.update_one(
            query,
            {'$set': {**data, 'updated_at': datetime.utcnow()}}
        )

        if result.matched_count == 0:
            return jsonify({'message': 'Pet not found or unauthorized'}), 404

        return jsonify({'message': 'Pet updated successfully'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/pets/<pet_id>", methods=['DELETE'])
@token_required
def delete_pet(current_user, pet_id):
    try:
        # Allow users to delete only their own pets, admins can delete any
        query = {'_id': ObjectId(pet_id)}
        if current_user.get('role') != 'admin':
            query['created_by'] = str(current_user['_id'])

        result = pets.delete_one(query)
        
        if result.deleted_count == 0:
            return jsonify({'message': 'Pet not found or unauthorized'}), 404
        
        return jsonify({'message': 'Pet deleted successfully'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/pets/user/mine", methods=['GET'])
@token_required
def get_my_pets(current_user):
    try:
        my_pets = list(pets.find({'created_by': str(current_user['_id'])}))
        return jsonify([serialize_doc(pet) for pet in my_pets]), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

# ==================== BOOKING ROUTES ====================

@app.route("/api/bookings", methods=['POST'])
@token_required
def create_booking(current_user):
    data = request.get_json()
    
    required_fields = ['service', 'date', 'time']
    if not all(field in data for field in required_fields):
        return jsonify({'message': 'Missing required fields'}), 400
    
    booking = {
        'user_id': str(current_user['_id']),
        'user_name': current_user['name'],
        'user_email': current_user['email'],
        'service': data['service'],
        'date': data['date'],
        'time': data['time'],
        'pet_name': data.get('pet_name', ''),
        'pet_type': data.get('pet_type', ''),
        'notes': data.get('notes', ''),
        'status': 'pending',
        'created_at': datetime.utcnow()
    }
    
    result = bookings.insert_one(booking)
    booking['_id'] = str(result.inserted_id)
    
    return jsonify({'message': 'Booking created successfully', 'booking': booking}), 201

@app.route("/api/bookings", methods=['GET'])
@token_required
def get_bookings(current_user):
    try:
        user_bookings = list(bookings.find({'user_id': str(current_user['_id'])}))
        return jsonify([serialize_doc(booking) for booking in user_bookings]), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/bookings/<booking_id>", methods=['DELETE'])
@token_required
def cancel_booking(current_user, booking_id):
    try:
        result = bookings.delete_one({
            '_id': ObjectId(booking_id),
            'user_id': str(current_user['_id'])
        })
        
        if result.deleted_count == 0:
            return jsonify({'message': 'Booking not found'}), 404
        
        return jsonify({'message': 'Booking cancelled successfully'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/admin/bookings/<booking_id>/status", methods=['PUT'])
@token_required
def update_booking_status(current_user, booking_id):
    if current_user.get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403
    
    data = request.get_json()
    new_status = data.get('status')
    
    if new_status not in ['pending', 'confirmed', 'cancelled']:
        return jsonify({'message': 'Invalid status'}), 400
    
    try:
        result = bookings.update_one(
            {'_id': ObjectId(booking_id)},
            {'$set': {'status': new_status}}
        )
        if result.matched_count == 0:
            return jsonify({'message': 'Booking not found'}), 404
        return jsonify({'message': f'Booking status updated to {new_status}'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

# ==================== NEWSLETTER ROUTES ====================

@app.route("/api/newsletter/subscribe", methods=['POST'])
def subscribe_newsletter():
    data = request.get_json()
    
    if not data.get('email'):
        return jsonify({'message': 'Email is required'}), 400
    
    # Check if already subscribed
    if newsletters.find_one({'email': data['email']}):
        return jsonify({'message': 'Email already subscribed'}), 409
    
    subscription = {
        'email': data['email'],
        'subscribed_at': datetime.utcnow(),
        'active': True
    }
    
    newsletters.insert_one(subscription)
    
    return jsonify({'message': 'Successfully subscribed to newsletter'}), 201

@app.route("/api/admin/newsletters", methods=['GET'])
@token_required
def get_all_newsletters(current_user):
    if current_user.get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403
    
    try:
        all_newsletters = list(newsletters.find().sort('subscribed_at', -1))
        return jsonify([serialize_doc(newsletter) for newsletter in all_newsletters]), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/admin/newsletters/<newsletter_id>", methods=['DELETE'])
@token_required
def delete_newsletter(current_user, newsletter_id):
    if current_user.get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403
    
    try:
        result = newsletters.delete_one({'_id': ObjectId(newsletter_id)})
        if result.deleted_count == 0:
            return jsonify({'message': 'Subscriber not found'}), 404
        return jsonify({'message': 'Subscriber removed successfully'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

# ==================== CONTACT ROUTES ====================

@app.route("/api/contact", methods=['POST'])
def submit_contact():
    data = request.get_json()
    
    required_fields = ['name', 'email', 'message']
    if not all(field in data for field in required_fields):
        return jsonify({'message': 'Missing required fields'}), 400
    
    contact = {
        'name': data['name'],
        'email': data['email'],
        'phone': data.get('phone', ''),
        'subject': data.get('subject', 'General Inquiry'),
        'message': data['message'],
        'status': 'new',
        'created_at': datetime.utcnow()
    }
    
    result = contacts.insert_one(contact)
    
    return jsonify({'message': 'Message sent successfully'}), 201

# ==================== ADOPTION ROUTES ====================

@app.route("/api/adoptions", methods=['POST'])
@token_required
def create_adoption_request(current_user):
    data = request.get_json()

    if not data.get('pet_id'):
        return jsonify({'message': 'Pet ID is required'}), 400

    # Check pet exists and is available
    try:
        pet = pets.find_one({'_id': ObjectId(data['pet_id'])})
    except:
        return jsonify({'message': 'Invalid pet ID'}), 400

    if not pet:
        return jsonify({'message': 'Pet not found'}), 404

    if pet.get('status') != 'available':
        return jsonify({'message': 'This pet is no longer available for adoption'}), 409

    # Check user hasn't already requested this pet
    existing = db.adoptions.find_one({
        'pet_id': data['pet_id'],
        'user_id': str(current_user['_id']),
        'status': {'$in': ['pending', 'approved']}
    })
    if existing:
        return jsonify({'message': 'You have already submitted a request for this pet'}), 409

    adoption = {
        'pet_id': data['pet_id'],
        'pet_name': pet['name'],
        'pet_breed': pet.get('breed', ''),
        'user_id': str(current_user['_id']),
        'user_name': current_user['name'],
        'user_email': current_user['email'],
        'message': data.get('message', ''),
        'status': 'pending',
        'created_at': datetime.utcnow()
    }

    db.adoptions.insert_one(adoption)

    # Mark pet as pending
    pets.update_one({'_id': ObjectId(data['pet_id'])}, {'$set': {'status': 'pending'}})

    return jsonify({'message': f'Adoption request for {pet["name"]} submitted successfully!'}), 201

@app.route("/api/adoptions/mine", methods=['GET'])
@token_required
def get_my_adoptions(current_user):
    try:
        my_adoptions = list(db.adoptions.find({'user_id': str(current_user['_id'])}))
        return jsonify([serialize_doc(a) for a in my_adoptions]), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/admin/adoptions", methods=['GET'])
@token_required
def get_all_adoptions(current_user):
    if current_user.get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403
    try:
        all_adoptions = list(db.adoptions.find().sort('created_at', -1))
        return jsonify([serialize_doc(a) for a in all_adoptions]), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/admin/adoptions/<adoption_id>", methods=['PUT'])
@token_required
def update_adoption_status(current_user, adoption_id):
    if current_user.get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403

    data = request.get_json()
    new_status = data.get('status')  # 'approved' or 'rejected'

    if new_status not in ['approved', 'rejected']:
        return jsonify({'message': 'Status must be approved or rejected'}), 400

    try:
        adoption = db.adoptions.find_one({'_id': ObjectId(adoption_id)})
        if not adoption:
            return jsonify({'message': 'Adoption request not found'}), 404

        db.adoptions.update_one(
            {'_id': ObjectId(adoption_id)},
            {'$set': {'status': new_status, 'updated_at': datetime.utcnow()}}
        )

        # Update pet status based on decision
        pet_status = 'adopted' if new_status == 'approved' else 'available'
        pets.update_one(
            {'_id': ObjectId(adoption['pet_id'])},
            {'$set': {'status': pet_status}}
        )

        return jsonify({'message': f'Adoption request {new_status}'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/admin/bookings", methods=['GET'])
@token_required
def get_all_bookings(current_user):
    if current_user.get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403
    
    try:
        all_bookings = list(bookings.find())
        return jsonify([serialize_doc(booking) for booking in all_bookings]), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/admin/contacts", methods=['GET'])
@token_required
def get_all_contacts(current_user):
    if current_user.get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403
    
    try:
        all_contacts = list(contacts.find().sort('created_at', -1))
        return jsonify([serialize_doc(contact) for contact in all_contacts]), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/admin/contacts/<contact_id>", methods=['DELETE'])
@token_required
def delete_contact(current_user, contact_id):
    if current_user.get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403
    
    try:
        result = contacts.delete_one({'_id': ObjectId(contact_id)})
        if result.deleted_count == 0:
            return jsonify({'message': 'Contact not found'}), 404
        return jsonify({'message': 'Contact deleted successfully'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@app.route("/api/admin/contacts/<contact_id>/status", methods=['PUT'])
@token_required
def update_contact_status(current_user, contact_id):
    if current_user.get('role') != 'admin':
        return jsonify({'message': 'Admin access required'}), 403
    
    data = request.get_json()
    new_status = data.get('status', 'read')
    
    try:
        result = contacts.update_one(
            {'_id': ObjectId(contact_id)},
            {'$set': {'status': new_status}}
        )
        if result.matched_count == 0:
            return jsonify({'message': 'Contact not found'}), 404
        return jsonify({'message': 'Status updated successfully'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'message': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'message': 'Internal server error'}), 500

if __name__ == "__main__":
    # Run on all interfaces to ensure accessibility
    app.run(host='0.0.0.0', port=5000, debug=True)
