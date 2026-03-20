# MedCore Hospital Management System

A robust, premium-styled Hospital Management System built with Django, Python, and PostgreSQL. It features three distinct user accounts (Admin, Doctor, and Patient) with tailored dashboards, appointment booking, and system monitoring functionalities.

## Features

*   **Role-Based Authentication**: Secure login and registration tailored for Patients and Doctors.
*   **Patient Dashboard**: Allows patients to view their profile, check their appointment history, and book new appointments.
*   **Doctor Dashboard**: Allows doctors to view pending and upcoming appointments, accept or reject requests, and mark them as completed.
*   **Admin Dashboard**: Provides system overviews (total users, total appointments) and integrates directly with Django's built-in administration for easy user and database management.
*   **Premium UI/UX**: Built with custom CSS variables, Bootstrap 5, and FontAwesome icons.
*   **PostgreSQL Database**: Configured for sturdy, production-ready data storage.

---

## Setup Instructions

### 1. Prerequisites
Ensure you have the following installed on your system:
*   Python 3.x
*   PostgreSQL
*   Git (optional)

### 2. Database Configuration
1. Open pgAdmin or access `psql` from your terminal.
2. Create a new database named `hms_db`.
3. In the root directory `Hospital_Management_System`, locate the `.env` file.
4. Update the `.env` file with your PostgreSQL credentials if they differ from the defaults:
   ```env
   DB_NAME=hms_db
   DB_USER=postgres
   DB_PASSWORD=1234
   DB_HOST=localhost
   DB_PORT=5432
   ```

### 3. Environment & Dependencies setup
1. Open a terminal to the `Hospital_Management_System` folder.
2. Activate the virtual environment:
   * **Windows**: `.\venv\Scripts\activate`
   * **Mac/Linux**: `source venv/bin/activate`
3. Install dependencies:
   ```bash
   pip install django psycopg2-binary python-dotenv
   ```

### 4. Running the Project

You can use the provided batch script to run the project with the correct Python Path:

**On Windows:**
```cmd
run.bat
```
*(This script sets up `PYTHONPATH` correctly and starts `python manage.py runserver` from the `django_hms` directory)*

**Manually:**
```bash
cd django_hms
python manage.py runserver
```

---

## Default Credentials

During testing, password validations were relaxed, and the following accounts were created:

**Admin User**
*   **Username**: `admin2`
*   **Password**: `123`

You can use these credentials to log in, test the redirect flow, and access the "Django Admin" link securely from the Admin Dashboard!
