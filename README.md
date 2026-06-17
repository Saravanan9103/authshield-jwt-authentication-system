# AuthShield – Secure JWT Authentication System

AuthShield is a secure authentication and user management system built using Django REST Framework and JWT.

## Tech Stack

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite

## Features

- Register
- Login
- Logout
- Profile
- Update Profile
- Delete Account
- Refresh Token
- Token Rotation
- Token Blacklist

## API Endpoints

POST /api/register/

POST /api/login/

POST /api/logout/

POST /api/token/refresh/

GET /api/profile/

PUT /api/profile/

DELETE /api/account/

## Installation

```bash
git clone REPO_URL
```

```bash
pip install -r requirements.txt
```

```bash
python manage.py migrate
```

```bash
python manage.py runserver
```