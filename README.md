Expense Tracker

Video Demo: https://youtu.be/RxupWGoHbdQ

Description

Expense Tracker is a command-line application developed using Python for the CS50P Final Project. It helps users manage their personal finances by recording income and expenses, viewing transactions, searching records, deleting transactions, and checking monthly financial summaries.

The application stores transaction records in a CSV file, so the data remains available even after closing and reopening the program.

Features

- Add Income: Record income with an amount, category, and description.
- Add Expenses: Record daily expenses.
- View Transactions: Display all saved transactions.
- Monthly Summary: Calculate total income, total expenses, and remaining balance for a selected month.
- Search Transactions: Find transactions using category or description.
- Delete Transactions: Remove unwanted transaction records.
- Input Validation: Prevent invalid, empty, zero, and negative inputs.
- CSV Storage: Save and load transaction records using a CSV file.

Technologies Used

- Python
- CSV Module
- datetime Module
- pytest

Project Files

- "main.py" – Main application and its functions.
- "test_project.py" – Automated tests using pytest.
- "README.md" – Project documentation.
- "expenses.csv" – Stores transaction records and is created automatically.

How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

  python main.py

How to Run Tests

Install pytest:

  pip install pytest

Run the tests:

  pytest -v

Data Storage

The application uses Python's CSV module to save transactions in "expenses.csv". This allows users to retain their financial records between program sessions.

Author

Aniket Bari

BCA Student | Aspiring Software Developer

GitHub: https://github.com/Aniket-767

LinkedIn: https://linkedin.com/in/aniket-bari-947171334

Course

CS50's Introduction to Programming with Python – Harvard University
