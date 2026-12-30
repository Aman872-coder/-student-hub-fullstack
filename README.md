# StudentHub — Student Record Manager

A beginner-friendly full-stack web application built with Python Flask, SQLite, HTML, CSS and JavaScript.

## Features
- User signup and login (passwords are securely hashed)
- Each account sees only its own student records
- Add and delete student records from the dashboard
- SQLite database storage
- REST API endpoints using JSON
- Responsive layout for mobile and desktop

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended):
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Start the app: `python app.py`
6. Open `http://127.0.0.1:5000`

## REST API
All API routes require a logged-in session.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/students` | List your student records |
| POST | `/api/students` | Add a record |
| GET | `/api/students/<id>` | Get one record |
| PUT | `/api/students/<id>` | Update a record |
| DELETE | `/api/students/<id>` | Delete a record |

Example POST JSON:
```json
{"name":"Asha Patil","roll_no":"101","course":"BCA","email":"asha@example.com"}
```

## Deploy on Render
1. Push this project to a GitHub repository.
2. Sign in to Render and choose **New → Web Service**.
3. Connect the GitHub repository.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Add an environment variable named `SECRET_KEY` with a long random value.
7. Deploy. Render will provide the public live URL.

**Database note:** This starter project uses a local SQLite file. On many free hosting services, local files can be reset during redeploys or restarts. For permanent production data, connect a managed PostgreSQL database and configure backups.

## GitHub
Create a new repository named `studenthub-fullstack`, then upload all files and commit them.
