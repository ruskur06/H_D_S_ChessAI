# H_D_S_ChessAI

Микросервис на FastAPI, запускается через Docker compose  и k8s (kind)

## Эндпойнты 
 - `GET /health` -> `{"status": "ok"}`



## Быстрый старт (локально)
```bash
cd ~/H_D_S_ChessAI
python3.13 -m venv .venv 
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
curl http://127.0.0.1:8080/health
```


### Docker/compose
```bash
docker compose up --build -d
docker compose ps
curl http://127.0.0.1:8080/health
```



#### Kubernetes(kind)
```bash
docker build -t h_d_s_chessai-app:latest .
kind load docker-image h_d_s_chessai-app:latest
kubectl apply -f k8s/
kubectl rollout status deploy/chessai
kubectl port-forward svc/chessai 18080:8080
curl http://127.0.0.1:18080/health
```

##### Структура проекта

app/
  ├─ api/       # роуты
  ├─ core/      # конфиг/утилиты
  ├─ db/        # БД (если понадобится)
  ├─ schemas/   # pydantic-схемы
  └─ main.py    # точка входа FastAPI
k8s/
  ├─ deployment.yaml
  └─ service.yaml
Dockerfile
compose.yaml
requirements.txt

