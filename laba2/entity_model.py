"""
Этап 1 (Вариант А): Моделирование карточки скважины, сохранение и чтение JSON.
Роль: Разработчик (Dev)
"""

import json
from typing import Any

def build_well_passport() -> dict[str, Any]:
    """Формирует словарь паспорта скважины с индивидуальными данными."""

    return {
        "well_id": "W-115",
        "field_name": "Приобское",
        "depth_m": 2250,
        "q_liq": 97.5,
        "w_pct": 42.0,
        "is_active": True,
        "pump": {
            "model": "ЭЦН5-80-1800",
            "power_kw": 115.0,
        },
    }

def save_to_json(data: dict[str, Any], filename: str = "data.json") -> None:
    """Сериализует словарь Python в текстовый файл формата JSON."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def load_from_json(filename: str = "data.json") -> dict[str, Any]:
    """Десериализует (читает) JSON-файл с диска обратно в словарь Python."""
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)

def print_passport_summary(passport: dict[str, Any]) -> None:
    """Выводит инженерную сводку по прочитанному из JSON паспорту."""
    q_oil = passport["q_liq"] * (1.0 - passport["w_pct"] / 100.0)
    pump_info = passport["pump"]
    
    print("=" * 56)
    print(f"ПАСПОРТ СКВАЖИНЫ ИЗ JSON: {passport['well_id']}")
    print(f"Месторождение:          {passport.get('field_name', 'Не указано')}")
    print("=" * 56)
    print(f"Глубина:                {passport['depth_m']} м")
    print(f"Дебит жидкости:         {passport['q_liq']:.2f} м3/сут (обводнённость {passport['w_pct']:.1f}%)")
    print(f"Расчёт чистой нефти:    {q_oil:.2f} м3/сут")
    print(f"Насосная установка:     {pump_info['model']} (мощность {pump_info['power_kw']} кВт)")
    print("=" * 56)

if __name__ == "__main__":

    my_passport = build_well_passport()
    
    save_to_json(my_passport, "data.json")
    print("[OK] Файл 'data.json' успешно записан на диск!")
    
    loaded_passport = load_from_json("data.json")
    
    assert loaded_passport == my_passport, "Ошибка: прочитанный словарь отличается от исходного!"
    print("[OK] Обратное чтение через json.load() прошло без потерь!\n")

print_passport_summary(loaded_passport)