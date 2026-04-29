# Project A-01

> A full-stack web application for managing student CIO organizations — built with Django, PostgreSQL, and Amazon S3.

---

## Overview

Project A-01 is a Django-based platform that enables university student organizations (CIOs) to manage memberships, communicate with members, post announcements, and maintain organization profiles. Users can register, join CIOs, message one another, and access a personalized dashboard. CIO executives have dedicated tools for managing their organization, while administrators oversee the platform through a built-in admin panel.

---

## Features

- Authentication — User registration, login, and Google OAuth via `django-allauth`
- CIO Management — Executive applications, organization profiles, member management
- Dashboard & Search— Personalized dashboard with integrated CIO search
- Messaging— Direct messaging between registered users
- Announcements — CIO-level announcements visible to members
- **File & Image Uploads** — Profile images and media stored on Amazon S3
- Admin Panel — Full administrative controls for platform management

  How to use:
  1) Visit https://cs3240-a01-5e817cc702e9.herokuapp.com/adminLogin/
  2) Use code "test" to enter the administrator panel
  Note: the only way to create a new administrative user is through Heroku

- Deployment — Heroku-ready with Gunicorn and `Procfile`

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3 |
| Framework | Django |
| Authentication | django-allauth |
| Database | PostgreSQL (production) / SQLite (development) |
| File Storage | Amazon S3 |
| Deployment | Heroku + Gunicorn |
| Frontend | HTML / CSS |

## Deployment (Heroku)

```bash
heroku create
heroku config:set SECRET_KEY=your-secret-key DATABASE_URL=your-database-url
git push heroku main
heroku run python manage.py migrate
```

---

## Team

| Contributor | Role |
|
musthus24 UI improvements, navigation enhancements, branch merging and integration 
tech-otakus-Tech Frontend styling, login page fixes, error message visibility, profile image uploads, repository cleanup 
tydickson5 Announcements feature, announcement model, dashboard display, messaging and admin panel fixes 
sarmansf  CIO dashboard, search functionality, navigation bar integration, homepage routing, sprint planning and team coordination 
kyprua- CIO member pages and views, member templates, dashboard routing, database configuration, Heroku migration setup 

---

## Changelog

- Built CIO dashboard with search and navigation bar integration
- Implemented member CIO pages, views, and templates
- Added CIO announcements with dashboard display
- Improved profile image upload for CIO members
- Fixed user profile image handling
- Improved UI consistency across member and CIO pages
- Fixed login page contrast and readability
- Fixed executive login crash on empty credentials
- Fixed admin panel object errors
- Fixed messaging bugs
- Updated database settings and dependencies
- Restored Heroku release migration support
- Removed `db.sqlite3` and unused templates from repository
- Resolved merge conflicts across `main`, `testing`, and feature branches

---

---

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd project-a-01
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root with the following:

```env
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_URL=your-database-url
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
AWS_STORAGE_BUCKET_NAME=your-bucket-name
AWS_S3_REGION_NAME=your-region
```


### 5. Apply migrations and start the server

```bash
python manage.py migrate
python manage.py runserver
```

Visit the app at `http://127.0.0.1:8000/`

---

## License

This project is licensed under the [MIT License](LICENSE).
