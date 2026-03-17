from typing import Union
# для параметров, чтоб они могли быть целыми и с точкой

class Yarn:
    """
    Базовый класс для описания пряжи.

    Атрибуты:
    - name: название пряжи
    - length: длина нити в метрах
    - weight: вес в граммах
    """

    def __init__(self, name: str, length: Union[int, float], weight: Union[int, float]):
        """
        Инициализирует объект пряжи.

        :param name: название пряжи
        :param length: длина нити в метрах
        :param weight: вес в граммах

        Пример:
            >>> yarn = Yarn("Обычная пряжа", 100, 50)
        """
        if not isinstance(name, str):
            raise TypeError("Название должно быть строкой")
        if not isinstance(length, (int, float)) or length <= 0:
            raise ValueError("Длина должна быть положительным числом")
        if not isinstance(weight, (int, float)) or weight <= 0:
            raise ValueError("Вес должен быть положительным числом")

        self._name = name
        self._length = length
        self._weight = weight

    def get_density(self) -> float:
        """
        Рассчитывает плотность пряжи (граммы на метр).

        :return: плотность пряжи в г/м

        Пример:
            >>> yarn = Yarn("Обычная пряжа", 100, 50)
            >>> yarn.get_density()
            0.5
        """
        return self._weight / self._length

    def __str__(self) -> str:
        """
        Возвращает строковое представление объекта.

        :return: строка с информацией о пряже
        """
        return f"{self._name}: {self._length} м, {self._weight} г"

    def __repr__(self) -> str:
        """
        Возвращает строку для воссоздания объекта.

        :return: строка для создания экземпляра класса
        """
        return f"{self.__class__.__name__}(name={self._name!r}, length={self._length!r}, weight={self._weight!r})"


class Wool(Yarn):
    """
    Дочерний класс для описания шерстяной пряжи.

    Дополнительные атрибуты:
    - wool_percentage: процентное содержание шерсти
    """

    def __init__(self, name: str, length: Union[int, float], weight: Union[int, float],
                 wool_percentage: Union[int, float]):
        """
        Инициализирует объект шерстяной пряжи.

        :param name: название пряжи
        :param length: длина нити в метрах
        :param weight: вес в граммах
        :param wool_percentage: процентное содержание шерсти

        Пример:
            >>> wool = Wool("Меринос", 100, 50, 100)
        """
        super().__init__(name, length, weight)
        if not isinstance(wool_percentage, (int, float)) or not 0 <= wool_percentage <= 100:
            raise ValueError("Процент шерсти должен быть от 0 до 100")

        self._wool_percentage = wool_percentage

    def get_density(self) -> float:
        """
        Рассчитывает плотность шерстяной пряжи (граммы на метр).

        Переопределение метода родительского класса для возможности
        более точного учета специфических характеристик шерсти.

        :return: плотность пряжи в г/м
        """
        return self._weight / self._length

    def get_warmth_rating(self) -> str:
        """
        Определяет уровень теплоты шерстяной пряжи.

        :return: уровень теплоты

        Пример:
            >>> wool = Wool("Меринос", 100, 50, 100)
            >>> wool.get_warmth_rating()
            'Теплая'
        """
        if self._wool_percentage >= 90:
            return "Очень теплая"
        elif self._wool_percentage >= 70:
            return "Теплая"
        else:
            return "Умеренно теплая"

    def __str__(self) -> str:
        """
        Возвращает строковое представление шерстяной пряжи.

        :return: строка с информацией о шерстяной пряже
        """
        return f"Шерсть {self._name}: {self._length} м, {self._weight} г, {self._wool_percentage}% шерсти"

    def __repr__(self) -> str:
        """
        Возвращает строку для воссоздания объекта шерстяной пряжи.

        :return: строка для создания экземпляра класса
        """
        return f"{self.__class__.__name__}(name={self._name!r}, length={self._length!r}, weight={self._weight!r}, wool_percentage={self._wool_percentage!r})"


if __name__ == "__main__":
    # Write your solution here
    pass
