from dataclasses import dataclass
from enum import Enum
from datetime import datetime
import uuid

class FuelType(Enum):
    DIESEL = "Diesel"
    PETROL = "Petrol"
    ELECTRIC = "Electric"

@dataclass
class FuelInfo:
    fuel_type: FuelType
    efficiency: float 

class Vehicle:
    def __init__(self, brand: str, max_capacity: float, fuel: FuelInfo):
        self.id = str(uuid.uuid4())[:8]
        self.brand = brand
        self._max_capacity = max_capacity
        self.fuel = fuel
        self._current_payload = 0.0
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    @property
    def brand(self) -> str:
        return self._brand

    @brand.setter
    def brand(self, value: str):
        if len(value.strip()) < 2:
            raise ValueError("Назва бренду занадто коротка (мінімум 2 символи)!")
        self._brand = value
    @property
    def current_payload(self) -> float:
        return self._current_payload

    @current_payload.setter
    def current_payload(self, value: float):
        if value < 0:
            raise ValueError("Вага вантажу не може бути від'ємною!")
        if value > self._max_capacity:
            raise ValueError(f"Перевантаження! Максимальна потужність: {self._max_capacity} кг")
        self._current_payload = value

    @property
    def max_capacity(self) -> float:
        return self._max_capacity
if __name__ == "__main__":
    print(f"{'-'*10} Система логістики та управління автопарком {'-'*10}\n")

    try:
        brand_input = input("Введіть бренд авто: ")
        capacity_input = float(input("Введіть макс. вантажопідйомність (кг): "))
        
        fuel_setup = FuelInfo(fuel_type=FuelType.DIESEL, efficiency=12.5)
        car = Vehicle(brand=brand_input, max_capacity=capacity_input, fuel=fuel_setup)

        weight_to_load = float(input("Яку вагу завантажити зараз? "))
        car.current_payload = weight_to_load

        print(f" --ТРАНСПОРТ [ID: {car.id}] УСПІШНО СТВОРЕНО--")
        print(f"🔹 Бренд:           {car.brand}")
        print(f"🔹 Тип палива:      {car.fuel.fuel_type.value}")
        print(f"🔹 Вантаж:          {car.current_payload} / {car.max_capacity} кг")
        print(f"🔹 Дата реєстрації: {car.created_at}")

        print("\n ІНСПЕКЦІЯ ВНУТРІШНЬОГО СТАНУ (vars):")
        print(f" {vars(car)}")

        print("\n Тестування обмежень: спроба додати +100000 кг...")
        car.current_payload += 100000
    except ValueError as e:
        print(f"\n [ПОМИЛКА ВАЛІДАЦІЇ]: {e}")
    except Exception as e:
        print(f"\n [КРИТИЧНА ПОМИЛКА]: {e}")
        