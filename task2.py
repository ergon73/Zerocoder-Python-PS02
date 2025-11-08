import requests
from pprint import pprint


def main() -> None:
    """Основная функция для получения постов пользователя по идентификатору."""
    # URL для запроса к JSONPlaceholder API
    url = "https://jsonplaceholder.typicode.com/posts"

    # Параметры запроса: фильтруем посты по userId
    params = {
        "userId": 1,
    }

    # Выполняем GET-запрос с параметрами
    response = requests.get(url, params=params, timeout=10)

    # Выводим статус-код ответа
    print("Статус-код:", response.status_code)
    print("\n" + "=" * 50 + "\n")

    # Получаем список постов и выводим его
    posts = response.json()
    pprint(posts)

    # Дополнительно выводим количество записей для указанного пользователя
    print("\n" + "=" * 50)
    print(f"Количество записей пользователя с userId=1: {len(posts)}")


if __name__ == "__main__":
    main()

