from fastapi import HTTPException
import sqlite3

from todo_app.configuration.app_configuration import app
from todo_app.configuration.database_configuration import get_db_connection
from todo_app.models import TodoItem, TodoItemResponse, TodoItemUpdate


@app.post("/items", response_model=TodoItemResponse, status_code=201)
async def create_item(item: TodoItem):
    """Создание новой задачи"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO todo_items (title, description, completed) VALUES (?, ?, ?)",
            (item.title, item.description, item.completed)
        )
        item_id = cursor.lastrowid

    return TodoItemResponse(
        id=item_id,
        title=item.title,
        description=item.description,
        completed=item.completed
    )


@app.get("/items", response_model=list[TodoItemResponse])
async def get_items():
    """Получение списка всех задач"""
    with get_db_connection(row_factory=sqlite3.Row) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, description, completed FROM todo_items")
        rows = cursor.fetchall()

    return [TodoItemResponse(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        completed=bool(row["completed"])
    ) for row in rows]


@app.get("/items/{item_id}", response_model=TodoItemResponse)
async def get_item(item_id: int):
    """Получение задачи по ID"""
    with get_db_connection(row_factory=sqlite3.Row) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, title, description, completed FROM todo_items WHERE id = ?",
            (item_id,)
        )
        row = cursor.fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return TodoItemResponse(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        completed=bool(row["completed"])
    )


@app.put("/items/{item_id}", response_model=TodoItemResponse)
async def update_item(item_id: int, item_update: TodoItemUpdate):
    """Обновление задачи по ID"""
    with get_db_connection(row_factory=sqlite3.Row) as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM todo_items WHERE id = ?", (item_id,))
        if cursor.fetchone() is None:
            raise HTTPException(status_code=404, detail="Item not found")

        updates = []
        values = []

        if item_update.title is not None:
            updates.append("title = ?")
            values.append(item_update.title)
        if item_update.description is not None:
            updates.append("description = ?")
            values.append(item_update.description)
        if item_update.completed is not None:
            updates.append("completed = ?")
            values.append(item_update.completed)

        if not updates:
            raise HTTPException(status_code=400, detail="Request without updates")

        values.append(item_id)
        query = f"UPDATE todo_items SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(query, values)

        # Возвращаем обновленную задачу
        cursor.execute(
            "SELECT id, title, description, completed FROM todo_items WHERE id = ?",
            (item_id,)
        )
        row = cursor.fetchone()

    return TodoItemResponse(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        completed=bool(row["completed"])
    )


@app.delete("/items/{item_id}", status_code=204)
async def delete_item(item_id: int):
    """Удаление задачи по ID"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM todo_items WHERE id = ?", (item_id,))

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Item not found")

    return None
