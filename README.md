# 🥾 Trekking Management Application

A full-stack Trekking Management System built using **Flask**, **Vue.js**, **SQLite**, **Redis**, and **Celery**.

The application provides separate dashboards for **Admin**, **Trek Staff**, and **Trekkers (Users)** with role-based authentication, trek management, booking management, background jobs, CSV export, caching, and reporting.

---

# Features

## Admin
- Admin authentication
- Dashboard with statistics
- Create, edit and delete treks
- Assign staff to treks
- Manage trek staff
- Manage users
- Blacklist/deactivate users
- View all bookings
- View trekking history
- Search and filter records

## Trek Staff
- Login
- View assigned treks
- Update trek status
- Update available slots
- View trek participants
- Manage assigned treks only

## User
- Register and Login
- Update profile
- View available treks
- Search treks
- Filter by
  - Trek Name
  - Location
  - Difficulty
  - Duration
- Book treks
- Cancel bookings
- View booking history
- Export booking history as CSV

## Background Jobs
- Daily reminder emails
- Monthly admin reports
- CSV export using Celery

## Performance
- Redis caching
- Celery asynchronous tasks

---

# Tech Stack

Frontend
- Vue 3
- Vue Router
- Axios
- Bootstrap

Backend
- Flask
- Flask-RESTful
- Flask-Security
- Flask-SQLAlchemy
- Flask-Caching

Database
- SQLite

Background Jobs
- Redis
- Celery

---

# Project Structure

```
Trekking-Management-Application
│
├── backend
│   ├── controllers
│   ├── tasks
│   ├── exports
│   ├── instance
│   ├── app.py
│   ├── flask_app.py
│   ├── celery_app.py
│   ├── celery_worker.py
│   ├── celery_config.py
│   ├── extensions.py
│   ├── requirements.txt
│   └── ...
│
├── frontend
│   ├── src
│   ├── public
│   ├── package.json
│   └── ...
│
└── README.md
```

---

# Prerequisites

Install the following software before running the project.

- Python 3.11 or 3.12
- Node.js (18+)
- npm
- Redis Server
- Git

---

# Clone Repository

```bash
git clone https://github.com/24f1000899/Trekking-Management-Application.git

cd Trekking-Management-Application
```

---

# Backend Setup

Move into backend

```bash
cd backend
```

Create virtual environment

Windows

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Frontend Setup

Open another terminal

```bash
cd frontend
```

Install node modules

```bash
npm install
```

---

# Start Redis

Open another terminal

If Redis is installed locally

```bash
redis-server
```

You should see

```
Ready to accept connections
```

---

# Start Flask Backend

Open another terminal

```bash
cd backend

venv\Scripts\activate

python app.py
```

Backend runs on

```
http://127.0.0.1:5000
```

---

# Start Celery Worker

Open another terminal

```bash
cd backend

venv\Scripts\activate

celery -A celery_worker.celery worker --loglevel=info
```

---

# Start Celery Beat

Open another terminal

```bash
cd backend

venv\Scripts\activate

celery -A celery_worker.celery beat --loglevel=info
```

---

# Start Vue Frontend

Open another terminal

```bash
cd frontend

npm run dev
```

Frontend runs on

```
http://localhost:5173
```

---

# Running the Project

The project requires the following services to be running simultaneously.

Terminal 1

```
Redis Server
```

Terminal 2

```
Flask Backend
```

Terminal 3

```
Celery Worker
```

Terminal 4

```
Celery Beat
```

Terminal 5

```
Vue Frontend
```

---

# Default Admin Login

The admin account is created automatically during database initialization.

Example

```
Email:
admin@gmail.com

Password:
admin123
```

*(Replace with your actual default credentials if different.)*

---

# User Roles

| Role | Access |
|------|---------|
| Admin | Full system management |
| Trek Staff | Assigned trek management |
| User | Trek booking and profile |

---

# Main Functionalities

- Role-based Authentication
- Trek CRUD
- Staff Management
- User Management
- Trek Booking
- Booking Cancellation
- Trek History
- Booking History
- CSV Export
- Daily Reminder Emails
- Monthly Reports
- Redis Cache
- Celery Background Tasks

---

# API Authentication

Protected APIs require

```
Authentication-Token
```

in the request headers after login.

---

# Database

The project uses

```
SQLite
```

The database is automatically created using SQLAlchemy models.

No manual database creation is required.

---

# Cache

Redis is used for

- Dashboard cache
- Trek listing cache
- User cache
- Admin cache

Cache is automatically invalidated whenever data changes.

---

# Background Jobs

Implemented using Celery

- Daily reminder emails
- Monthly admin reports
- Booking history CSV export

---

# Developed By

**Reashav De**

B.Tech CSE, Academy of Technology

BS Degree in Data Science and Applications, IIT Madras

---

# License

This project is developed for academic purposes as part of the Modern Application Development II course.