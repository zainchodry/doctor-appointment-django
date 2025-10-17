
# 🩺 Doctor Appointment Booking System (Django)

## 📖 Overview
This is a **real-world Django project** designed to manage doctor-patient appointments, profiles, and scheduling. 
It uses Django templates (not REST APIs) and includes authentication, role-based access (doctor/patient), and an intuitive dashboard.

---

## 🚀 Features

### 👤 User Management (Accounts App)
- User registration & login using email
- Role-based access (Doctor / Patient)
- Secure password hashing
- Profile view with dynamic dashboard

### 🩺 Doctors App
- Doctor profile management (name, specialization, experience)
- List of doctors for patients to browse
- Doctor dashboard to view upcoming appointments

### 📅 Appointments App
- Patients can book, reschedule, or cancel appointments
- Doctors can view their scheduled appointments
- Appointment date & time validation
- Integration with email notifications (optional)

### 🔔 Notifications (Upcoming)
- Appointment booking/cancel confirmation via email or in-app alert

---

## 🧰 Tech Stack

| Component | Technology |
|------------|-------------|
| **Backend** | Django 5.x |
| **Frontend** | Django Templates + Bootstrap 5 |
| **Database** | SQLite (can be replaced with PostgreSQL/MySQL) |
| **Authentication** | Django built-in auth system |
| **Deployment** | Any cloud (Heroku, AWS, or DigitalOcean) |

---

## 🏗️ Project Structure

```
doctor_appointment/
├── accounts/
│   ├── templates/accounts/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── register.html
│   │   └── dashboard.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── doctors/
│   ├── templates/doctors/
│   │   ├── doctor_list.html
│   │   ├── doctor_detail.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── appointments/
│   ├── templates/appointments/
│   │   ├── appointment_list.html
│   │   ├── book_appointment.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── static/
│   └── css/
│       └── styles.css
│
├── doctor_appointment/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── manage.py
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/zainchodry/doctor-appointment-django.git
cd doctor-appointment-django
```

### 2️⃣ Create and Activate Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Create Superuser (Admin Access)
```bash
python manage.py createsuperuser
```

### 6️⃣ Run the Server
```bash
python manage.py runserver
```

Now open the app in your browser:  
👉 **http://127.0.0.1:8000/**

---

## 🌐 URLs

| URL | Description |
|------|-------------|
| `/` | Home page |
| `/accounts/register/` | Register new user |
| `/accounts/login/` | Login user |
| `/accounts/dashboard/` | Role-based dashboard |
| `/doctors/` | List of all doctors |
| `/appointments/book/<doctor_id>/` | Book appointment with doctor |

---

## 🧩 Default Roles
| Role | Description |
|------|--------------|
| **Doctor** | Can manage profile, view appointments |
| **Patient** | Can book appointments with doctors |

---

## 📸 Screenshots

### 🔹 Login Page
User can log in using their email and password.

### 🔹 Dashboard
Dynamic dashboard displays links based on user role (doctor/patient).

### 🔹 Doctor List
Patients can browse doctors and book appointments.

### 🔹 Appointment Booking
Select date, time, and confirm booking.

---

## 📦 Requirements

Create a `requirements.txt` file with the following content:
```
Django>=5.0
bootstrap5
```
(Optional: `django-crispy-forms` if you want better styled forms.)

---

## 🧑‍💻 Author
**Zain Choudry**  
Backend Developer | Django Specialist  
📧 Email: razzaqzain546@gmail.com  

---

## 📜 License
This project is licensed under the **MIT License** — feel free to modify and use it for learning or commercial purposes.
