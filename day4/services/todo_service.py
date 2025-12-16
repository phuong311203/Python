from fastapi import HTTPException

from day4.models.todo import TodoCreate, TodoOut, TodoUpdate

_todos: list[dict] = []
_id_counter = 1


def _normalize_title(title: str) -> str:
    return title.strip().lower()


def _find_index_by_id(todo_id: int) -> int:
    for i, t in enumerate(_todos):
        if t["id"] == todo_id:
            return i
    return -1


def _title_exist(title: str, exclude_id: int | None = None) -> bool:
    norm = _normalize_title(title)
    for t in _todos:
        if exclude_id is not None and t["id"] == exclude_id:
            continue
        if _normalize_title(t["title"]) == norm:
            return True
    return False


def create_todo(payload: TodoCreate) -> TodoOut:
    global _id_counter

    if _title_exist(payload.title):
        raise HTTPException(status_code=409, detail="Todo title already exists")

    todo = {
        "id": _id_counter,
        "title": payload.title.strip(),
        "description": payload.description,
        "priority": payload.priority,
        "done": payload.done,
    }
    _todos.append(todo)
    _id_counter += 1
    return TodoOut(**todo)


def list_todos(done: bool | None, keyword: str | None, limit: int) -> list[TodoOut]:
    results = _todos

    if done is not None:
        results = [t for t in results if t["done"] == done]

    if keyword is not None:
        kw = keyword.strip().lower()
        if kw:
            results = [t for t in results if kw in t["title"].lower()]

    results = results[:limit]
    return [TodoOut(**t) for t in results]


def get_todo(todo_id: int) -> TodoOut | None:
    idx = _find_index_by_id(todo_id)
    if idx == -1:
        return None
    return TodoOut(**_todos[idx])


def replace_todo(todo_id: int, payload: TodoCreate) -> TodoOut | None:
    idx = _find_index_by_id(todo_id)
    if idx == -1:
        return None

    if _title_exist(payload.title, exclude_id=todo_id):
        raise HTTPException(status_code=409, detail="Todo title already exists")

    _todos[idx] = {
        "id": todo_id,
        "title": payload.title.strip(),
        "description": payload.description,
        "priority": payload.priority,
        "done": payload.done,
    }
    return TodoOut(**_todos[idx])


def patch_todo(todo_id: int, payload: TodoUpdate) -> TodoOut | None:
    idx = _find_index_by_id(todo_id)
    if idx == -1:
        return None

    update_data = payload.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No field to update")

    if "tittle" in update_data and update_data["tittle"] is not None:
        if _title_exist(update_data["title"], exclude_id=todo_id):
            raise HTTPException(status_code=409, detail="Todo title already exists")
        update_data["title"] = update_data["tittle"].strip()

    _todos[idx].update(update_data)
    return TodoOut(**_todos[idx])


def delete_todo(todo_id: int) -> bool:
    idx = _find_index_by_id(todo_id)
    if idx == -1:
        return False
    _todos.pop(idx)
    return True
