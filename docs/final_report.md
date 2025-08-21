# Final Project Report — Task Manager
**Date:** 2025-08-20

## 1. Project Overview
This project delivers a minimal Task Manager with three core features (create, list, complete/delete) and a summary report.

## 2. System Design & Architecture
- Language: Python 3.10+
- Storage: SQLite (local file)
- Architecture: Layered modules (db, models, cli)
- Rationale: Simple, portable, minimal dependencies

## 3. UML Models
- See `docs/uml_use_case.mmd`, `uml_class.mmd`, `uml_sequence.mmd`, `uml_deployment.mmd` (Mermaid).

## 4. Development Process (Agile/UP)
- Mini-iterations: Requirements → DB schema → CLI → Tests → Docs
- Daily stand-in: Wrote and validated acceptance criteria first.
- Peer review: Self-review checklist + linting

## 5. Testing Methodologies
- Unit tests (pytest): CRUD operations and summary counts
- Manual tests: CLI flows

## 6. Challenges & Lessons
- Challenge: Initial CLI argument validation and date parsing.
- Fix: Centralized date validation and added acceptance criteria.
- Lesson: Keep requirements testable; design mirrors file structure.

## 7. Future Work
- Add tags and priorities
- CSV export
- Basic TUI

## 8. References
- Python `sqlite3` docs
- Mermaid UML syntax documentation
