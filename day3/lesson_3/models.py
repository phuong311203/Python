from datetime import datetime


class Task:
    def __init__(self, description: str, due_date: datetime, status: str = "todo"):
        self.description = description
        self.due_date = due_date
        self.status = status

    def is_overdue(self, now: datetime) -> bool:
        return self.status != "done" and self.due_date.date() < now.date()

    def __str__(self) -> str:
        status_text = self.status.upper()
        due_str = self.due_date.strftime("%Y-%m-%d")
        return f"[{status_text}] {self.description} (Hạn: {due_str})"
