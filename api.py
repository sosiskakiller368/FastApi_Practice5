from fastapi import FastAPI
from todo import todo_router

app = FastAPI()

@app.get("/")
async def welcome() -> dict:
    return {"message": "Юнусов Динислам"}  # ← ТВОЁ ИМЯ!

# Подключаем маршруты из todo.py
app.include_router(todo_router)