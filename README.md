# Job Application Tracker

A Django web app for tracking job applications. Users can register, log in, and manage their own applications from a dashboard.

## Features

- User registration, login and logout
- Add, edit and delete job applications
- Each user only sees their own data
- Filter by status and search by company or role
- Dashboard summary showing counts per status
- Automated tests

## Tech stack

- Python, Django
- SQLite
- HTML, CSS (Django templates)

## Getting started

1. Clone the repository:
   ```bash
   git clone https://github.com/ibrahimsamuelmutua/job-tracker-django.git
   cd job-tracker-django
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up the database:
   ```bash
   python manage.py migrate
   ```
5. Run the server:
   ```bash
   python manage.py runserver
   ```
6. Open http://127.0.0.1:8000

## Running tests

```bash
python manage.py test
```

## What I learned

- Django models, migrations and the admin
- Authentication with Django's built-in views
- Class-based and function-based views, forms and templates
- Template inheritance and static files
- Writing tests with Django's test client