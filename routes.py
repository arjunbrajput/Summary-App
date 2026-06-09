from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from auth import register_user, login_user, get_user_by_id
from models import db, Paragraph, Summary, CachedResponse
import hashlib

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """Home page"""
    if 'user_id' in session:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('main.login'))


@main_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not email or not password or not confirm_password:
            return render_template('register.html', error='All fields are required')
        
        if password != confirm_password:
            return render_template('register.html', error='Passwords do not match')
        
        if len(password) < 6:
            return render_template('register.html', error='Password must be at least 6 characters')
        
        result = register_user(email, password)
        
        if result['success']:
            return redirect(url_for('main.login'))
        else:
            return render_template('register.html', error=result['message'])
    
    return render_template('register.html')


@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if not email or not password:
            return render_template('login.html', error='Email and password are required')
        
        result = login_user(email, password)
        
        if result['success']:
            session['user_id'] = result['user_id']
            session['email'] = result['email']
            return redirect(url_for('main.dashboard'))
        else:
            return render_template('login.html', error=result['message'])
    
    return render_template('login.html')


@main_bp.route('/dashboard')
def dashboard():
    """User dashboard"""
    if 'user_id' not in session:
        return redirect(url_for('main.login'))
    
    user_id = session['user_id']
    paragraphs = Paragraph.query.filter_by(user_id=user_id).all()
    
    return render_template('dashboard.html', paragraphs=paragraphs)


@main_bp.route('/submit', methods=['GET', 'POST'])
def submit_paragraph():
    """Submit paragraph for summarization"""
    if 'user_id' not in session:
        return redirect(url_for('main.login'))
    
    if request.method == 'POST':
        text = request.form.get('text')
        user_id = session['user_id']
        
        if not text or text.strip() == '':
            return render_template('submit.html', error='Please enter a paragraph')
        
        # Compute hash of paragraph text
        text_hash = hashlib.sha256(text.encode()).hexdigest()
        
        # Check if this paragraph already exists for this user
        existing_paragraph = Paragraph.query.filter_by(user_id=user_id, text_hash=text_hash).first()
        
        if existing_paragraph:
            # Check if summary already exists
            summary = Summary.query.filter_by(paragraph_id=existing_paragraph.id).first()
            if summary:
                return redirect(url_for('main.result', summary_id=summary.id))
        
        # Create new paragraph
        paragraph = Paragraph(user_id=user_id, text=text, text_hash=text_hash)
        db.session.add(paragraph)
        db.session.commit()
        
        # Create a placeholder summary (TODO: Call LLaMA model here)
        summary = Summary(
            paragraph_id=paragraph.id,
            summary_text='[Generating summary...]',
            sentiment='pending',
            model_version='llama-2'
        )
        db.session.add(summary)
        db.session.commit()
        
        return redirect(url_for('main.result', summary_id=summary.id))
    
    return render_template('submit.html')


@main_bp.route('/result/<int:summary_id>')
def result(summary_id):
    """Display summarization result"""
    if 'user_id' not in session:
        return redirect(url_for('main.login'))
    
    summary = Summary.query.get(summary_id)
    
    if not summary:
        return render_template('result.html', error='Summary not found'), 404
    
    return render_template('result.html', summary=summary)


@main_bp.route('/logout')
def logout():
    """User logout"""
    session.clear()
    return redirect(url_for('main.login'))
