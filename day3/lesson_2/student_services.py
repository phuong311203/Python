from student import Student


def calc_avg_score(students: list[Student]) -> float:
    if not students:
        return 0.0
    total_score = sum(student.score for student in students)
    return total_score / len(students)


def find_top_student(students: list[Student]) -> Student | None:
    if not students:
        return None
    return max(students, key=lambda student: student.score)


def filter_failed(students: list[Student]) -> list[Student]:
    return [student for student in students if not student.is_passed()]
