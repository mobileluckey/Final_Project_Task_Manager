# Requirements Document — Task Manager

## Purpose
A minimal task manager that helps a single user track tasks, due dates, and completion status.

## Users
- Single-user (local desktop)

## Core Features (MUST)
1. Create a task with title and optional due date.
2. List tasks by status (all/open/done).
3. Mark task as done and delete task.

## Non-Functional Requirements
- CLI operations must complete in < 1s on a typical laptop.
- Data persisted in a local SQLite file.
- Cross-platform: Windows/Mac/Linux with Python 3.10+.

## Acceptance Criteria (Testable)
- Adding a task stores a row in SQLite (verified via `list`).
- Marking done changes status from `open` to `done`.
- Deleting removes the row.
- Summary shows counts for total/open/done.

## Assumptions
- No authentication (single user).
- No concurrency requirements.
