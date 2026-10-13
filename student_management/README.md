# Student Management System

A web-based Student Management System developed using Python, Django, MySQL, HTML, and CSS.

## Project Overview

This application helps authorized users manage student records efficiently.

It provides features for adding, viewing, updating, deleting, searching, and filtering student information.

## Technologies Used

- Python
- Django
- MySQL
- HTML
- CSS
- Git and GitHub

## Features

- User Login and Logout
- Student Registration
- View Student Records
- Edit Student Details
- Delete Student Records
- Search Students by Name or Roll Number
- Filter Students by Department and Year
- Pagination
- Dashboard Statistics
- Form Validation
- Django Admin Panel

## Database

MySQL is used to store student information.

Each student record contains:

- Name
- Roll Number
- Email
- Department
- Year

## Installation

1. Clone the repository.

2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment.

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file with the required Django and MySQL configuration.

6. Create the MySQL database and apply migrations:

   ```bash
   python manage.py migrate
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

## Author

Venkata Rama Chandra Reddy