mport random
import time

# Настройки целевых показателей для теплицы
TARGET_TEMP_MAX = 28.0  # Максимальная температура (°C)
TARGET_TEMP_MIN = 18.0  # Минимальная температура (°C)
SOIL_MOISTURE_MIN = 40  # Минимальная влажность почвы (%)
LIGHT_LEVEL_MIN = 300  # Минимальный уровень освещенности (люкс)


class SmartGreenhouse:

  def __init__(self):
    # Состояние исполнительных устройств (реле)
    self.heater_on = False
    self.fan_on = False
    self.pump_on = False
    self.light_on = False

  def read_sensors(self):
    """Имитация чтения данных с датчиков (DHT22, датчик влажности почвы, фоторезистор).

        При подключении реального железа здесь будет код опроса GPIO / I2C.
        """
    temp = round(random.uniform(15.0, 32.0), 1)
    soil_moisture = random.randint(25, 75)
    light_level = random.randint(100, 800)
    return temp, soil_moisture, light_level

  def control_climate(self, temp):
    """Управление обогревом и вентиляцией."""
    if temp > TARGET_TEMP_MAX:
      self.fan_on = True
      self.heater_on = False
    elif temp < TARGET_TEMP_MIN:
      self.heater_on = True
      self.fan_on = False
    else:
      self.fan_on = False
      self.heater_on = False

  def control_watering(self, soil_moisture):
    """Управление автополивом."""
    if soil_moisture < SOIL_MOISTURE_MIN:
      self.pump_on = True
    else:
      self.pump_on = False

  def control_lighting(self, light_level):
    """Управление фитолампами."""
    if light_level < LIGHT_LEVEL_MIN:
      self.light_on = True
    else:
      self.light_on = False

  def run(self):
    print("Запуск системы управления умной теплицей...")
    try:
      while True:
        # 1. Получаем данные
        temp, soil, light = self.read_sensors()

        # 2. Принимаем решения
        self.control_climate(temp)
        self.control_watering(soil)
        self.control_lighting(light)

        # 3. Выводим статус в консоль
        print("-" * 40)
        print(
            f"Показания: Темп = {temp}°C | Почва = {soil}% | Свет = {light} лк"
        )
        print(
            f"Устройства: Вентилятор: {'ВКЛ' if self.fan_on else 'ВЫКЛ'} | "
            f"Обогрев: {'ВКЛ' if self.heater_on else 'ВЫКЛ'} | "
            f"Полив: {'ВКЛ' if self.pump_on else 'ВЫКЛ'} | "
            f"Свет: {'ВКЛ' if self.light_on else 'ВЫКЛ'}"
        )

        # Пауза перед следующей проверкой (в реальности ставят 10-60 секунд)
        time.sleep(3)

    except KeyboardInterrupt:
      print("\nРабота системы остановлена пользователем.")


if __name__ == "__main__":
  greenhouse = SmartGreenhouse()
  greenhouse.run()
Используйте код с осторожностью.
