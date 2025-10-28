from .models import Student, Course, Enrollment
"""Service module for gradebook operations (add, list, compute)."""

def add_student(data, name):
    """Add a new student to the gradebook and return the assigned ID."""
    ids = [s["id"] for s in data.get("students", [])]
    next_id = (max(ids) + 1) if ids else 1
    s = Student(next_id, name)
    data["students"].append({"id": s.id, "name": s.name})
    return s.id

def add_course(data, code, title):
    """Add a new course with a unique code and title."""
    if any(c["code"].lower() == code.lower() for c in data["courses"]):
        raise ValueError("Course already exists.")
    c = Course(code, title)
    data["courses"].append({"code": c.code, "title": c.title})

def enroll(data, student_id, course_code):
    """Enroll an existing student in a course if not already enrolled."""
    if not any(s["id"] == student_id for s in data["students"]):
        raise ValueError("Unknown student id.")
    if not any(c["code"].lower() == course_code.lower() for c in data["courses"]):
        raise ValueError("Unknown course code.")
    if any(e["student_id"] == student_id and e["course_code"].lower() == course_code.lower()
           for e in data["enrollments"]):
        return
    e = Enrollment(student_id, course_code)
    data["enrollments"].append({"student_id": e.student_id, "course_code": e.course_code, "grades": e.grades})

def add_grade(data, student_id, course_code, grade):
    # validate grade inline
    if not isinstance(grade, (int, float)):
        raise ValueError("Grade must be a number.")
    if grade < 0 or grade > 100:
        raise ValueError("Grade must be between 0 and 100.")

    for e in data["enrollments"]:
        if e["student_id"] == student_id and e["course_code"].lower() == course_code.lower():
            if "grades" not in e or not isinstance(e["grades"], list):
                e["grades"] = []
            e["grades"].append(float(grade))
            return

    raise ValueError("Student is not enrolled in that course.")


def list_students(data):
    """Return all students sorted alphabetically by name."""
    return sorted(data["students"], key=lambda s: s["name"].lower())

def list_courses(data):
    """Return all courses sorted alphabetically by code."""
    return sorted(data["courses"], key=lambda c: c["code"].lower())

def list_enrollments(data):
    """Return all enrollments sorted by student name and course code."""
    name_by_id = {s["id"]: s["name"] for s in data["students"]}
    return sorted(
        data["enrollments"],
        key=lambda e: (name_by_id.get(e["student_id"], "").lower(), e["course_code"].lower()),
    )

def compute_average(data, student_id, course_code):
    """Compute the average grade for a student's specific course."""
    for e in data["enrollments"]:
        if e["student_id"] == student_id and e["course_code"].lower() == course_code.lower():
            return (sum(e["grades"]) / len(e["grades"])) if e["grades"] else None
    raise ValueError("Student is not enrolled in that course.")

def compute_gpa(data, student_id):
    """Compute the overall GPA (mean of course averages) for a student."""
    avgs = []
    for e in data["enrollments"]:
        if e["student_id"] == student_id and e["grades"]:
            avgs.append(sum(e["grades"]) / len(e["grades"]))
    return (sum(avgs) / len(avgs)) if avgs else None
