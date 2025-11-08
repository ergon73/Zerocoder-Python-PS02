# Домашнее задание PS02: Основы работы с библиотекой Requests

## Описание
Три учебных скрипта демонстрируют базовые приемы выполнения HTTP-запросов с помощью библиотеки `requests`. Проект оформлен как минимальный репозиторий для размещения на GitHub, включает скриншоты выполнения заданий и инструкции по запуску.

## Установка зависимостей
```bash
pip install -r requirements.txt
```

## Запуск скриптов
- `python task1.py` — поиск репозиториев с основным языком HTML через GitHub API.
- `python task2.py` — получение постов пользователя с `userId=1` через JSONPlaceholder API.
- `python task3.py` — отправка POST-запроса для создания тестового поста.

## Демонстрация результатов
- ![Вывод task1](docs/task1.jpg)
- ![Вывод task2](docs/task2.jpg)
- ![Вывод task3](docs/task3.jpg)

## Структура проекта
- `task1.py` — GET-запрос к GitHub API.
- `task2.py` — GET-запрос с параметрами к JSONPlaceholder.
- `task3.py` — POST-запрос к JSONPlaceholder.
- `requirements.txt` — список зависимостей проекта.

## Требования к окружению
- Python 3.8 или новее.
- Доступ в интернет для выполнения запросов.

## Структура репозитория
```
PS02-Requests/
├── docs/
│   ├── task1.jpg
│   ├── task2.jpg
│   └── task3.jpg
├── task1.py
├── task2.py
├── task3.py
├── requirements.txt
└── README.md
```

Файлы `genai-readme.md` и `human-readme.md` исключены из коммитов с помощью `.gitignore`.

