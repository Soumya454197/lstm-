#!/usr/bin/env python
"""Direct API test without going through full environment"""

import json
import requests
from pathlib import Path
import sys
import os
from time import time

# Set working directory
os.chdir(r"c:\Users\hp\Desktop\Carbon")

API_URL = "http://127.0.0.1:8000"

print("=" * 70)
print("TESTING CARBON APP API ENDPOINTS")
print("=" * 70)

# Test 1: Check if API is responding
print("\n[TEST 1] API Health Check")
print("-" * 70)
try:
    resp = requests.get(f"{API_URL}/api", timeout=5)
    print(f"GET /api → Status: {resp.status_code}")
    print(f"Response: {resp.json() if resp.status_code == 200 else resp.text}")
except Exception as e:
    print(f"✗ FAILED: {type(e).__name__}: {e}")
    print("Backend appears to be down or not responding!")

# Test 2: Try login with test user
print("\n[TEST 2] Login with existing user")
print("-" * 70)
try:
    payload = {
        "email": "test@example.com",
        "password": "password123"
    }
    resp = requests.post(
        f"{API_URL}/auth/login",
        json=payload,
        headers={"Content-Type": "application/json"},
        timeout=5
    )
    print(f"POST /auth/login → Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
except Exception as e:
    print(f"✗ FAILED: {type(e).__name__}: {e}")

# Test 3: Try register new user
print("\n[TEST 3] Register new user")
print("-" * 70)
try:
    payload = {
        "name": "API Test User",
        "email": f"apitest_{int(time())}@example.com",
        "password": "testpass123"
    }
    resp = requests.post(
        f"{API_URL}/auth/register",
        json=payload,
        headers={"Content-Type": "application/json"},
        timeout=5
    )
    print(f"POST /auth/register → Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
except Exception as e:
    print(f"✗ FAILED: {type(e).__name__}: {e}")

print("\n" + "=" * 70)
print("END OF API TESTS")
print("=" * 70)
