# Gradebook CLI

This is a command-line mini project **Gradebook Management System** built with Python.  
It allows adding students and courses, enrolling students, assigning grades, and calculating averages or GPA.  
Developed as **Homework 2 – Python**, following modular, PEP 8–compliant, and test-driven design.

---

## Project Structure

```
gradebook/
├── gradebook/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── service.py
│   ├── storage.py
│   └── scripts/
│       └── seed.py
├── tests/
│   ├── __init__.py
│   └── test_service.py
├── data/
│   └── gradebook.json      ← created automatically after seeding
├── logs/
│   └── gradebook.log       ← created automatically after first run
└── README.md
```

---

## Setup Instructions

### 1. Create a virtual environment

From the **project root** (outer `gradebook` folder):

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 2. (Optional) Install testing tools

If you wish to run tests:
```bash
pip install pytest
```

---

## Generate Sample Data

A seed script is provided to populate 2–3 students, 2 courses, enrollments, and grades.

Run it from the project root:

```bash
python -m gradebook.scripts.seed
```

✅ Expected output:
```
✅ Sample data created and saved to data/gradebook.json
```

After running, check `data/gradebook.json` — it should contain your sample gradebook.

---

## CLI Usage

The CLI tool is implemented in `main.py` using `argparse`.

Run the CLI from the project root as:

```bash
python -m gradebook.main <command> [options]
```

### Available Commands

| Command | Description |
|----------|--------------|
| `add-student` | Add a new student |
| `add-course` | Add a new course |
| `enroll` | Enroll a student in a course |
| `add-grade` | Add a grade for a student’s course |
| `list` | List students, courses, or enrollments |
| `avg` | Compute a student’s course average |
| `gpa` | Compute a student’s overall GPA |

---

### 🔹 Examples

**Add a student**
```bash
python -m gradebook.main add-student --name "Tringa Desku"
```
_Output:_  
`Added student [1] Tringa Desku`

**Add a course**
```bash
python -m gradebook.main add-course --code CS123 --title "Python"
```
_Output:_  
`Added course CS123 – Python`

**Enroll a student**
```bash
python -m gradebook.main enroll --student-id 1 --course CS123
```
_Output:_  
`Enrolled student 1 to CS123`

**Add a grade**
```bash
python -m gradebook.main add-grade --student-id 1 --course CS123 --grade 95
```
_Output:_  
`Added grade 95.0 for student 1 in CS123`

**List students**
```bash
python -m gradebook.main list students
```
_Output:_  
```
[1] Tringa Desku
[2] Adea Berisha
[3] Merjeme Bajrami
```

**Compute course average**
```bash
python -m gradebook.main avg --student-id 1 --course CS123
```
_Output:_  
`Average: 91.50`

**Compute GPA**
```bash
python -m gradebook.main gpa --student-id 1
```
_Output:_  
`GPA: 89.75`

---

## Running Tests

To verify functionality:

```bash
python -m unittest -v
```

✅ Expected output:
```
test_add_student ... ok
test_add_grade_and_compute_average ... ok
test_add_grade_without_enrollment_raises ... ok
----------------------------------------------------------------------
Ran 3 tests in 0.002s
OK
```

---

## Design Decisions & Limitations

**Design Decisions**
- **Pure functions:** Business logic (`service.py`) operates purely on data dictionaries for testability.
- **Simple storage:** Data is saved as JSON for readability and portability (`storage.py`).
- **Logging:** Minimal INFO/ERROR logging is implemented for persistence operations and CLI errors.
- **Validation:** All inputs (names, codes, grades) are validated, raising `ValueError` when invalid.
- **CLI structure:** Uses `argparse` for subcommands to keep interface consistent and extendable.

**Limitations**
- Data is stored in a single JSON file — not suitable for concurrent access.
- No user authentication or file locking.
- GPA calculation uses simple mean of course averages (no weighted credit system).
- CLI output is text-only; no GUI or web interface.
- Error handling and edge cases are simplified for assignment purposes.

---

## License

This project is for educational use only (Homework 2 – Python).
