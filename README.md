# Expense Tracker (Python)

## Project Overview

Expense Tracker is a simple menu-driven Python application developed for **Python Programming Internship – Task 4**. It helps users store and manage daily expenses using a CSV file. The application automatically creates the CSV file if it does not exist and provides an easy-to-use console interface.

---

## Features

- Add New Expense
- View All Expenses
- Search Expenses by Category
- Monthly Expense Summary
- Delete Expense by ID
- Automatic CSV File Creation
- Input Validation
- Error Handling
- Menu-Driven Console Application

---

## Technologies Used

- Python 3
- CSV Module
- OS Module
- Datetime Module

---

## Project Structure

```
Expense_Tracker/
│
├── expense_tracker.py
├── expenses.csv
└── README.md
```

---

## How to Run

1. Install Python 3.x or use Pydroid 3.
2. Save all project files in the same folder.
3. Open Terminal or Pydroid 3.
4. Run the following command:

```bash
python expense_tracker.py
```

---

## Menu

```
1. Add Expense
2. View All Expenses
3. Search by Category
4. Monthly Summary
5. Delete Expense by ID
6. Exit
```

---

## Sample CSV Format

| ID | Date | Category | Amount | Description |
|----|------------|----------|--------|-------------|
| 1 | 2026-07-01 | Food | 250 | Lunch |
| 2 | 2026-07-02 | Travel | 750 | Bus Ticket |
| 3 | 2026-07-03 | Books | 450 | Python Book |

---

## Sample Output

```
========================================
          EXPENSE TRACKER
========================================

1. Add Expense
2. View All Expenses
3. Search by Category
4. Monthly Summary
5. Delete Expense by ID
6. Exit

Enter your choice : 1

Expense Added Successfully.
Expense ID : 4
```

---

## Future Improvements

- Edit Expense by ID
- Category-wise Report
- Total Expense Report
- Export Monthly Report
- Graphical User Interface (GUI)

---

## Author

Developed as part of **Python Programming Internship – Task 4**.
