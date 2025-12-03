## Student Management App (Django + MySQL)

Simple full‑stack student management authentication app where a student can **register** and **login**.

### Tech stack
- **Backend**: Python, Django
- **Database**: MySQL (via PyMySQL)
- **Frontend**: HTML, CSS, JavaScript

### Features
- **Register** with: name, email, phone number, password.
- **Login** with: email and password.
- Secure password storage using Django's auth system.
- Basic responsive, modern UI.

### 1. Setup
```bash
cd "D:\Student Management"
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure MySQL
Create a database in MySQL, for example:
```sql
CREATE DATABASE student_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Update the database section in `student_management/settings.py` if needed:
- **NAME**: your DB name (default: `student_db`)
- **USER** / **PASSWORD**: your MySQL username and password
- **HOST** / **PORT**: usually `127.0.0.1` and `3306`

Also make sure MySQL server is running.

### 3. Apply migrations and create superuser
```bash
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py createsuperuser
```

### 4. Run the development server
```bash
.venv\Scripts\python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser:
- `/register/` – student registration
- `/login/` – student login
- `/admin/` – Django admin (use superuser credentials)


