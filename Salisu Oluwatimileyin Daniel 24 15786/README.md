# Task Management API - SEN Assignment

This project implements a RESTful Task Management API, demonstrating the full Software Development Life Cycle (SDLC).

---

## 1. Software Development Life Cycle (SDLC)

### Phase 1: Requirement Analysis
The goal was to create a system to manage tasks. 
- **Functional Requirements:** Users must be able to Create, Read, Update, and Delete (CRUD) tasks.
- **Nomenclature:** The core entity is a `Task` with attributes: `id`, `title`, and `is_completed`.

### Phase 2: System Design
The architecture follows a modular pattern:
- **Models:** Defines the data structure.
- **Routes:** Defines API endpoints (`/tasks`).
- **Logic:** Business rules (e.g., tasks are incomplete by default).

### Phase 3: Implementation
The project is built using:
- **Language:** Python
- **Framework:** Flask
- **Data Format:** JSON

### Phase 4: Testing
Unit tests were implemented in `tests/test_app.py` to validate:
1. API status codes (200, 201).
2. Data integrity (matching the nomenclature).
3. Logic (default status of tasks).

### Phase 5: Deployment & Maintenance
The project is version-controlled using Git and hosted on GitHub. Future maintenance would involve adding a persistent database (SQLite).

---

## 2. Project Structure


```text
Task-Management-SDLC/
├── app/
│   ├── __init__.py      # App factory
│   ├── models.py       # Task nomenclature
│   └── routes.py       # Endpoint logic
├── tests/
│   └── test_app.py     # SDLC Testing phase
├── .gitignore          # Deployment cleanup
├── requirements.txt    # Dependencies
├── README.md           # Documentation
└── run.py              # Entry point
