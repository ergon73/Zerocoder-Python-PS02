import requests
from pprint import pprint


def main() -> None:
    """Основная функция для отправки POST-запроса на создание поста."""
    # URL для POST-запроса к JSONPlaceholder API
    url = "https://jsonplaceholder.typicode.com/posts"

    # Данные, которые будут отправлены на сервер
    data = {
        "title": "foo",
        "body": "bar",
        "userId": 1,
    }

    # Выполняем POST-запрос с указанными данными
    response = requests.post(url, data=data, timeout=10)

    # Выводим статус-код ответа
    print("Статус-код:", response.status_code)
    print("\n" + "=" * 50 + "\n")

    # Получаем и выводим ответ сервера
    response_json = response.json()
    print("Ответ сервера:")
    pprint(response_json)


if __name__ == "__main__":
    main()

