class Aeroplane:
    """Класс для работы с информацией о самолетах."""

    def __init__(
        self,
        callsign: str,
        origin_country: str,
        velocity: float | None,
        geo_altitude: float | None,
        longitude: float | None,
        latitude: float | None,
    ) -> None:
        self.callsign = self._validate_string(callsign, "callsign").strip()
        self.origin_country = self._validate_string(origin_country, "origin_country")
        self.velocity = self._validate_number(velocity, "velocity")
        self.geo_altitude = self._validate_number(geo_altitude, "geo_altitude")
        self.longitude = self._validate_number(longitude, "longitude")
        self.latitude = self._validate_number(latitude, "latitude")

    @staticmethod
    def _validate_string(value: str | None, field_name: str) -> str:
        """Проверяет, что значение является строкой."""
        if not isinstance(value, str):
            raise TypeError(f"Поле {field_name} должно быть строкой")
        return value

    @staticmethod
    def _validate_number(value: float | int | None, field_name: str) -> float:
        """Проверяет, что значение число. Если None, возвращает 0.0."""
        if value is None:
            return 0.0
        if not isinstance(value, (int, float)):
            raise TypeError(f"Поле {field_name} должно быть числом")
        return float(value)

    @classmethod
    def cast_to_object_list(cls, raw_aeroplanes: list[list]) -> list["Aeroplane"]:
        """Преобразует сырой список из API в список объектов Aeroplane."""
        aeroplanes = []
        for raw in raw_aeroplanes:
            try:
                plane = cls(
                    callsign=raw[1] if raw[1] is not None else "Unknown",
                    origin_country=raw[2],
                    velocity=raw[9],
                    geo_altitude=raw[13],
                    longitude=raw[5],
                    latitude=raw[6],
                )
                aeroplanes.append(plane)
            except (IndexError, TypeError) as error:
                print(f"Не удалось преобразовать самолет: {error}")
        return aeroplanes

    def __repr__(self) -> str:
        return (
            f"Aeroplane(callsign={self.callsign!r}, country={self.origin_country!r}, "
            f"velocity={self.velocity}, altitude={self.geo_altitude})"
        )

    # --- Сравнение по скорости (перегрузка операторов <, >, ==) ---
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.velocity == other.velocity

    def __lt__(self, other: "Aeroplane") -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.velocity < other.velocity

    def __le__(self, other: "Aeroplane") -> bool:
        return self == other or self < other

    def __gt__(self, other: "Aeroplane") -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.velocity > other.velocity

    def __ge__(self, other: "Aeroplane") -> bool:
        return self == other or self > other

    # --- Сравнение по высоте (отдельные методы) ---
    def is_higher_than(self, other: "Aeroplane") -> bool:
        """Проверяет, летит ли текущий самолет выше другого."""
        if not isinstance(other, Aeroplane):
            raise TypeError("Сравнивать можно только с другим самолетом")
        return self.geo_altitude > other.geo_altitude

    def is_lower_than(self, other: "Aeroplane") -> bool:
        """Проверяет, летит ли текущий самолет ниже другого."""
        if not isinstance(other, Aeroplane):
            raise TypeError("Сравнивать можно только с другим самолетом")
        return self.geo_altitude < other.geo_altitude
