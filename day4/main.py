from fastapi import FastAPI

from day4.controller.todo_controller import router as todo_router

app = FastAPI(title="Todo api")

app.include_router(todo_router)
