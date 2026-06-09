# Summarization & Sentiment Web App Roadmap

## 1. Project Overview
Build a Python web application that allows users to:
- Register and log in
- Submit paragraphs for summarization
- Receive a concise summary of the text
- Get a sentiment classification of the paragraph flow as `positive` or `negative`
- Cache generated summaries and sentiment responses to avoid repeated AI calls
- Store user data, paragraphs, and AI responses in a database

---

## 2. Tech Stack Recommendation

### Backend
- Language: Python
- Web framework: `Flask` (beginner friendly) or `FastAPI` (modern and fast)

### Frontend
- HTML / CSS / JavaScript
- Optionally use `Bootstrap` for faster layout

### Database
- Start with `SQLite` for a simple local prototype
- Upgrade later to `PostgreSQL` or another server-based database

### Authentication
- Use user email/password authentication
- Store passwords securely using hashing (`werkzeug.security` or `bcrypt`)

### AI / NLP
- Use `LLaMA` for summarization
- Use a sentiment classifier for positive/negative flow
- Cache model outputs in the database for duplicate paragraph detection

---

## 3. Data Model

### Tables

#### `users`
- `id`
- `email`
- `password_hash`
- `created_at`

#### `paragraphs`
- `id`
- `user_id`
- `text`
- `text_hash`
- `created_at`

#### `summaries`
- `id`
- `paragraph_id`
- `summary_text`
- `sentiment`
- `model_version`
- `created_at`

#### `cached_responses` (optional)
- `id`
- `paragraph_hash`
- `summary_text`
- `sentiment`
- `updated_at`

---

## 4. Step-by-Step Implementation Guide

### Step 1: Setup Environment
- Install Python 3.11 or newer
- Create a virtual environment:
  - `python -m venv venv`
  - `venv\Scripts\activate`
- Install required packages:
  - `flask` or `fastapi`
  - `sqlalchemy`
  - `python-dotenv`
  - `bcrypt`
  - `requests` or `httpx`
  - `llama-cpp-python` or `transformers` for LLaMA integration

### Step 2: Define Database Schema
- Create the user authentication table
- Create the paragraph storage table
- Create the summary/caching table
- Add indexes for `user_id` and `text_hash`

### Step 3: Build Authentication
- Create registration route
- Create login route
- Protect user routes with session or JWT auth
- Secure password storage with hashing

### Step 4: Paragraph Submission Workflow
- Build a text submission form
- Normalize the paragraph text
- Compute a hash or key for duplicate detection
- Check the database for an existing summary
- If cached result exists, return it
- If not, call the AI model and store the result

### Step 5: AI Summarization + Sentiment
- Use LLaMA to generate a short summary
- Use either the same model or a separate sentiment classifier to label positivity / negativity
- Save model response and sentiment classification to the database

### Step 6: Build the Frontend
- Create pages:
  - Register
  - Log in
  - Submit paragraph
  - View result
  - History of past paragraphs
- Display summary and sentiment clearly

### Step 7: Cache and Reuse Responses
- Use a hash of the paragraph text for lookup
- If the same paragraph is submitted again, return stored response
- Avoid re-calling the AI unless the text changes

### Step 8: Test and Validate
- Test registration and login
- Test paragraph submission
- Test duplicate paragraph lookup
- Handle invalid or empty input gracefully
- Confirm database persistence

---

## 5. Suggested Development Phases

### Phase 1: MVP
- Flask/FastAPI backend
- SQLite database
- User auth
- Paragraph submission
- Summary display
- Response caching

### Phase 2: AI Integration
- Integrate LLaMA summarization
- Add sentiment labeling
- Save model responses separately

### Phase 3: UI and Polish
- Improve UI design
- Add a user history page
- Add better validation and messaging
- Prepare for deployment

---

## 6. Example Folder Structure

- `app.py`
- `models.py`
- `db.py`
- `auth.py`
- `routes.py`
- `templates/`
  - `login.html`
  - `register.html`
  - `submit.html`
  - `result.html`
- `static/`
  - `styles.css`
- `.env`
- `ROADMAP.md`

---

## 7. Learning Priorities

- Python web development basics
- Flask or FastAPI routing and templates
- SQLAlchemy and database models
- Frontend forms and AJAX
- Integrating AI models from Python
- Caching strategy for repeated requests

---

## 8. Next Action
Start by building the backend authentication and database persistence, then integrate the LLaMA summarization step after the data flow works.
