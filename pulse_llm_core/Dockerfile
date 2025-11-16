# Используем официальный Python образ
FROM python:3.11-slim

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем файл зависимостей
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем файлы приложения
COPY main.py .
COPY router.py .
COPY models.py .
COPY src ./src

# Открываем порт 7999
EXPOSE 7999

# Запускаем приложение через uvicorn на порту 7999
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7999"]

