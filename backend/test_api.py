import requests
import json

BASE_URL = 'http://localhost:5000/api'

def print_response(response):
    print(f"Status: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")
    print("-" * 50)

def test_api():
    print("=" * 50)
    print("PETZY BACKEND API TEST")
    print("=" * 50)
    
    # Test 1: Health Check
    print("\n1. Testing Health Check...")
    response = requests.get('http://localhost:5000/')
    print_response(response)
    
    # Test 2: Register User
    print("\n2. Testing User Registration...")
    register_data = {
        'name': 'Test User',
        'email': 'test@example.com',
        'password': 'testpass123'
    }
    response = requests.post(f'{BASE_URL}/auth/register', json=register_data)
    print_response(response)
    
    if response.status_code == 201:
        token = response.json().get('token')
        print(f"✓ Registration successful! Token: {token[:20]}...")
    else:
        print("✗ Registration failed")
        return
    
    # Test 3: Login
    print("\n3. Testing User Login...")
    login_data = {
        'email': 'admin@petzy.com',
        'password': '12345'
    }
    response = requests.post(f'{BASE_URL}/auth/login', json=login_data)
    print_response(response)
    
    if response.status_code == 200:
        admin_token = response.json().get('token')
        print(f"✓ Login successful! Token: {admin_token[:20]}...")
    else:
        print("✗ Login failed")
        return
    
    # Test 4: Get All Pets
    print("\n4. Testing Get All Pets...")
    response = requests.get(f'{BASE_URL}/pets')
    print_response(response)
    
    if response.status_code == 200:
        pets = response.json()
        print(f"✓ Found {len(pets)} pets")
    
    # Test 5: Create Pet (with auth)
    print("\n5. Testing Create Pet (authenticated)...")
    headers = {'Authorization': f'Bearer {admin_token}'}
    pet_data = {
        'name': 'Test Pet',
        'species': 'Dog',
        'breed': 'Test Breed',
        'age': 2,
        'gender': 'Male',
        'description': 'Test pet description',
        'status': 'available'
    }
    response = requests.post(f'{BASE_URL}/pets', json=pet_data, headers=headers)
    print_response(response)
    
    if response.status_code == 201:
        pet_id = response.json().get('pet', {}).get('_id')
        print(f"✓ Pet created with ID: {pet_id}")
    
    # Test 6: Create Booking (with auth)
    print("\n6. Testing Create Booking (authenticated)...")
    booking_data = {
        'service': 'Grooming Services',
        'date': '2026-03-20',
        'time': '2:00 PM',
        'pet_name': 'Max',
        'notes': 'Test booking'
    }
    response = requests.post(f'{BASE_URL}/bookings', json=booking_data, headers=headers)
    print_response(response)
    
    if response.status_code == 201:
        print("✓ Booking created successfully")
    
    # Test 7: Newsletter Subscription
    print("\n7. Testing Newsletter Subscription...")
    newsletter_data = {'email': 'newsletter@test.com'}
    response = requests.post(f'{BASE_URL}/newsletter/subscribe', json=newsletter_data)
    print_response(response)
    
    if response.status_code == 201:
        print("✓ Newsletter subscription successful")
    
    # Test 8: Contact Form
    print("\n8. Testing Contact Form...")
    contact_data = {
        'name': 'Test Contact',
        'email': 'contact@test.com',
        'subject': 'Test Subject',
        'message': 'This is a test message'
    }
    response = requests.post(f'{BASE_URL}/contact', json=contact_data)
    print_response(response)
    
    if response.status_code == 201:
        print("✓ Contact form submitted successfully")
    
    print("\n" + "=" * 50)
    print("API TEST COMPLETED")
    print("=" * 50)

if __name__ == '__main__':
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("\n✗ ERROR: Cannot connect to backend server")
        print("Make sure the Flask server is running on http://localhost:5000")
    except Exception as e:
        print(f"\n✗ ERROR: {str(e)}")
