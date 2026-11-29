# Контейнеризація мінімального веб-сервісу

Простий HTTP-сервер на Python (`python:3.12-slim`), запущений у Docker-контейнері.

## Файли проєкту
- `app.py` — веб-сервер на порту `8080`, читає змінну середовища `APP_NAME` та записує запити у `/app/logs/access.log`.
- `Dockerfile` — збирає образ на базі `python:3.12-slim` та копіює `app.py` у `/app`.
- `logs/access.log` — змонтований файл логів на хості.

## Команди
```powershell
docker build -t notoriousdt/app:1.0 .
mkdir -Force .\logs
docker run -d --name web-demo -p 8080:8080 -e APP_NAME=student-demo -v "${PWD}\logs:/app/logs" notoriousdt/app:1.0
curl.exe -i http://localhost:8080
Get-Content .\logs\access.log
