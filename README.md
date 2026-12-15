# api-tests

Низкоуровневые и высокоуровневые тесты API на основе документации в Swagger UI

## 📚 Стек

- Python 3.12+
- pytest
- requests
- pydantic

## ⬇️ Установка

```bash
pip install -r requirements.txt
```

## Запуск окружения

API поднимается через Docker Compose:

```bash
docker compose up -d
```
Swagger доступен по адресу: 
http://localhost:8000/docs;
http://localhost:8001/docs

Остановить окружение:

```bash
docker compose down
```

## ▶️  Запуск тестов
```
pytest -v
```

