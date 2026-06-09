# Summary App - Setup Instructions

## Quick Start

### 1. Clone and Navigate
```bash
git clone https://github.com/arjunbrajput/Summary-App.git
cd Summary-App
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
source venv/bin/activate  # On Mac/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
```bash
copy .env.example .env
# Edit .env with your settings (SECRET_KEY can be any string for now)
```

### 5. Run the App
```bash
python app.py
```

The app will start at `http://localhost:5000`

---

## Project Structure

- **app.py** - Main Flask application
- **models.py** - SQLAlchemy database models
- **auth.py** - Authentication functions
- **routes.py** - Flask routes and views
- **db.py** - Database initialization
- **templates/** - HTML templates
- **static/** - CSS and static files
- **requirements.txt** - Python dependencies

---

## Features (Phase 1 - MVP)

✅ User Registration  
✅ User Login/Logout  
✅ Secure Password Hashing  
✅ Dashboard with History  
✅ Paragraph Submission Form  
✅ Database Storage  
✅ Session Management  

---

## Next Steps

1. Test the authentication flow
2. Integrate LLaMA for summarization
3. Add sentiment classification
4. Implement caching mechanism
5. Deploy to production

---

## Troubleshooting

**SQLite Database Error:**
- Delete `summarizer.db` and restart the app

**Module Not Found:**
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again

**Port Already in Use:**
- Change port in `app.py` from 5000 to another number (e.g., 5001)
