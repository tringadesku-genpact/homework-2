class Student:
    """Represents a student with an ID and name."""

    def __init__(self, student_id, name):
        """Initialize a student with a numeric ID and validated name."""
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string.")
        self.id = student_id
        self.name = name.strip()

    def __str__(self):
        """Return a readable string representation of the student."""
        return f"[{self.id}] {self.name}"


class Course:
    """Represents a course with a code and title."""

    def __init__(self, code, title):
        """Initialize a course with validated code and title."""
        if not code or not isinstance(code, str):
            raise ValueError("Course code must be a non-empty string.")
        if not title or not isinstance(title, str):
            raise ValueError("Course title must be a non-empty string.")
        self.code = code.strip()
        self.title = title.strip()

    def __str__(self):
        """Return a readable string representation of the course."""
        return f"{self.code} – {self.title}"


class Enrollment:
    """Represents a student's enrollment in a course with grades."""

    def __init__(self, student_id, course_code):
        """Initialize an enrollment with a student ID and course code."""
        if not course_code or not isinstance(course_code, str):
            raise ValueError("Course code must be a non-empty string.")
        self.student_id = student_id
        self.course_code = course_code.strip()
        self.grades = []

    def add_grade(self, grade):
        """Add a numeric grade (0–100) to the enrollment."""
        if not isinstance(grade, (int, float)):
            raise ValueError("Grade must be a number.")
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.grades.append(float(grade))

    def __str__(self):
        """Return a readable string representation of the enrollment."""
        return f"Enrollment(student={self.student_id}, course={self.course_code}, grades={self.grades})"
