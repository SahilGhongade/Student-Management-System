# Student Management System

A command-line Student Management System written in Python.
Student records are stored in a `students.csv` file.

## Features
- Add a new student (ID, name, age, course, phone)
- Update an existing student
- View all students (opens the CSV file in Excel)
- Delete a student with confirmation
- Input validation (no duplicate IDs, age must be a number)

## Requirements
- Python 3.x
- Windows (the "View students" option uses `os.startfile`)

## How to run
```
python sms.py
```

## Menu
1. Add new student
2. Update student
3. View students
4. Delete student
5. Exit

## Note
Close `students.csv` in Excel before adding, updating or deleting, otherwise the file cannot be saved.