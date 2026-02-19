from fastapi import APIRouter, Path, HTTPException, status
from model import Todo, TodoItem, TodoItems

todo_router = APIRouter()
todo_list = []

# Создать задачу
@todo_router.post("/todo", status_code=status.HTTP_201_CREATED)
async def add_todo(todo: Todo) -> dict:
    for existing_todo in todo_list:
        if existing_todo.id == todo.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Todo с таким ID уже существует"
            )
    todo_list.append(todo)
    return {"message": "Todo добавлена успешно"}

# Получить все задачи (с моделью ответа)
@todo_router.get("/todo", response_model=TodoItems)
async def retrieve_todos() -> dict:
    return {"todos": todo_list}

# Получить одну задачу
@todo_router.get("/todo/{todo_id}")
async def get_single_todo(todo_id: int = Path(..., title="ID задачи для получения")) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            return {"todo": todo}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo с указанным ID не существует"
    )

# Обновить задачу
@todo_router.put("/todo/{todo_id}")
async def update_todo(
    todo_data: TodoItem,
    todo_id: int = Path(..., title="ID задачи для обновления")
) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            todo.item = todo_data.item
            return {"message": "Todo обновлена успешно"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo с указанным ID не существует"
    )

# Удалить одну задачу
@todo_router.delete("/todo/{todo_id}")
async def delete_single_todo(todo_id: int) -> dict:
    for index in range(len(todo_list)):
        todo = todo_list[index]
        if todo.id == todo_id:
            todo_list.pop(index)
            return {"message": "Todo удалена успешно"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo с указанным ID не существует"
    )

# Удалить все задачи
@todo_router.delete("/todo")
async def delete_all_todos() -> dict:
    if not todo_list:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Список задач пуст"
        )
    todo_list.clear()
    return {"message": "Все задачи удалены успешно"}