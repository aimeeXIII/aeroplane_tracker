from abc import ABC, abstractmethod

import requests


class APIConnector(ABC):
    """Абстрактный класс для подключения к API."""

    @abstractmethod
    def get_json(self, url: str) -> dict | list:
        """Выполняет GET-запрос и возвращает данные в формате JSON."""


class AeroplanesAPI(APIConnector):
    """Класс для работы с API nominatim.openstreetmap.org и opensky-network.org."""

    HEADERS = {
        "User-Agent": "aeroplane-tracker/1.0 (educational project; contact: anastasiasmirnova01072002@gmail.com)"
    }

    def __init__(self) -> None:
        self.aeroplanes: list = []

    def get_json(self, url: str) -> dict | list:
        """Отправляет GET-запрос и возвращает JSON или пустой словарь при ошибке."""
        try:
            response = requests.get(
                url,
                headers=self.HEADERS,
                timeout=30
            )
            if response.status_code == 200:
                return response.json()
            print(f"Ошибка запроса: код {response.status_code}")
            print(f"URL: {url}")
            print(f"Headers: {self.HEADERS}")
            return {}
        except requests.exceptions.Timeout:
            print(f"Таймаут запроса (30 сек): {url}")
            return {}
        except requests.exceptions.RequestException as error:
            print(f"Не удалось выполнить запрос: {error}")
            return {}

    def get_country_coordinates(self, country: str) -> list:
        """Возвращает boundingbox страны: [юг, север, запад, восток]."""
        url = f"https://nominatim.openstreetmap.org/search?q={country}&format=json"
        data = self.get_json(url)
        if not data:
            print(f"Пустой ответ для страны '{country}'")
            return []
        try:
            bbox = data[0]["boundingbox"]
            # Nominatim возвращает [юг, север, запад, восток] как строки
            return [float(x) for x in bbox]
        except (IndexError, KeyError, TypeError, ValueError) as error:
            print(f"Не удалось получить координаты страны '{country}': {error}")
            return []

    def get_aeroplanes(self, country: str) -> list:
        """Возвращает список самолётов в воздушном пространстве страны."""
        bbox = self.get_country_coordinates(country)
        if not bbox:
            return []
        url = (
            "https://opensky-network.org/api/states/all?"
            f"lamin={bbox[0]}&lomin={bbox[2]}&lamax={bbox[1]}&lomax={bbox[3]}"
        )
        data = self.get_json(url)
        if not data:
            self.aeroplanes = []
            return []
        self.aeroplanes = data.get("states") or []
        return self.aeroplanes
