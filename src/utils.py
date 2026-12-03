from src.aeroplane import Aeroplane


def filter_aeroplanes(aeroplanes: list[Aeroplane], filter_words: list[str]) -> list[Aeroplane]:
    """Фильтрует самолеты по стране регистрации (список стран)."""
    if not filter_words:
        return aeroplanes
    try:
        return [
            plane for plane in aeroplanes
            if plane.origin_country in filter_words
        ]
    except Exception as error:
        print(f"Ошибка при фильтрации: {error}")
        return []


def get_aeroplanes_by_altitude(aeroplanes: list[Aeroplane], altitude_range: str) -> list[Aeroplane]:
    """
    Фильтрует самолеты по диапазону высот.
    Формат строки: "10000 - 15000" (в метрах).
    """
    if not altitude_range.strip():
        return aeroplanes
    try:
        parts = [p.strip() for p in altitude_range.split("-")]
        if len(parts) != 2:
            print("Некорректный формат диапазона. Используйте формат: '10000 - 15000'")
            return aeroplanes
        min_alt, max_alt = float(parts[0]), float(parts[1])
        if min_alt > max_alt:
            min_alt, max_alt = max_alt, min_alt
        return [
            plane for plane in aeroplanes
            if min_alt <= plane.geo_altitude <= max_alt
        ]
    except (ValueError, IndexError) as error:
        print(f"Ошибка при разборе диапазона высот: {error}")
        return aeroplanes


def sort_aeroplanes(aeroplanes: list[Aeroplane]) -> list[Aeroplane]:
    """Сортирует самолеты по высоте полета (по убыванию)."""
    return sorted(aeroplanes, key=lambda plane: plane.geo_altitude, reverse=True)


def get_top_aeroplanes(aeroplanes: list[Aeroplane], top_n: int) -> list[Aeroplane]:
    """Возвращает топ N самолетов."""
    if top_n <= 0:
        return []
    return aeroplanes[:top_n]


def print_aeroplanes(aeroplanes: list[Aeroplane]) -> None:
    """Красиво выводит список самолетов в консоль."""
    if not aeroplanes:
        print("Самолеты не найдены.")
        return
    print(f"\n{'='*70}")
    print(f"Найдено самолетов: {len(aeroplanes)}")
    print(f"{'='*70}")
    for i, plane in enumerate(aeroplanes, start=1):
        print(
            f"{i:>3}. {plane.callsign:<10} | "
            f"Страна: {plane.origin_country:<15} | "
            f"Высота: {plane.geo_altitude:>10.2f} м | "
            f"Скорость: {plane.velocity:>8.2f} м/с"
        )
    print(f"{'='*70}\n")
