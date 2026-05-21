#!/usr/bin/env python
"""
Test the authentication system by directly calling the backend
"""
import sys
import os

# These might be needed for imports
sys.path.insert(0, r"c:\Users\hp\Desktop\Carbon")
os.chdir(r"c:\Users\hp\Desktop\Carbon")

# Direct imports from the app
print("Testing Carbon App Authentication System")
print("=" * 70)

# Test 1: Import and connection test
print("\n[1] Testing imports and database...")
try:
    from dotenv import load_dotenv
    load_dotenv()
    
    from app.db import SessionLocal, engine, Base
    from app.models import User
    from app.routes.auth import hash_password, verify_password, create_token, register, login
    from fastapi import Depends
    
    print("✓ All imports successful")
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    print("✓ Tables created/verified in database")
    
except Exception as e:
    print(f"✗ Import Error: {e}")
    sys.exit(1)

# Test 2: Database operations
print("\n[2] Testing database operations...")
try:
    db = SessionLocal()
    user_count = db.query(User).count()
    print(f"✓ Database connected. Users in database: {user_count}")
    db.close()
except Exception as e:
    print(f"✗ Database Error: {e}")
    sys.exit(1)

# Test 3: Create or get a test user
print("\n[3] Creating/verifying test user...")
try:
    db = SessionLocal()
    test_email = "testuser@carbondemo.app"
    
    # Check if user exists
    existing_user = db.query(User).filter(User.email == test_email).first()
    if existing_user:
        print(f"✓ Test user exists: {existing_user.email}")
        test_user = existing_user
    else:
        # Create new user
        test_user = User(
            name="Test User",
            email=test_email,
            password=hash_password("password123")
        )
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        print(f"✓ Test user created: {test_user.email} (ID: {test_user.id})")
    
    test_user_id = test_user.id
    db.close()
    
except Exception as e:
    print(f"✗ User Creation Error: {e}")
    try:
        db.close()
    except:
        pass
    sys.exit(1)

# Test 4: Test password verification
print("\n[4] Testing password hashing and verification...")
try:
    from app.routes.auth import hash_password, verify_password
    
    test_pass = "password123"
    hashed = hash_password(test_pass)
    
    # Verify it
    is_valid = verify_password(test_pass, hashed)
    if is_valid:
        print(f"✓ Password hashing and verification working")
    else:
        print(f"✗ Password verification failed!")
    
except Exception as e:
    print(f"✗ Password Test Error: {e}")

# Test 5: Test login endpoint directly
print("\n[5] Testing login endpoint...")
try:
    from pydantic import BaseModel
    from app.routes.auth import LoginData, login
    
    # Create a mock db dependency
    db = SessionLocal()
    
    # Manually call the login function like FastAPI would
    login_data = LoginData(email="testuser@carbondemo.app", password="password123")
    
    result = login(login_data, db)
    
    print(f"✓ Login successful!")
    print(f"  Response: {result}")
    
    db.close()
    
except Exception as e:
    print(f"✗ Login Error: {type(e).__name__}: {e}")
    try:
        db.close()
    except:
        pass

# Test 6: Test registration endpoint
print("\n[6] Testing registration endpoint...")
try:
    from app.routes.auth import RegisterData, register
    import time
    
    db = SessionLocal()
    
    new_email = f"newuser_{int(time.time())}@carbondemo.app"
    register_data = RegisterData(
        name="New Test User",
        email=new_email,
        password="newpass456"
    )
    
    result = register(register_data, db)
    
    print(f"✓ Registration successful!")
    print(f"  Response: {result}")
    
    db.close()
    
except Exception as e:
    print(f"✗ Registration Error: {type(e).__name__}: {e}")
    try:
        db.close()
    except:
        pass

print("\n" + "=" * 70)
print("Authentication system test completed!")
print("=" * 70)
