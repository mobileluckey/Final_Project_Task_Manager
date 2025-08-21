# Task Manager CLI

A simple **command-line task manager** built in Python with SQLite for persistence.  
The app supports adding, listing, updating, and deleting tasks, with due dates, priorities, and statuses.

---

## Features
- Add, list, update, and delete tasks  
- Track due dates and priorities  
- Mark tasks as done  
- SQLite database backend  
- Unit + integration tests (✅ all tests passing)  
- Layered architecture: CLI → Models → Database

---

## Project Structure

---

## Demo Video  
🎥 Watch the project demo on YouTube:  
👉 [Final Project – Task Manager CLI Demo](https://youtu.be/Dg9Wop85Riw)

---

## Slides  
📑 Slides are available as a PDF:  
👉 [Download Slides (PDF)](slides/FinalProject_TaskManager_Slides.pdf)

---

## Installation
```bash
# Clone the repository
git clone https://github.com/mobileluckey/FinalProject_Task_Manager.git
cd FinalProject_Task_Manager

# Create virtual environment
python -m venv .venv
source .venv/bin/activate   # (Linux/Mac)
.venv\Scripts\activate      # (Windows)

# Install dependencies (none outside stdlib, but good practice)
pip install -r requirements.txt

# Initialize database
python -m app.cli init-db

# Add a task
python -m app.cli add "Finish final report" --due 2025-08-20 --priority 2

# List tasks
python -m app.cli list

# Mark task as done
python -m app.cli done TASK_ID

# Delete a task
python -m app.cli del TASK_ID

Testing
pytest -q
