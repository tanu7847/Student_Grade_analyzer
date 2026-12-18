"""Student Marks Analyzer & Academic Performance Reporter."""

from typing import Any


PASS_MARK = 40.0


def calculate_grade(average: float, passed_all_subjects: bool) -> str:
    """Determine letter grade based on average marks and pass/fail status."""
    if not passed_all_subjects:
        return "F"
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"


def analyze_student(student_name: str, marks: list[float], subjects: list[str]) -> dict[str, Any]:
    """Calculate total, average, subject-wise status, grade, and overall status."""
    total: float = sum(marks)
    average: float = total / len(marks) if marks else 0.0

    subject_breakdown: dict[str, dict[str, Any]] = {}
    passed_all_subjects: bool = True

    for subject, score in zip(subjects, marks):
        is_pass = score >= PASS_MARK
        if not is_pass:
            passed_all_subjects = False
        subject_breakdown[subject] = {
            "score": score,
            "status": "PASS" if is_pass else "FAIL",
        }

    grade: str = calculate_grade(average, passed_all_subjects)
    overall_status: str = "PASS" if passed_all_subjects and average >= PASS_MARK else "FAIL"

    return {
        "name": student_name,
        "subjects": subject_breakdown,
        "total": round(total, 2),
        "max_total": len(marks) * 100,
        "average": round(average, 2),
        "grade": grade,
        "status": overall_status,
    }


def print_report(report: dict[str, Any]) -> None:
    """Display a formatted performance report for a single student."""
    print("=" * 52)
    print(f"Student Name : {report['name']}")
    print(f"Status       : {report['status']}  |  Grade: {report['grade']}")
    print(f"Total Marks  : {report['total']} / {report['max_total']}")
    print(f"Average      : {report['average']}%")
    print("-" * 52)
    print(f"{'Subject':<20} {'Marks':>8} {'Result':>10}")
    print("-" * 52)

    for subject, details in report["subjects"].items():
        print(f"{subject:<20} {details['score']:>8.1f} {details['status']:>10}")
    print("=" * 52)


def collect_student_input(subjects: list[str]) -> tuple[str, list[float]]:
    """Collect student name and validated subject marks from CLI input."""
    name = input("Enter student name: ").strip() or "Unnamed Student"
    marks: list[float] = []

    for subject in subjects:
        while True:
            raw = input(f"Enter marks for {subject} (0-100): ").strip()
            try:
                score = float(raw)
                if 0 <= score <= 100:
                    marks.append(score)
                    break
                print("Please enter a value between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a numeric score.")

    return name, marks


def print_class_summary(reports: list[dict[str, Any]]) -> None:
    """Print class-level statistics across all analyzed students."""
    if not reports:
        return

    class_avg = sum(r["average"] for r in reports) / len(reports)
    pass_count = sum(1 for r in reports if r["status"] == "PASS")
    top_student = max(reports, key=lambda r: r["average"])

    print("\nCLASS SUMMARY")
    print(f"Total Students : {len(reports)}")
    print(f"Passed         : {pass_count} | Failed: {len(reports) - pass_count}")
    print(f"Class Average  : {class_avg:.2f}%")
    print(f"Top Performer  : {top_student['name']} ({top_student['average']}%)")


def main(interactive: bool = False) -> None:
    subjects: list[str] = ["Mathematics", "Physics", "Chemistry", "Computer Science", "English"]

    # Sample dataset (lists & dictionaries) for quick runs in Colab or VS Code
    records: list[dict[str, Any]] = [
        {"name": "Aarav Kulkarni", "marks": [92.0, 88.5, 85.0, 96.0, 84.0]},
        {"name": "Diya Deshmukh", "marks": [74.0, 69.0, 78.5, 81.0, 72.0]},
        {"name": "Rohan Joshi", "marks": [55.0, 34.0, 62.0, 58.0, 60.0]},
    ]

    if interactive:
        count = int(input("How many students do you want to enter? "))
        records = []
        for _ in range(count):
            name, marks = collect_student_input(subjects)
            records.append({"name": name, "marks": marks})

    reports: list[dict[str, Any]] = []
    for record in records:
        report = analyze_student(record["name"], record["marks"], subjects)
        reports.append(report)
        print_report(report)

    print_class_summary(reports)


if __name__ == "__main__":
    # Set interactive=True to type marks manually in VS Code terminal
    main(interactive=False)





