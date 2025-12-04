# migrate_simple.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal
from app.models.models import User
from app.core.security import get_password_hash

def migrate_users_to_new_hashing():
    """Migrate existing users to new password hashing"""
    db = SessionLocal()
    
    try:
        users = db.query(User).all()
        print(f"Found {len(users)} users")
        
        migrated_count = 0
        for user in users:
            # Check if password is already in new format (contains $)
            if user.password_hash and '$' in user.password_hash:
                # Already hashed in new format
                print(f"User {user.email}: Already using new hashing")
            else:
                # Need to re-hash
                print(f"Migrating user: {user.email}")
                new_hash = get_password_hash(user.password_hash or "defaultpassword")
                user.password_hash = new_hash
                db.add(user)
                migrated_count += 1
        
        db.commit()
        print(f"\n✅ Migration complete! {migrated_count} users migrated to new hashing")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Migration failed: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    migrate_users_to_new_hashing()