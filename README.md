# Historical Data Service (H_D_S_ChessAI)

Микросервис для хранения исторических шахматных партий (PGN + метаданные) и связанных видео‑артефактов (VOD) на базе FastAPI.

## Эндпойнты (сводно)

- Health
  - GET `/health` — здоровье сервиса
  - GET `/videos:health` — здоровье подсистемы видео

- Games
  - GET `/games` — поиск/листинг игр (фильтры: игроки, даты, результат, турнир и т.д.)
  - POST `/games` — создать игру
  - GET `/games/{id}` — получить игру по ID
  - PATCH `/games/{id}` — частичное обновление игры (If-Match/ETag)
  - DELETE `/games/{id}` — удалить (soft) игру
  - Видео по игре
    - GET `/games/{id}/videos` — список видео у игры
    - POST `/games/{id}/videos:initiate` — инициировать загрузку (presigned URL)
    - POST `/games/{id}/videos/{videoId}:finalize` — финализировать загруженное видео
    - GET `/games/{id}/videos/{videoId}:url` — выдать короткоживущий URL на проигрывание/скачивание
    - GET `/games/{id}/videos/{videoId}/thumbnails` — список превью
    - GET `/games/{id}/videos/{videoId}` — получить метаданные видео
    - DELETE `/games/{id}/videos/{videoId}` — удалить видео

- Users
  - GET `/users/{userId}/games` — все игры, в которых участвовал пользователь

- Tournaments
  - GET `/tournaments/{tournamentId}/games` — все игры турнира

Примечания:
- Формат идентификаторов: UUID (`string`, `format: uuid`), например `123e4567-e89b-12d3-a456-426614174000`.
- Ошибки в формате RFC7807 (`application/problem+json`).
- Лимиты: заголовки `X-RateLimit-*`; при превышении — `429` + `Retry-After`.

## Быстрый старт (локально)

```bash
python -m venv .venv
# Windows PowerShell:
. .venv/Scripts/Activate.ps1
# Linux/macOS/WSL:
# source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
# проверка
curl http://127.0.0.1:8000/health
```

## Docker / compose

```bash
docker compose up --build -d
docker compose ps
curl http://127.0.0.1:8000/health
```

## Kubernetes (kind)

```bash
# собрать образ
docker build -t hds-app:latest .
# загрузить в kind
kind load docker-image hds-app:latest
# задеплоить манифесты
kubectl apply -f k8s/
kubectl rollout status deploy/chessai
# проброс порта и проверка
kubectl port-forward svc/chessai 18080:8080
curl http://127.0.0.1:18080/health
```

## Структура проекта

```
app/
  api/
    routers/
      health.py          # /health
      games.py           # /games, /games/{id}, поиск/CRUD
      users.py           # /users/{userId}/games
      tournaments.py     # /tournaments/{tournamentId}/games
      videos.py          # /games/{id}/videos*, /videos:health
  core/                  # конфигурация, утилиты
  db/                    # БД/миграции/репозитории
  schemas/               # Pydantic-схемы
  main.py                # точка входа FastAPI
real/
  hds_openapi_new.yaml   # спецификация OpenAPI (SSoT)
  ...
requirements.txt
README.md
```

## Лицензия

MIT

