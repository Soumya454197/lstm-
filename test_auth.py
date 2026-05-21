#!/usr/bin/env python
"""Test authentication system"""

import sys
import json
from pathlib import Path

# Add app to path for imports
sys.path.insert(0, str(Path(__file__).parent))

# Test 1: Database Connection
print("=" * 60)
print("TEST 1: Database Connection")
print("=" * 60)
try:
    from app.db import engine, SessionLocal, Base
    from app import models
    
    # Try to connect
    with engine.connect() as conn:
        print("✓ Database connection successful!")
        
    # Check if tables exist
    Base.metadata.create_all(bind=engine)
    print("✓ Tables created/verified!")
    
    # Check users table
    db = SessionLocal()
    user_count = db.query(models.User).count()
    print(f"✓ Users table accessible. Current users: {user_count}")
    db.close()
    
except Exception as e:
    print(f"✗ Database Error: {type(e).__name__}: {e}")
    sys.exit(1)

# Test 2: Password Hashing
print("\n" + "=" * 60)
print("TEST 2: Password Hashing and Verification")
print("=" * 60)
try:
    from app.routes.auth import hash_password, verify_password
    
    test_password = "testpass123"
    hashed = hash_password(test_password)
    print(f"✓ Password hashed: {hashed[:50]}...")
    
    verified = verify_password(test_password, hashed)
    if verified:
        print("✓ Password verification successful!")
    else:
        print("✗ Password verification failed!")
        
except Exception as e:
    print(f"✗ Password Error: {type(e).__name__}: {e}")

# Test 3: JWT Token Creation
print("\n" + "=" * 60)
print("TEST 3: JWT Token Creation")
print("=" * 60)
try:
    from app.routes.auth import create_token
    
    token = create_token({"id": 1, "email": "test@example.com"})
    print(f"✓ Token created: {token[:50]}...")
    
except Exception as e:
    print(f"✗ Token Error: {type(e).__name__}: {e}")

# Test 4: User Registration
print("\n" + "=" * 60)
print("TEST 4: User Registration (Test User)")
print("=" * 60)
try:
    from app.routes.auth import hash_password
    from app import models
    from sqlalchemy.orm import Session
    
    db = SessionLocal()
    
    # Check if test user exists
    test_email = "test_auth_check@carbon.app"
    existing = db.query(models.User).filter(models.User.email == test_email).first()
    
    if existing:
        print(f"✓ Test user already exists: {existing.email}")
    else:
        # Create test user
        test_user = models.User(
            name="Test User",
            email=test_email,
            password=hash_password("testpass123")
        )
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        print(f"✓ Test user created: {test_user.email} (ID: {test_user.id})")
    
    db.close()
    
except Exception as e:
    print(f"✗ Registration Error: {type(e).__name__}: {e}")
    try:
        db.close()
    except:
        pass

# Test 5: Login Test
print("\n" + "=" * 60)
print("TEST 5: Login Test")
print("=" * 60)
try:
    from app.routes.auth import verify_password
    from app import models
    from sqlalchemy.orm import Session
    
    db = SessionLocal()
    
    test_email = "test_auth_check@carbon.app"
    test_pass = "testpass123"
    
    user = db.query(models.User).filter(models.User.email == test_email).first()
    
    if user:
        if verify_password(test_pass, user.password):
            print(f"✓ Login successful for {user.email}")
        else:
            print(f"✗ Password verification failed for {user.email}")
    else:
        print(f"✗ User not found: {test_email}")
    
    db.close()
    
except Exception as e:
    print(f"✗ Login Error: {type(e).__name__}: {e}")
    try:
        db.close()
    except:
        pass

print("\n" + "=" * 60)
print("All authentication tests completed!")
print("=" * 60)
