# Employee Leave Management System

## Project Overview

Employee Leave Management System is a Django-based web application that allows administrators to manage employees and leave requests efficiently. Employees can log in, apply for leave, and view their leave history, while administrators can manage employees and approve or reject leave requests.

The project also provides REST APIs using Django REST Framework for employee and leave management.

---

## Features

### Admin

- Login
- Dashboard
- Add Employee
- Update Employee
- Delete Employee
- Search Employees
- View Leave Requests
- Approve Leave
- Reject Leave
- View Leave Statistics

### Employee

- Login
- Dashboard
- Apply Leave
- View My Leaves
- Leave Status Tracking

### REST APIs

#### Employee APIs

- GET All Employees
- GET Employee By ID
- POST Register Employee
- PUT Update Employee
- DELETE Employee

#### Leave APIs

- GET All Leaves
- GET Leave By ID
- POST Apply Leave
- PUT Approve Leave
- PUT Reject Leave

---
# Project Screenshots

## Login

![Login](screenshots/login.png)

---

## Dashboard

![Dashboard](screenshots/dashboard.png)

---

## Employee List

![Employee List](screenshots/employee_list.png)

---

## Add Employee

![Add Employee](screenshots/add_employee.png)

---

## Leave List

![Leave List](screenshots/leave_list.png)

---

## Apply Leave

![Apply Leave](screenshots/apply_leave.png)

---

## My Leaves

![My Leaves](screenshots/my_leaves.png)

---

<!-- ## Employee API

![Employee API](screenshots/employee_api.png)

---

## Leave API

 -->

---

## ER Diagram

![ER Diagram](screenshots/ER_Diagram.png)

---

## Technologies Used

- Python
- Django
- Django REST Framework
- MySQL
- HTML
- Bootstrap 5
- CSS
- JavaScript
- Postman

---

## Database

- MySQL

Tables

- auth_user
- employees_employee
- leaves_leave

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create virtual environment

```bash
python -m venv my_venv
```

Activate virtual environment

Windows

```bash
my_venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
python manage.py migrate
```

Start server

```bash
python manage.py runserver
```

---

## Project Structure

```
EmployeeLeaveManagementSystemV2/

accounts/
dashboard/
employees/
leaves/
templates/

manage.py
requirements.txt
README.md
```

---

## API Endpoints

### Employee

| Method | Endpoint |
|---------|-----------|
| GET | /employees/api/ |
| GET | /employees/api/<id>/ |
| POST | /employees/api/register/ |
| PUT | /employees/api/update/<id>/ |
| DELETE | /employees/api/delete/<id>/ |

### Leave

| Method | Endpoint |
|---------|-----------|
| GET | /leaves/api/ |
| GET | /leaves/api/<id>/ |
| POST | /leaves/api/apply/ |
| PUT | /leaves/api/approve/<id>/ |
| PUT | /leaves/api/reject/<id>/ |

---

## Future Enhancements

- Email Notification
- Leave Balance Management
- Token Authentication
- Employee Profile Picture
- Pagination
- Reports
- Charts and Analytics

---

## Author

Prajakta Jagtap