"""
Simple test to verify Flask and MongoDB are working
Run this to diagnose issues
"""

print("=" * 50)
print("PETZY BACKEND DIAGNOSTIC TEST")
print("=" * 50)
print()

# Test 1: Python version
print("1. Checking Python version...")
import sys
print(f"   ✓ Python {sys.version}")
print()

# Test 2: Flask import
print("2. Checking Flask...")
try:
    import flask
    print(f"   ✓ Flask {flask.__version__} installed")
except ImportError as e:
    print(f"   ✗ Flask not installed: {e}")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)
print()

# Test 3: MongoDB connection
print("3. Checking MongoDB connection...")
try:
    from pymongo import MongoClient
    client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
    # Force connection
    client.server_info()
    print("   ✓ MongoDB is running and accessible")
    
    # Check database
    db = client.petzy
    user_count = db.users.count_documents({})
    pet_count = db.pets.count_documents({})
    print(f"   ✓ Database 'petzy' found")
    print(f"   ✓ Users: {user_count}, Pets: {pet_count}")
    
    if user_count == 0:
        print("   ⚠ No users found - run: python seed_data.py")
    
except Exception as e:
    print(f"   ✗ MongoDB connection failed: {e}")
    print("   Make sure MongoDB is running!")
    print("   Start MongoDB: net start MongoDB")
print()

# Test 4: Flask app
print("4. Testing Flask app...")
try:
    from app import app
    print("   ✓ Flask app imported successfully")
    
    # Test client
    with app.test_client() as client:
        response = client.get('/')
        if response.status_code == 200:
            print("   ✓ Root endpoint working")
            print(f"   Response: {response.get_json()}")
        else:
            print(f"   ✗ Root endpoint failed: {response.status_code}")
            
except Exception as e:
    print(f"   ✗ Flask app error: {e}")
    import traceback
    traceback.print_exc()
print()

# Test 5: Port availability
print("5. Checking port 5000...")
import socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
result = sock.connect_ex(('127.0.0.1', 5000))
if result == 0:
    print("   ⚠ Port 5000 is already in use!")
    print("   Another application might be using it")
else:
    print("   ✓ Port 5000 is available")
sock.close()
print()

print("=" * 50)
print("DIAGNOSTIC COMPLETE")
print("=" * 50)
print()
print("Next steps:")
print("1. If MongoDB failed: Start MongoDB service")
print("2. If no users found: Run 'python seed_data.py'")
print("3. If port in use: Close other application or change port")
print("4. Start server: python app.py")
print()
