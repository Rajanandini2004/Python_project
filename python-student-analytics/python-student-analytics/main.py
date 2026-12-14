"""Entry point: loads student data and prints an analytics report."""
from pathlib import Path

from analytics import (
    grade_distribution,
    load_students,
    pass_rate,
    subject_stats,
    top_students,
)

DATA_FILE = Path(__file__).parent / "data" / "students.csv"


def print_header(title: str) -> None:
    print("\n" + title)
    print("-" * len(title))


def main() -> None:
    students = load_students(DATA_FILE)
    print(f"Loaded {len(students)} students from {DATA_FILE.name}")

    print_header("Student results")
    print(f"{'Roll':<10}{'Name':<16}{'Total':>7}{'Average':>9}{'Grade':>7}")
    for s in students:
        print(f"{s.roll_no:<10}{s.name:<16}{s.total:>7}{s.average:>9.2f}{s.grade:>7}")

    print_header("Subject statistics")
    print(f"{'Subject':<13}{'Mean':>7}{'Median':>8}{'StdDev':>8}{'Min':>6}{'Max':>6}")
    for subject, st in subject_stats(students).items():
        print(
            f"{subject:<13}{st['mean']:>7.2f}{st['median']:>8.1f}"
            f"{st['stdev']:>8.2f}{st['min']:>6}{st['max']:>6}"
        )

    print_header("Grade distribution")
    for grade, count in grade_distribution(students).items():
        print(f"{grade:<3} {'#' * count} ({count})")

    print_header("Top 3 students")
    for rank, s in enumerate(top_students(students, 3), start=1):
        print(f"{rank}. {s.name} - average {s.average:.2f}")

    print_header("Summary")
    print(f"Pass rate (all subjects >= 40): {pass_rate(students)}%")


if __name__ == "__main__":
    main()
