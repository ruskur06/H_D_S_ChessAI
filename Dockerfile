FROM python:3.13-slim
WORKDIR /app

# ставим зависимости ПЕРЕД копированием всего проекта
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY . /app
EXPOSE 8080
CMD ["python", "main.py"]

