# README.md


# Short.ly — Smart URL Shortener Web Application

A modern and production-ready URL Shortener web application built using Django.  
Users can shorten long URLs, generate custom short URLs, manage links from a personal dashboard, track click analytics, and generate QR codes for sharing.

---

# Features

## URL Shortening
- Convert long URLs into short URLs
- Fast URL redirection system
- Duplicate URL prevention

---

## Custom Short URLs
Authenticated users can create custom URLs.

### Example

```text
https://example.com/very/long/url
↓
http://127.0.0.1:8000/mywebsite
````

---

## User Authentication

* User Signup
* User Login
* User Logout
* Protected user dashboard

---

## User Dashboard

Each logged-in user gets a personal dashboard.

Dashboard includes:

* All shortened URLs
* Click tracking analytics
* QR code access
* Custom URLs
* URL creation history

---

## QR Code Generation

* Automatic QR code generation
* QR popup modal
* Easy URL sharing

---

## Click Analytics

Track:

* Total clicks per URL
* User-specific analytics
* Total URLs generated

---

## Copy Short URL

One-click copy functionality for generated short URLs.

---

## Responsive Modern UI

* Responsive SaaS-style design
* Glassmorphism UI
* Gradient buttons
* Mobile-friendly interface
* Reusable templates

---

# Technologies Used

## Backend

* Python
* Django

## Frontend

* HTML5
* CSS3
* JavaScript

## Database

* SQLite

## Libraries

* qrcode
* Pillow

---

# Project Structure

```text
project/
│
├── accounts/
├── shortener/
├── templates/
├── static/
├── media/
├── config/
├── manage.py
└── requirements.txt
```

---

# Installation Guide

## 1. Clone Repository

```bash
git clone https://github.com/BD-Bipin-Desai/Smart-URL-Shortner.git
```

---

## 2. Navigate to Project

```bash
cd django-url-shortener
```

---

## 3. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\\Scripts\\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 6. Create Superuser

```bash
python manage.py createsuperuser
```

---

## 7. Run Development Server

```bash
python manage.py runserver
```

---

## 8. Open Application

```text
http://127.0.0.1:8000
```

---

# Application Features Overview

| Feature             | Status |
| ------------------- | ------ |
| URL Shortening      | ✓      |
| Custom URLs         | ✓      |
| User Authentication | ✓      |
| User Dashboard           | ✓      |
| Click Tracking      | ✓      |
| QR Code Generation  | ✓      |
| Copy URL Feature    | ✓      |
| Responsive UI       | ✓      |

---

# Dashboard Preview

Dashboard includes:

* Total URLs created
* Total clicks analytics
* QR code generation
* User-specific links
* User's URL creation history

---

# Future Improvements

* PostgreSQL support
* REST API
* Email verification
* Password reset
* URL expiration
* Admin analytics panel

---

# Learning Outcomes

This project helped in understanding:

* Django Authentication
* Django ORM
* URL Routing
* Template Inheritance
* QR Code Generation
* Media File Handling
* Responsive UI Design
* Dashboard Analytics
* CRUD Operations
* Production-grade Project Structure

---
