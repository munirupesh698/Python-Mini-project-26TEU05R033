HOSPITAL DOCTOR RATING SYSTEM
=============================

Requirements:
- Python 3.x
- No external libraries required

How to run:
1. Extract this ZIP file.
2. Open the extracted folder in VS Code or Command Prompt.
3. Run: python main.py

Features:
- View the list of doctors.
- Submit a 1-to-5-star rating and a comment.
- Allow one rating per patient ID per doctor.
- Calculate average ratings.
- Rank doctors by average rating.
- Mark doctors with fewer than 3 ratings as "New".
- Save ratings in hospital.txt.

Project files:
- main.py      : Main menu and program execution
- ratings.py   : Rating, average, sorting, and file-handling functions
- hospital.txt : Stores submitted ratings

Note:
This is an educational mini project. The patient ID is used to demonstrate
the one-rating-per-person rule; it is not a verified hospital identity system.
