# Практическая работа №3 — API на FastAPI

Проект создан на основе исходного JSON со списком фильмов кинотеатра.

## Запуск (Windows)

Откройте терминал в этой папке и выполните:

```bash
py -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Если команда `py` недоступна, попробуйте `python`.

## Swagger

Откройте в браузере: http://127.0.0.1:8000/docs

## Маршруты

- `GET /` — проверка работы сервера.
- `GET /films` — все фильмы.
- `GET /films/{film_id}` — фильм по ID; если его нет, возвращается 404.
- `GET /films/search` — поиск по параметрам `title`, `genre`, `available`.

Примеры для Swagger:
- `/films/search?title=Дюна`
- `/films/search?genre=Фантастика`
- `/films/search?available=false`

## Git

Папка `venv` исключена из Git через `.gitignore`. JSON и исходный код должны попасть в репозиторий.
