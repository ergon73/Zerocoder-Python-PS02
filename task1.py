import requests
from pprint import pprint


def main() -> None:
    """Основная функция для выполнения GET-запроса к GitHub API."""
    # URL для запроса к GitHub API
    url = "https://api.github.com/search/repositories"

    # Параметры запроса: ищем репозитории с основным языком HTML
    params = {
        "q": "language:html",
    }

    # Выполняем GET-запрос
    response = requests.get(url, params=params, timeout=10)

    # Выводим статус-код ответа
    print("Статус-код:", response.status_code)
    print("\n" + "=" * 50 + "\n")

    # Преобразуем ответ в JSON и выводим в читабельном виде
    response_json = response.json()
    pprint(response_json)

    # Дополнительно выводим количество найденных репозиториев
    print("\n" + "=" * 50)
    print(f"Всего найдено репозиториев: {response_json.get('total_count', 0)}")


if __name__ == "__main__":
    main()

