from student import Student


def load_students_from_file(filename: str) -> list[Student]:
    students: list[Student] = []

    with open(filename, "r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.strip()

            if not line:
                continue

            if line.lower() == "tên,tuổi,điểm":
                continue

            parts = [part.strip() for part in line.split(",")]

            if len(parts) != 3:
                print(
                    f"[CẢNH BÁO] Dòng {line_number} sai format (cần 3 cột): {raw_line.rstrip()}"
                )
                continue

            name_str, age_str, score_str = parts

            try:
                age = int(age_str)
                score = float(score_str)
            except ValueError:
                print(
                    f"[CẢNH BÁO] Dòng {line_number} không parse được tuổi/điểm: {raw_line.rstrip()}"
                )
                continue

            students.append(Student(name=name_str, age=age, score=score))

    return students
