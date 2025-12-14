from datetime import datetime

from task_service import (
    add_task,
    get_overdue_tasks,
    load_tasks,
    mark_task_done,
    save_tasks,
)


def print_menu() -> None:
    print("\n===== TO-DO LIST =====")
    print("1. Xem tất cả task")
    print("2. Xem các task quá hạn")
    print("3. Thêm task mới")
    print("4. Đánh dấu task là done")
    print("5. Thoát")


def show_all(tasks) -> None:
    if not tasks:
        print("(Chưa có task nào)")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")


def main() -> None:
    filename = "tasks.txt"

    try:
        tasks = load_tasks(filename)
    except FileNotFoundError:
        print("File không tồn tại. Sẽ tạo mới khi bạn thêm task và lưu.")
        tasks = []
    except Exception as e:
        print(f"Có lỗi xảy ra khi đọc file: {e}")
        tasks = []

    while True:
        print_menu()
        choice = input("Chọn: ").strip()

        if choice == "1":
            show_all(tasks)

        elif choice == "2":
            now = datetime.now()
            overdue = get_overdue_tasks(tasks, now)
            if not overdue:
                print("(Không có task quá hạn)")
            else:
                for task in overdue:
                    print(task)

        elif choice == "3":
            description = input("Nhập mô tả: ").strip()
            due_str = input("Nhập ngày hạn (YYYY-MM-DD): ").strip()

            ok = add_task(tasks, description, due_str)
            if not ok:
                print("Ngày sai format. Vui lòng nhập đúng dạng YYYY-MM-DD.")
                continue

            try:
                save_tasks(filename, tasks)
                print("Đã thêm task và lưu file.")
            except Exception as e:
                print(f"Có lỗi xảy ra khi lưu file: {e}")

        elif choice == "4":
            if not tasks:
                print("(Chưa có task nào để đánh dấu)")
                continue

            print("Danh sách task:")
            show_all(tasks)

            raw_index = input("Nhập số thứ tự task cần đánh dấu done: ").strip()

            try:
                index = int(raw_index)
            except ValueError:
                print("Bạn phải nhập một số nguyên hợp lệ.")
                continue

            if not mark_task_done(tasks, index):
                print("Số thứ tự không hợp lệ.")
                continue

            try:
                save_tasks(filename, tasks)
                print("Đã đánh dấu done và lưu file.")
            except Exception as e:
                print(f"Có lỗi xảy ra khi lưu file: {e}")

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn 1-5.")


if __name__ == "__main__":
    main()
