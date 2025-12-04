from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
import hashlib
import secrets
from app.core.config import settings

# Simple but secure password hashing (PBKDF2)
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify password using PBKDF2 with SHA256.
    This is secure enough for most applications.
    """
    try:
        if not hashed_password or '$' not in hashed_password:
            return False
            
        salt, stored_hash = hashed_password.split('$', 1)
        # Hash the password with the same salt
        hash_obj = hashlib.pbkdf2_hmac(
            'sha256',
            plain_password.encode('utf-8'),
            salt.encode('utf-8'),
            100000  # 100,000 iterations
        )
        return hash_obj.hex() == stored_hash
    except Exception:
        return False

def get_password_hash(password: str) -> str:
    """
    Hash password using PBKDF2 with SHA256.
    Returns: salt$hash
    """
    # Generate random salt
    salt = secrets.token_hex(16)
    
    # Hash password with salt
    hash_obj = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt.encode('utf-8'),
        100000  # 100,000 iterations (secure)
    )
    
    return f"{salt}${hash_obj.hex()}"

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt

def verify_token(token: str):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None

# Simple test function
def test_password_hashing() -> bool:
    """Test that password hashing is working"""
    try:
        test_password = "TestPassword123"
        hashed = get_password_hash(test_password)
        verified = verify_password(test_password, hashed)
        
        if verified:
            print("✅ Password hashing system is working")
        else:
            print("❌ Password hashing test failed")
            
        return verified
    except Exception as e:
        print(f"❌ Error in password hashing: {e}")
        return False