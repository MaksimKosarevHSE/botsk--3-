Проект может запускаться двумя способами.

Первый:

Скачать все зависимости с помощью команды pip install --no-cache-dir -r requirements.txt, предварительно зайдя в корневую папку проекта, и запустить файл main.py

Второй:

Запустить приложение в докер контейнере. Зайти в корневую папку проекта и выполнить 2 команды:
docker build -t tg-bot:latest
и
docker run --env-file ./.env -v ./data.json:/app/data.json tg-bot
