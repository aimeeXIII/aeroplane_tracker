from src.api import AeroplanesAPI
from src.aeroplane import Aeroplane
from src.file_saver import JSONSaver
from src.utils import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    sort_aeroplanes,
    get_top_aeroplanes,
    print_aeroplanes,
)


def user_interaction() -> None:
    """Функция взаимодействия с пользователем через консоль."""
    print("Добро пожаловать в трекер самолётов! 🛩️")

    api = AeroplanesAPI()
    json_saver = JSONSaver()

    while True:
        country = input("\nВведите название страны (или 'exit' для выхода): ").strip()
        if country.lower() == "exit":
            print("До свидания!")
            break
        if not country:
            print("Название страны не может быть пустым.")
            continue

        # 1. Получаем самолеты над выбранной страной
        print(f"\nЗапрашиваю информацию о самолетах над {country}...")
        raw_aeroplanes = api.get_aeroplanes(country)
        aeroplanes = Aeroplane.cast_to_object_list(raw_aeroplanes)

        if not aeroplanes:
            print(f"К сожалению, над {country} сейчас нет самолетов или страна не найдена.")
            continue

        print(f"Найдено {len(aeroplanes)} самолетов.")

        # Сохраняем в файл (по желанию)
        for plane in aeroplanes[:10]:
            json_saver.add_aeroplane(plane)

        # 2. Запрашиваем топ N
        while True:
            top_n_str = input("Введите количество самолетов для вывода в топ N: ").strip()
            try:
                top_n = int(top_n_str)
                if top_n < 0:
                    print("Число должно быть неотрицательным.")
                    continue
                break
            except ValueError:
                print("Пожалуйста, введите целое число.")

        # 3. Фильтр по странам регистрации
        filter_words_str = input(
            "Введите страны регистрации для фильтрации (через запятую, оставьте пустым для пропуска): "
        ).strip()
        filter_words = [w.strip() for w in filter_words_str.split(",") if w.strip()] if filter_words_str else []

        # 4. Диапазон высот
        altitude_range = input(
            "Введите диапазон высот полета (например: '10000 - 15000', оставьте пустым для пропуска): "
        ).strip()

        # Применяем фильтры и сортировку
        filtered = filter_aeroplanes(aeroplanes, filter_words)
        ranged = get_aeroplanes_by_altitude(filtered, altitude_range)
        sorted_aeroplanes = sort_aeroplanes(ranged)
        top_aeroplanes = get_top_aeroplanes(sorted_aeroplanes, top_n)

        # Выводим результат
        print_aeroplanes(top_aeroplanes)


if __name__ == "__main__":
    user_interaction()
