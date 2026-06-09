from models import db, User, Paragraph, Summary, CachedResponse
import os

def init_db(app):
    """Initialize the database"""
    with app.app_context():
        db.create_all()
        print("Database initialized successfully!")


def reset_db(app):
    """Reset the database (use with caution)"""
    with app.app_context():
        db.drop_all()
        db.create_all()
        print("Database reset successfully!")
