# Employee Leave Management System

## Project Overview

Employee Leave Management System is a web-based application developed using Python, Flask, MySQL, HTML, CSS, and Bootstrap. The system allows employees to submit leave requests and view their leave history through a user-friendly interface.

This project demonstrates the integration of frontend development, backend development, and database management in a real-world business application.

---

## Features

* Apply for leave through a web form
* Store leave requests in MySQL database
* View complete leave history
* Professional and responsive user interface
* Navigation between pages
* Dynamic data rendering using Flask templates
* Real-time database integration
* Employee leave record management

---

## Technologies Used

### Frontend

* HTML5
* CSS3

### Backend

* Python
* Flask

### Database

* MySQL

### Tools

* VS Code
* MySQL Workbench
* Git
* GitHub

---

## Project Structure

```text
leave-management-system/

│
├── app.py
├── database.py
│
├── templates/
│   ├── index.html
│   ├── apply_leave.html
│   └── leave_history.html
│
├── static/
│   └── style.css
│
├── requirements.txt
│
└── README.md
```

---

## Database Schema

### Database

```sql
CREATE DATABASE leave_management;
```

### Table

```sql
CREATE TABLE leaves(
    leave_id INT PRIMARY KEY AUTO_INCREMENT,
    employee_name VARCHAR(100),
    leave_type VARCHAR(50),
    start_date DATE,
    end_date DATE,
    reason TEXT
);
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
```

### Navigate to Project

```bash
cd leave-management-system
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

---

## Application Workflow

1. Employee opens the application.
2. Employee submits a leave request.
3. Flask processes the request.
4. Data is stored in MySQL database.
5. Leave history is displayed on the website.
6. Users can view all leave records through the history page.

---

## Learning Outcomes

* Flask Routing
* Form Handling
* Database Connectivity
* CRUD Operations
* SQL Integration
* Frontend and Backend Communication
* Dynamic Web Development
* Real-World Project Development

---

## Future Enhancements

* User Authentication
* Employee Login System
* Admin Dashboard
* Leave Approval and Rejection Module
* Leave Status Tracking
* Search and Filter Functionality
* Email Notifications
* Analytics Dashboard

---

## Author

Mahesh

Python Developer | SQL Developer | Web Development Enthusiast
