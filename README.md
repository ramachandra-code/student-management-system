# Student Management System
Student Management System is a web application developed using Django and MySQL to manage student information.

## Features
- Add new student details
- View student records
- Update student information
- Delete student records
- Store student details in a MySQL database

## Technologies Used
- Python
- Django
- MySQL
- HTML
- CSS
- JavaScript

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/ramachandra-code/student-management-system.git
   ```
2. Open the project folder.
3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
4. Activate it:
   ```bash
   venv\Scripts\activate
   ```
5. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```
6. Configure your MySQL database.
7. Run migrations:
   ```bash
   python manage.py migrate
   ```
8. Start the server:
   ```bash
   python manage.py runserver
   ```
9. Open `http://127.0.0.1:8000/` in your browser.
