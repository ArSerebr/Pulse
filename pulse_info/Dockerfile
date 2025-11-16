# 1. Базовый образ
FROM python:3.11-slim

# 2. Рабочая директория в контейнере
WORKDIR /app

# 3. Копируем файлы проекта
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Копируем остальной код
COPY . .

EXPOSE 8000

# 5. Команда запуска uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
