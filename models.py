from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import bcrypt

db = SQLAlchemy()

class User(db.Model):
    """User model for authentication"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    paragraphs = db.relationship('Paragraph', backref='author', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and store the password"""
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def check_password(self, password):
        """Verify password against stored hash"""
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))
    
    def __repr__(self):
        return f'<User {self.email}>'


class Paragraph(db.Model):
    """Paragraph model for storing user paragraphs"""
    __tablename__ = 'paragraphs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    text = db.Column(db.Text, nullable=False)
    text_hash = db.Column(db.String(255), nullable=False, index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    summaries = db.relationship('Summary', backref='paragraph', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Paragraph {self.id}>'


class Summary(db.Model):
    """Summary model for storing AI-generated summaries and sentiment"""
    __tablename__ = 'summaries'
    
    id = db.Column(db.Integer, primary_key=True)
    paragraph_id = db.Column(db.Integer, db.ForeignKey('paragraphs.id'), nullable=False, index=True)
    summary_text = db.Column(db.Text, nullable=False)
    sentiment = db.Column(db.String(20), nullable=False)  # 'positive' or 'negative'
    model_version = db.Column(db.String(50), default='llama-2')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Summary {self.id}>'


class CachedResponse(db.Model):
    """Optional cached responses model for faster lookups"""
    __tablename__ = 'cached_responses'
    
    id = db.Column(db.Integer, primary_key=True)
    paragraph_hash = db.Column(db.String(255), unique=True, nullable=False, index=True)
    summary_text = db.Column(db.Text, nullable=False)
    sentiment = db.Column(db.String(20), nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<CachedResponse {self.id}>'
