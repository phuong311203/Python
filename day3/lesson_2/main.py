from file_utils import load_students_from_file
from student_services import calc_avg_score, find_top_student, filter_failed


def main() -> None:
    filename = input("Nhập tên file điểm sinh viên: ").strip()

    try:
        students = load_students_from_file(filename)

        avg_score = calc_avg_score(students)
        top_student = find_top_student(students)
        failed_students = filter_failed(students)

        print(f"Điểm trung bình lớp: {avg_score:.2f}")

        if top_student is None:
            print("Sinh viên điểm cao nhất: Không có dữ liệu hợp lệ")
        else:
            print(f"Sinh viên điểm cao nhất: {top_student}")

        print("Danh sách sinh viên bị rớt:")
        if not failed_students:
            print("- (Không có)")
        else:
            for student in failed_students:
                print(f"- {student}")

    except FileNotFoundError:
        print("File không tồn tại")
    except Exception as error:
        print(f"Có lỗi xảy ra: {error}")


if __name__ == "__main__":
    main()
