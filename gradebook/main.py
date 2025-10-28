import argparse
import os
import logging
from gradebook.storage import load_data, save_data
from gradebook import service

"""Command-line interface (CLI) entry point for the Gradebook application."""

# logging setup
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename=os.path.join("logs", "gradebook.log"),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

def parse_grade(text):
    """Validate and parse a grade input.

    Converts the given text to a float and ensures it is between 0 and 100.
    Raises ArgumentTypeError if the input is invalid.
    """
    try:
        g = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError("grade must be a number")
    if not (0 <= g <= 100):
        raise argparse.ArgumentTypeError("grade must be between 0 and 100")
    return g

def main():
    """Main entry function for the Gradebook CLI.

    Defines all subcommands, parses user arguments, delegates to
    service-layer functions, and handles friendly output and logging.
    """
    parser = argparse.ArgumentParser(prog="gradebook", description="Gradebook CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("add-student")
    p1.add_argument("--name", required=True)

    p2 = sub.add_parser("add-course")
    p2.add_argument("--code", required=True)
    p2.add_argument("--title", required=True)

    p3 = sub.add_parser("enroll")
    p3.add_argument("--student-id", type=int, required=True)
    p3.add_argument("--course", required=True)

    p4 = sub.add_parser("add-grade")
    p4.add_argument("--student-id", type=int, required=True)
    p4.add_argument("--course", required=True)
    p4.add_argument("--grade", type=parse_grade, required=True)

    p5 = sub.add_parser("list")
    p5.add_argument("what", choices=["students", "courses", "enrollments"])
    p5.add_argument("--sort", choices=["name", "code"])

    p6 = sub.add_parser("avg")
    p6.add_argument("--student-id", type=int, required=True)
    p6.add_argument("--course", required=True)

    p7 = sub.add_parser("gpa")
    p7.add_argument("--student-id", type=int, required=True)

    args = parser.parse_args()
    data = load_data()

    try:
        if args.cmd == "add-student":
            sid = service.add_student(data, args.name)
            print(f"Added student [{sid}] {args.name}")

        elif args.cmd == "add-course":
            service.add_course(data, args.code, args.title)
            print(f"Added course {args.code} – {args.title}")

        elif args.cmd == "enroll":
            service.enroll(data, args.student_id, args.course)
            print(f"Enrolled student {args.student_id} to {args.course}")

        elif args.cmd == "add-grade":
            service.add_grade(data, args.student_id, args.course, args.grade)
            print(f"Added grade {args.grade} for student {args.student_id} in {args.course}")

        elif args.cmd == "list":
            if args.what == "students":
                rows = service.list_students(data) if (args.sort in [None, "name"]) else data["students"]
                for r in rows:
                    print(f'[{r["id"]}] {r["name"]}')
            elif args.what == "courses":
                rows = service.list_courses(data) if (args.sort in [None, "code"]) else data["courses"]
                for r in rows:
                    print(f'{r["code"]} – {r["title"]}')
            else:
                rows = service.list_enrollments(data)
                for r in rows:
                    print(f'student={r["student_id"]} course={r["course_code"]} grades={r["grades"]}')

        elif args.cmd == "avg":
            avg = service.compute_average(data, args.student_id, args.course)
            print("No grades yet." if avg is None else f"Average: {avg:.2f}")

        elif args.cmd == "gpa":
            gpa = service.compute_gpa(data, args.student_id)
            print("No course averages yet." if gpa is None else f"GPA: {gpa:.2f}")

        save_data(data)

    except ValueError as e:
        logging.error("CLI error: %s", e)
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
