"""Core analytics for student performance records."""
from __future__ import annotations

import csv
from dataclasses import dataclass, field
from pathlib import Path
from statistics import mean, median, pstdev

SUBJECTS = ("Math", "Physics", "Programming", "DBMS", "English")


@dataclass
class Student:
    roll_no: str
    name: str
    marks: dict[str, int] = field(default_factory=dict)

    @property
    def total(self) -> int:
        return sum(self.marks.values())

    @property
    def average(self) -> float:
        return mean(self.marks.values())

    @property
    def grade(self) -> str:
        return letter_grade(self.average)


def letter_grade(score: float) -> str:
    """Map a numeric average to a letter grade."""
    if score >= 90:
        return "A+"
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    if score >= 50:
        return "D"
    return "F"


def load_students(csv_path: Path) -> list[Student]:
    """Read and validate student records from a CSV file."""
    students: list[Student] = []
    with csv_path.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            marks: dict[str, int] = {}
            for subject in SUBJECTS:
                value = int(row[subject])
                if not 0 <= value <= 100:
                    raise ValueError(
                        f"Invalid mark {value} for {row['name']} in {subject}"
                    )
                marks[subject] = value
            students.append(Student(row["roll_no"], row["name"], marks))
    return students


def subject_stats(students: list[Student]) -> dict[str, dict[str, float]]:
    """Mean, median, standard deviation, min and max for each subject."""
    stats: dict[str, dict[str, float]] = {}
    for subject in SUBJECTS:
        scores = [s.marks[subject] for s in students]
        stats[subject] = {
            "mean": round(mean(scores), 2),
            "median": median(scores),
            "stdev": round(pstdev(scores), 2),
            "min": min(scores),
            "max": max(scores),
        }
    return stats


def grade_distribution(students: list[Student]) -> dict[str, int]:
    dist = {g: 0 for g in ("A+", "A", "B", "C", "D", "F")}
    for s in students:
        dist[s.grade] += 1
    return dist


def top_students(students: list[Student], n: int = 3) -> list[Student]:
    return sorted(students, key=lambda s: s.average, reverse=True)[:n]


def pass_rate(students: list[Student], pass_mark: int = 40) -> float:
    """Percentage of students who scored at least pass_mark in every subject."""
    if not students:
        return 0.0
    passed = sum(1 for s in students if all(m >= pass_mark for m in s.marks.values()))
    return round(100 * passed / len(students), 1)
