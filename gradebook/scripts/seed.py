"""
Populate sample data for the Gradebook project.
Creates students, courses, enrollments, and grades, then saves to data/gradebook.json.
"""

import os
from gradebook.storage import save_data
from gradebook import service

def main():
    data = {"students": [], "courses": [], "enrollments": []}

    # Students
    sid1 = service.add_student(data, "Tringa Desku")
    sid2 = service.add_student(data, "Adea Berisha")
    sid3 = service.add_student(data, "Merjeme Bajrami")

    # Courses
    service.add_course(data, "CS123", "Python")
    service.add_course(data, "CS162", "PostgreSQL")

    # Enrollments
    service.enroll(data, sid1, "CS123")
    service.enroll(data, sid1, "CS162")
    service.enroll(data, sid2, "CS123")
    service.enroll(data, sid3, "CS162")

    # Grades
    service.add_grade(data, sid1, "CS123", 95)
    service.add_grade(data, sid1, "CS123", 88)
    service.add_grade(data, sid1, "CS162", 91)
    service.add_grade(data, sid2, "CS123", 76)
    service.add_grade(data, sid3, "CS162", 89)

    # Save
    os.makedirs("data", exist_ok=True)
    save_data(data)
    print("✅ Sample data was created and saved to data/gradebook.json")

if __name__ == "__main__":
    main()
