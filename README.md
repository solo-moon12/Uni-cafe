# Uni Cafe Management System

A Django-based Cafe Management System designed to manage the daily operations of a cafe located within a university environment.

The system is independently operated and provides tools for managing customers, staff, menu items, orders, payments, inventory, and sales reports.

## Features

### User Authentication and Role Management
- User registration and login.
- Role-based access for different staff members.
- Separate dashboards for:
  - Owner
  - Cashier
  - Waiter
  - Kitchen Staff
  - Customer
- User profile management.

### Menu Management
- Create and manage menu categories.
- Add, edit, and view menu items.
- Set item prices and descriptions.
- Manage menu item availability.
- Display menu items to customers.

### Order Management
- Create and manage customer orders.
- Update order information.
- Track order status.
- View order history.
- Kitchen order management.

### Payment Management
- Process customer payments.
- View payment records.
- Generate payment receipts.
- Manage completed transactions.

### Inventory Management
- Manage ingredients and suppliers.
- Record ingredient purchases.
- Monitor available stock.
- View ingredient and purchase information.

### Reports
- View daily sales.
- Monitor revenue.
- Identify popular menu items.
- Track low-stock ingredients.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Version Control:** Git and GitHub
- **Development Environment:** Visual Studio Code

## Project Structure

```text
uni_cafe/
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── cafe_system/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── inventory/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── menu/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── orders/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── payments/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── reports/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   └── base.html
│
├── menu_list/
├── manage.py
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/solo-moon12/Uni-cafe.git
```

### 2. Navigate to the Project Directory

```bash
cd Uni-cafe
```

### 3. Create and Activate a Virtual Environment

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install django python-dotenv
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Django secret key:

```env
DJANGO_SECRET_KEY=your-secret-key
```

Use a new, private secret key for your own installation. Never upload your `.env` file to GitHub.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create an Administrator Account

```bash
python manage.py createsuperuser
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

To access the Django administration panel:

```text
http://127.0.0.1:8000/admin/
```

## Learning Objectives

This project demonstrates practical application of:

- Django project and application architecture.
- Model creation and database relationships.
- CRUD operations.
- Django authentication and authorization.
- Role-based access control.
- Forms and data validation.
- Template inheritance.
- Static file management.
- Database migrations.
- Git and GitHub version control.

## Future Improvements

- Integrate an online payment gateway.
- Improve sales analytics and reporting.
- Add more advanced inventory notifications.
- Improve the user interface and responsiveness.
- finish the UI of other apps and models.
- Deploy the application to a production server.

## Author

**Solomon Mehabew**

Software Engineering Student | Python Developer

GitHub: [@solo-moon12](https://github.com/solo-moon12)

---

*Developed as a practical Django project to demonstrate backend development, database management, and full-stack web development skills.*
