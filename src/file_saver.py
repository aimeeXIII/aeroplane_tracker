import json
import os
from abc import ABC, abstractmethod

from src.aeroplane import Aeroplane


class BaseSaver(ABC):
    """Абстрактный класс для работы с хранилищем данных о самолетах."""

    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет информацию о самолете в хранилище."""

    @abstractmethod
    def get_aeroplanes(self, **criteria) -> list[Aeroplane]:
        """Получает данные из хранилища по указанным критериям."""

    @abstractmethod
    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет информацию о самолете из хранилища."""


class JSONSaver(BaseSaver):
    """Класс для сохранения информации о самолетах в JSON-файл."""

    def __init__(self, file_path: str = os.path.join("data", "aeroplanes.json")) -> None:
        self.file_path = file_path

    @staticmethod
    def _aeroplane_to_dict(aeroplane: Aeroplane) -> dict:
        """Преобразует объект Aeroplane в словарь для сохранения."""
        return {
            "callsign": aeroplane.callsign,
            "origin_country": aeroplane.origin_country,
            "velocity": aeroplane.velocity,
            "geo_altitude": aeroplane.geo_altitude,
            "longitude": aeroplane.longitude,
            "latitude": aeroplane.latitude,
        }

    def _read_file(self) -> list[dict]:
        """Читает данные из JSON-файла. Если файла нет или он битый — возвращает пустой список."""
        if not os.path.exists(self.file_path):
            return []
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError) as error:
            print(f"Не удалось прочитать файл: {error}")
            return []

    def _write_file(self, data: list[dict]) -> None:
        """Записывает данные в JSON-файл."""
        try:
            with open(self.file_path, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=2)
        except OSError as error:
            print(f"Не удалось записать файл: {error}")

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет самолет в файл, если его там еще нет."""
        data = self._read_file()
        plane_dict = self._aeroplane_to_dict(aeroplane)
        if plane_dict not in data:
            data.append(plane_dict)
            self._write_file(data)

    def get_aeroplanes(self, **criteria) -> list[Aeroplane]:
        """Возвращает список самолетов из файла по критериям (например, origin_country='France')."""
        data = self._read_file()
        result = []
        for item in data:
            if all(item.get(key) == value for key, value in criteria.items()):
                result.append(Aeroplane(**item))
        return result

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет самолет из файла по совпадению всех полей."""
        data = self._read_file()
        plane_dict = self._aeroplane_to_dict(aeroplane)
        if plane_dict in data:
            data.remove(plane_dict)
            self._write_file(data)
