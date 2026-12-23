# Django Point of Sale (POS) System

# Pharmacy Point of Sale System

A web-based Pharmacy POS system built with Django and Tailwind CSS.

## Dashboard Preview

![Pharmacy Dashboard](docs/images/dashboard.png)

A modern, web-based Point of Sale (POS) system built with **Django** and **Tailwind CSS**, designed to simplify sales transactions, inventory management, and business operations.

## Project Overview

The Django POS System is designed to help businesses manage daily sales, track products, monitor stock levels, and maintain accurate transaction records through an intuitive and responsive interface.

The system combines Django's powerful backend capabilities with Tailwind CSS to deliver a clean, accessible, and responsive user experience.

## Key Features

- **Dashboard:** Overview of sales performance and business activities.
- **Point of Sale:** Process customer purchases and generate sales transactions.
- **Product Management:** Add, edit, view, and manage products.
- **Inventory Management:** Monitor available stock and product quantities.
- **Sales Management:** View and manage sales records.
- **Transaction History:** Track previous transactions.
- **Responsive Interface:** Access the system across desktop, tablet, and mobile devices.
- **User Authentication:** Secure access to system functionality.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Backend web framework |
| Tailwind CSS | Frontend styling |
| HTML5 | Page structure |
| JavaScript | Frontend interactions |
| SQLite / PostgreSQL | Database (depending on configuration) |
| Git & GitHub | Version control |

## System Screenshots

Screenshots of the application are available below.

### Dashboard

![POS Dashboard](docs/images/dashboard.png)

### Point of Sale Interface

![POS Interface](docs/images/pos.png)

### Product Management

![Product Management](docs/images/products.png)

> Replace the example screenshot paths with your actual image filenames.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file and configure your application settings, including the Django secret key and database credentials.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open the application at:

`http://127.0.0.1:8000/`

## Project Structure

```text
django-pos/
│
├── manage.py
├── requirements.txt
├── config/
├── apps/
├── templates/
├── static/
├── media/
├── docs/
│   └── images/
└── venv/
```

*The structure above is illustrative; adapt it to your actual Django project.*

## Future Improvements

- Advanced sales analytics and reporting.
- Barcode scanning integration.
- Receipt printing.
- Customer management.
- Supplier and purchase management.
- Multiple payment methods.
- Role-based permissions.
- Exportable sales reports.

## Project Status

**Development / Portfolio Project**

This project demonstrates the application of Django backend development and Tailwind CSS interface design in building a practical business management solution.

## Author

**Jonathan Mutinda**

Software Developer | UI/UX Designer

GitHub: [github.com/jonathanmutinda](https://github.com/jonathanmutinda)

---

*Built with Django and Tailwind CSS.*