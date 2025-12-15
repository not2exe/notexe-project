import sqlite3
import uuid

from fastapi import HTTPException, Request
from fastapi.responses import RedirectResponse

from shorturl_app.configuration.app_configuration import app
from shorturl_app.configuration.database_configuration import get_db_connection
from shorturl_app.models import ShortenRequest, ShortenResponse, StatsResponse


@app.post("/shorten", response_model=ShortenResponse, status_code=201)
async def shorten_url(request_body: ShortenRequest, request: Request):
    """Создание короткой ссылки для полного URL"""
    full_url = str(request_body.url)

    # Используем полный UUID4 для максимальной уникальности
    # UUID в hex формате без дефисов - 32 символа
    # Обрабатываем крайне редкий случай коллизии в бесконечном цикле
    while True:
        short_id = uuid.uuid4().hex
        try:
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO short_urls (short_id, full_url) VALUES (?, ?)",
                    (short_id, full_url)
                )
            break
        except sqlite3.IntegrityError:
            # В случае коллизии генерируем новый UUID и повторяем попытку
            continue

    # Получаем базовый URL текущего запроса и формируем полный URL короткой ссылки
    base_url = str(request.base_url)

    return ShortenResponse(short_url=base_url + short_id)


@app.get("/{short_id}")
async def redirect_to_url(short_id: str):
    """Перенаправление на полный URL по короткому идентификатору"""
    with get_db_connection(row_factory=sqlite3.Row) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT full_url FROM short_urls WHERE short_id = ?", (short_id,))
        row = cursor.fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return RedirectResponse(url=row["full_url"], status_code=302)


@app.get("/stats/{short_id}", response_model=StatsResponse)
async def get_stats(short_id: str):
    """Получение информации о сокращенной ссылке"""
    with get_db_connection(row_factory=sqlite3.Row) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT short_id, full_url FROM short_urls WHERE short_id = ?", (short_id,))
        row = cursor.fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return StatsResponse(short_id=row["short_id"], full_url=row["full_url"])
