# Використовуємо Python 3.10 на базі Linux
FROM python:3.10-slim

# 4. Створення папки в корені (замініть Прізвище)
WORKDIR /Piskalenko

# 5. Встановлення залежностей
RUN pip install googletrans==3.1.0a0

# Копіюємо скрипт у контейнер
COPY main.py .

# 6. Запуск програми
CMD ["python", "main.py"]