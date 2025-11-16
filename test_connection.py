import requests
import json

print("=" * 60)
print("BACKEND-FRONTEND CONNECTION TEST")
print("=" * 60)

base_url = "http://localhost:8000"

# Test 1: Services API
print("\n1. Testing Services API...")
try:
    r = requests.get(f'{base_url}/api/services/')
    print(f"   Status: {r.status_code} {'✅' if r.status_code == 200 else '❌'}")
    if r.status_code == 200:
        data = r.json()
        print(f"   Services returned: {len(data)}")
        if data:
            print(f"   First service: {data[0]['name']}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 2: Homepage
print("\n2. Testing Homepage...")
try:
    r = requests.get(f'{base_url}/')
    print(f"   Status: {r.status_code} {'✅' if r.status_code == 200 else '❌'}")
    print(f"   Content length: {len(r.content)} bytes")
    if 'services' in r.text.lower():
        print("   ✅ Dynamic content loaded")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 3: Static Files
print("\n3. Testing Static Files...")
try:
    r = requests.get(f'{base_url}/static/assets/css/main.css')
    print(f"   CSS Status: {r.status_code} {'✅' if r.status_code == 200 else '❌'}")
    r = requests.get(f'{base_url}/static/assets/js/main.js')
    print(f"   JS Status: {r.status_code} {'✅' if r.status_code == 200 else '❌'}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 4: API Authentication
print("\n4. Testing JWT Token Generation...")
try:
    r = requests.post(f'{base_url}/api/auth/login/', json={
        'username': 'dr_smith',
        'password': 'password123'
    })
    print(f"   Status: {r.status_code} {'✅' if r.status_code == 200 else '❌'}")
    if r.status_code == 200:
        tokens = r.json()
        print(f"   ✅ Access token: {tokens['access'][:50]}...")
        print(f"   ✅ Refresh token: {tokens['refresh'][:50]}...")
        access_token = tokens['access']
    else:
        access_token = None
        print(f"   Response: {r.text}")
except Exception as e:
    print(f"   ❌ Error: {e}")
    access_token = None

# Test 5: CORS Headers
print("\n5. Testing CORS Configuration...")
try:
    r = requests.options(f'{base_url}/api/services/')
    cors_header = r.headers.get('Access-Control-Allow-Origin', 'Not set')
    print(f"   CORS Header: {cors_header}")
    print(f"   ✅ CORS configured" if cors_header != 'Not set' else "   ⚠️  CORS not visible")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 6: Appointment Booking (Frontend form endpoint)
print("\n6. Testing Appointment API...")
try:
    # Try without auth first (should work for POST due to IsAuthenticatedOrCreateOnly)
    r = requests.get(f'{base_url}/api/appointments/')
    print(f"   GET Status: {r.status_code} {'✅' if r.status_code == 200 else '⚠️  (expected for protected endpoint)'}")
    
    # Test POST (public booking)
    test_data = {
        'patient_name': 'Test Patient',
        'patient_email': 'test@example.com',
        'patient_phone': '1234567890',
        'date': '2025-11-20',
        'service': 1,
        'doctor': 2
    }
    r_post = requests.post(f'{base_url}/api/appointments/', json=test_data)
    print(f"   POST Status: {r_post.status_code} {'✅' if r_post.status_code in [200, 201] else '❌'}")
    if r_post.status_code in [200, 201]:
        print(f"   ✅ Public booking working!")
except Exception as e:
    print(f"   ❌ Error: {e}")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)
