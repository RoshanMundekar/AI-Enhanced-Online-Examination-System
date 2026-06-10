"""
Database Setup Script
Run this once to create tables and seed initial data.
Usage: python database/setup.py
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import create_all_tables, engine
from app.utils.security import hash_password
from app.models.user import User, UserRole
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(bind=engine)


def setup_database():
    print("Creating database tables...")
    create_all_tables()
    print("Tables created successfully.")

    db = Session()
    try:
        # Create default admin if not exists
        existing = db.query(User).filter(User.email == "admin@examportal.com").first()
        if not existing:
            admin = User(
                full_name="System Administrator",
                email="admin@examportal.com",
                hashed_password=hash_password("Admin@123"),
                role=UserRole.admin,
                is_active=True,
                is_verified=True,
            )
            db.add(admin)
            db.commit()
            print("Default admin created: admin@examportal.com / Admin@123")
        else:
            print("Admin already exists, skipping.")
    except Exception as e:
        db.rollback()
        print(f"Error seeding admin: {e}")
    finally:
        db.close()

    print("\nSetup complete!")
    print("=" * 50)
    print("Default Admin Credentials:")
    print("  Email:    admin@examportal.com")
    print("  Password: Admin@123")
    print("=" * 50)
    print("\nNow run: python run.py")


if __name__ == "__main__":
    setup_database()
