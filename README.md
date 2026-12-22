# Experiment 8: Identity & Access Management (Flask)

A simple Flask application demonstrating password hashing (`werkzeug.security`), session-based authentication, and role-based authorization (RBAC).

## Demo Credentials
| Username | Password | Role |
| --- | --- | --- |
| `admin` | `admin123` | `admin` |
| `student` | `student123` | `user` |

Passwords are hashed on startup using `generate_password_hash` and verified with `check_password_hash`.

## How to Run
```bash
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000` in your browser.

## Routes & Test Cases
- `GET /login` — Login page
- `POST /login` — Authenticates credentials (returns `401` on invalid credentials, `400` if missing)
- `GET /dashboard` — Requires login (`401` if unauthenticated)
- `GET /admin` — Requires `admin` role (`401` if unauthenticated, `403` for `student`)
- `GET /logout` — Clears session and redirects to `/login`
