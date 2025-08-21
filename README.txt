
Task Manager CLI
=================

A simple and lightweight Command-Line Task Manager built in Python. It helps organize tasks by allowing you to add, list, update, and delete them, with persistent storage in an SQLite database.

------------------------------------------------------------
Features
------------------------------------------------------------
- Add tasks with title, due date, and priority
- List tasks by ID, priority, and status
- Mark tasks as done
- Delete tasks by ID
- Generate reports of open vs completed tasks
- SQLite database persistence
- Fully tested with unit and integration tests (✅ 4 tests passed)

------------------------------------------------------------
Tech Stack
------------------------------------------------------------
- Python 3
- argparse – for CLI argument parsing
- SQLite3 – lightweight database storage
- unittest – for testing
- Mermaid diagrams – for planning (use case, class, sequence diagrams)
- GitHub – version control

------------------------------------------------------------
Project Structure
------------------------------------------------------------
FinalProject_TaskManager/
│
├── app/
│   ├── cli.py        # Command-line interface logic
│   ├── models.py     # Database functions (CRUD operations)
│   ├── db.py         # Database connection and init
│   └── __init__.py
│
├── tests/
│   └── test_tasks.py # Unit and integration tests
│
├── requirements.txt  # Python dependencies
├── README.txt        # This file
└── report.pdf        # Final written report

------------------------------------------------------------
Usage
------------------------------------------------------------
First, install dependencies:
    pip install -r requirements.txt

Initialize the database:
    python -m app.cli init-db

Add a task:
    python -m app.cli add "Finish final report" --due 2025-08-20 --priority 2

List tasks:
    python -m app.cli list

Mark task as done:
    python -m app.cli done 1

Delete task:
    python -m app.cli del 1

Generate a report:
    python -m app.cli report

------------------------------------------------------------
Screenshots
------------------------------------------------------------
- Task listing
- Marking tasks done
- Deleting tasks
- Report generation

------------------------------------------------------------
References
------------------------------------------------------------
- Python official docs: https://docs.python.org/3/
- argparse: https://docs.python.org/3/library/argparse.html
- SQLite: https://www.sqlite.org/docs.html

------------------------------------------------------------
Acknowledgments
------------------------------------------------------------
This project was built for my final course project.
I also used ChatGPT to help organize the report and slides. It was ChatGPT that suggested Mermaid diagrams, which made the design process smoother.
