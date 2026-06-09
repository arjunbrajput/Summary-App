from models import db, User
from sqlalchemy.exc import IntegrityError

def register_user(email, password):
    """Register a new user"""
    try:
        # Check if user already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return {'success': False, 'message': 'Email already registered'}
        
        # Create new user
        user = User(email=email)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        return {'success': True, 'message': 'Registration successful', 'user_id': user.id}
    
    except IntegrityError:
        db.session.rollback()
        return {'success': False, 'message': 'Email already registered'}
    except Exception as e:
        db.session.rollback()
        return {'success': False, 'message': f'Registration failed: {str(e)}'}


def login_user(email, password):
    """Authenticate user with email and password"""
    try:
        user = User.query.filter_by(email=email).first()
        
        if not user:
            return {'success': False, 'message': 'Invalid email or password'}
        
        if user.check_password(password):
            return {'success': True, 'message': 'Login successful', 'user_id': user.id, 'email': user.email}
        else:
            return {'success': False, 'message': 'Invalid email or password'}
    
    except Exception as e:
        return {'success': False, 'message': f'Login failed: {str(e)}'}


def get_user_by_id(user_id):
    """Get user by ID"""
    return User.query.get(user_id)


def get_user_by_email(email):
    """Get user by email"""
    return User.query.filter_by(email=email).first()
