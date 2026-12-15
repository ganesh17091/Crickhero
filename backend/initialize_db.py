#!/usr/bin/env python3
"""
Initialize the database with default admin user and sample data
"""
import os
import sys
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.models import Base, AdminUser
from app.security import get_password_hash
from app.config import settings
from uuid import uuid4

# Create database engine
engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Initialize the database with default admin user"""
    # Create all tables
    Base.metadata.create_all(bind=engine)

    # Create a new session
    db = SessionLocal()

    try:
        # Check if admin user already exists
        existing_admin = db.query(AdminUser).filter(AdminUser.username == settings.admin_username).first()

        if not existing_admin:
            # Create default admin user
            admin_user = AdminUser(
                id=str(uuid4()),
                username=settings.admin_username,
                password_hash=get_password_hash(settings.admin_password)
            )
            db.add(admin_user)
            db.commit()
            print(f"Default admin user '{settings.admin_username}' created successfully!")
        else:
            print(f"Admin user '{settings.admin_username}' already exists.")

    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_db()