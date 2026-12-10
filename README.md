# Expense Tracker

A simple command-line application in Python for tracking personal expenses. Expenses are saved to a JSON file, so they persist between runs.

## Features

- Add an expense with amount, category and description (the date is set automatically)
- Remove an expense from the list
- Filter expenses by category
- Filter expenses by month
- Report: total, number of expenses, average, totals per category and the top 3 expenses

## Tech stack

- Python 3.12+
- Standard library only (`json`, `datetime`)

## Getting started

```bash
git clone https://github.com/kubalebiedz31-hue/expense-tracker.git
cd expense-tracker
python main.py
```

Choose an option from the menu by typing its number. Your expenses are stored in `expenses.json` in the same folder; the file is created on the first save and is not tracked by git.

## Project status

A personal learning project.
