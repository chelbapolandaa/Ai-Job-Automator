# test_bcrypt_simple.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("Testing bcrypt installation...")
print("=" * 50)

# Test 1: Check bcrypt module
try:
    import bcrypt
    print(f"✅ bcrypt imported successfully")
    print(f"   Version: {bcrypt.__version__}")
except ImportError as e:
    print(f"❌ Failed to import bcrypt: {e}")
    print("   Try: pip install bcrypt==4.1.2")
    sys.exit(1)

# Test 2: Direct bcrypt test
print("\n2. Testing bcrypt directly...")
try:
    password = b"testpassword123"
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password, salt)
    
    print(f"   Salt: {salt[:30]}...")
    print(f"   Hash: {hashed[:50]}...")
    
    if bcrypt.checkpw(password, hashed):
        print("   ✅ Direct bcrypt test passed")
    else:
        print("   ❌ Direct bcrypt test failed")
        
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 3: Test with passlib
print("\n3. Testing passlib with bcrypt...")
try:
    from passlib.context import CryptContext
    
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    
    test_password = "MySecurePassword123"
    hashed = pwd_context.hash(test_password)
    verified = pwd_context.verify(test_password, hashed)
    
    print(f"   Password: {test_password}")
    print(f"   Hash: {hashed[:50]}...")
    
    if verified:
        print("   ✅ Passlib bcrypt test passed")
    else:
        print("   ❌ Passlib bcrypt test failed")
        
except Exception as e:
    print(f"   ❌ Error: {e}")

print("\n" + "=" * 50)
print("If all tests show ✅, bcrypt is working correctly!")
print("\nNext: Restart the application and test with API")