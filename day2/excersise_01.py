# Danh sách học viên (list các tuple)
students = [
    ("SV01", "Nguyen Van A", 20),
    ("SV02", "Tran Thi B", 21),
    ("SV03", "Le Van C", 19),
]

# Dict lưu điểm từng môn cho từng sinh viên
scores = {
    "SV01": {"math": 8.0, "python": 7.5},
    "SV02": {"math": 6.5, "python": 8.5},
    "SV03": {"math": 9.0, "python": 9.5},
}

# Set các môn học hiện có
courses = {"math", "python"}

# a a. Dùng vòng lặp + unpacking tuple để in ra danh sách học viên theo format
#     ```text
#         SV01 - Nguyen Van A (20)
#         SV02 - Tran Thi B (21)
#         ...
for student_id, name, age in students:
    print(f"{student_id} - {name} ({age})")

# b Tạo một list mới `python_scores` chỉ chứa tuple `(student_id, name, python_score)`
python_scores = []

for student_id, name, age in students:
    python_score = scores[student_id]["python"]
    python_scores.append((student_id, name, python_score))
print(python_scores)


# c Tìm học viên có điểm Python cao nhất từ `python_scores` và in ra: `Top Python: <name> - <score>`
top_student = python_scores[0]
for info in python_scores[1:]:
    if info[2] > top_student[2]:
        top_student = info


_, top_name, top_score = top_student
print(f"Top Python: {top_name} - {top_score}")



#d Thêm môn mới `"database"` vào `courses` (dùng set) và gán tạm điểm `database = 0` cho tất cả sinh viên trong `scores`
courses.add("database")

for student_id in scores:
    scores[student_id]["database"] = 0

print(courses)
print(scores)
