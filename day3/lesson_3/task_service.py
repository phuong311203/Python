from datetime import datetime
from models import Task

_DATE_FORMAT = "%Y-%m-%d"
_ALLOWED_STATUS = {"todo", "done"}


def parse_due_date(due_str: str) -> datetime | None:
    try:
        return datetime.strptime(due_str, _DATE_FORMAT)
    except ValueError:
        return None


def load_tasks(filename: str) -> list[Task]:
    tasks: list[Task] = []

    with open(filename, "r", encoding="utf-8") as file:
        for line_no, raw_line in enumerate(file, start=1):
            line = raw_line.strip()

            # Bỏ qua dòng trống
            if not line:
                continue

            parts = [p.strip() for p in line.split(";")]
            if len(parts) != 3:
                print(
                    f"[CẢNH BÁO] Dòng {line_no} sai format (cần 3 cột): {raw_line.rstrip()}"
                )
                continue

            description, due_str, status = parts

            due_date = parse_due_date(due_str)
            if due_date is None:
                print(
                    f"[CẢNH BÁO] Dòng {line_no} sai format ngày (YYYY-MM-DD): {raw_line.rstrip()}"
                )
                continue

            status = status.lower()
            if status not in _ALLOWED_STATUS:
                print(
                    f"[CẢNH BÁO] Dòng {line_no} trạng thái không hợp lệ (todo/done): {raw_line.rstrip()}"
                )
                continue

            tasks.append(
                Task(description=description, due_date=due_date, status=status)
            )

    return tasks


def save_tasks(filename: str, tasks: list[Task]) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        for task in tasks:
            due_str = task.due_date.strftime(_DATE_FORMAT)
            file.write(f"{task.description};{due_str};{task.status}\n")


def add_task(tasks: list[Task], description: str, due_str: str) -> bool:
    due_date = parse_due_date(due_str)
    if due_date is None:
        return False
    tasks.append(Task(description=description, due_date=due_date, status="todo"))
    return True


def mark_task_done(tasks: list[Task], index_1based: int) -> bool:
    idx = index_1based - 1
    if idx < 0 or idx >= len(tasks):
        return False
    tasks[idx].status = "done"
    return True


def get_overdue_tasks(tasks: list[Task], now: datetime) -> list[Task]:
    return [t for t in tasks if t.is_overdue(now)]
