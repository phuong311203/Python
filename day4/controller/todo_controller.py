from fastapi import APIRouter, status, HTTPException, Query, Response

from day4.models.todo import TodoOut, TodoCreate, TodoUpdate
from day4.services import todo_service

router = APIRouter(prefix="/todos", tags=["Todos"])


@router.post("", response_model=TodoOut, status_code=status.HTTP_201_CREATED)
def create_toda_endpoint(payload: TodoCreate) -> TodoOut:
    return todo_service.create_todo(payload)


@router.get("", response_model=list[TodoOut])
def list_todo_endpoint(
    done: bool | None = None,
    keyword: str | None = None,
    limit: int = Query(10, ge=1, le=50),
) -> list[TodoOut]:
    return todo_service.list_todos(done=done, keyword=keyword, limit=limit)


@router.get("/{todo_id}", response_model=TodoOut)
def get_todo_endpoint(todo_id: int) -> TodoOut:
    todo = todo_service.get_todo(todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo nott found")
    return todo


@router.put("/{todo_id}", response_model=TodoOut)
def replace_todo_endpoint(todo_id: int, payload: TodoCreate) -> TodoOut:
    todo = todo_service.replace_todo(todo_id, payload)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo nott found")
    return todo


@router.patch("/{todo_id}", response_model=TodoOut)
def patch_todo_endpoint(todo_id: int, payload: TodoUpdate) -> TodoOut:
    todo = todo_service.patch_todo(todo_id, payload)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo nott found")
    return todo


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo_endpoint(todo_id: int) -> Response:
    ok = todo_service.delete_todo(todo_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Todo nott found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
