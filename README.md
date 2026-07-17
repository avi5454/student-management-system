# Student Management System

A simple Student Management System built using **Python**, **Flask**, **SQLite**, and **Bootstrap 5**. The application allows users to manage student records through a clean web interface.

---

## Features

- Add a new student
- View all students
- Update student details
- Delete student records
- Success notifications using Flask Flash Messages
- Responsive Bootstrap UI

---

## Technologies Used

- Python
- Flask
- SQLite
- Bootstrap 5
- HTML
- Jinja2

---

## Project Structure

```
student_app/
│
├── app.py
├── database/
│   └── students.db
├── templates/
│   ├── home.html
│   ├── students.html
│   ├── add_student.html
│   └── edit_students.html
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Go to the project directory

```bash
cd student_app
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser and visit

```
http://127.0.0.1:5000
```

---

## Future Improvements

- Search students
- Pagination
- Login Authentication
- REST API
- Better Form Validation

---

## Author

Avi Gupta