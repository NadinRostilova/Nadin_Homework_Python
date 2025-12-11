import math

def square(side):
    area = side * side
    if not isinstance(side, int):
        area = math.ceil(area)
    return area

# Пример использования:
print(square(4))      # Целое число, вернет 16
print(square(4.2))    # Не целое число, площадь округляется вверх