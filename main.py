from pathlib import Path
import json

from fastapi import FastAPI, HTTPException, Query

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "films.json"

app = FastAPI(
    title="Cinema API",
    description="API для просмотра фильмов в кинотеатре",
    version="1.0.0",
)


def load_films():
    """Загружает список фильмов из JSON-файла."""
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        raise RuntimeError(f"Файл с данными не найден: {DATA_FILE}")
    except json.JSONDecodeError as error:
        raise RuntimeError(f"Ошибка чтения JSON: {error}")

    if not isinstance(data, list):
        raise RuntimeError("В JSON должен находиться список фильмов.")
    return data


@app.get("/")
def home():
    """Проверка работы сервера."""
    return {"message": "Cinema API работает!"}


@app.get("/films")
def get_films():
    """Возвращает все фильмы."""
    return load_films()


@app.get("/films/search")
def search_films(
    title: str | None = Query(default=None, description="Часть названия фильма"),
    genre: str | None = Query(default=None, description="Жанр фильма"),
    available: bool | None = Query(default=None, description="Есть ли сеансы"),
):
    """Ищет фильмы по названию, жанру и доступности."""
    result = load_films()

    if title:
        result = [
            film for film in result
            if title.casefold() in film.get("title", "").casefold()
        ]

    if genre:
        result = [
            film for film in result
            if genre.casefold() in film.get("genre", "").casefold()
        ]

    if available is not None:
        result = [
            film for film in result
            if film.get("is_available") is available
        ]

    return result


@app.get("/films/{film_id}")
def get_film(film_id: int):
    """Возвращает фильм по ID или ошибку 404."""
    for film in load_films():
        if film.get("id") == film_id:
            return film

    raise HTTPException(
        status_code=404,
        detail=f"Фильм с ID {film_id} не найден",
    )
