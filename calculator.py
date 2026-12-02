# calculator.py
import math

def add(a, b):
    """Сложение двух чисел (объединённая версия после слияния)"""
    return a + b

def subtract(a, b):
    """Вычитание двух чисел"""
    return a - b

def multiply(a, b):
    """Умножение двух чисел"""
    return a * b

def divide(a, b):
    """Деление с обработкой деления на ноль"""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b

def power(base, exp):
    """Возведение в степень"""
    return base ** exp

def sqrt(x):
    """Квадратный корень с проверкой отрицательного числа"""
    if x < 0:
        raise ValueError("Корень из отрицательного числа не существует")
    return math.sqrt(x)

def sin(x):
    """Синус (x в радианах)"""
    return math.sin(x)

def modulo(a, b):
    """Остаток от деления"""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a % b

def cos(x):
    """Косинус (x в радианах)"""
    return math.cos(x)

def floor(x):
    """Округление в меньшую сторону"""
    return math.floor(x)

def ceil(x):
    """Округление в большую сторону"""
    return math.ceil(x)

_memory = 0.0

def memory_add(x):
    """m+ — добавить в память"""
    global _memory
    _memory += x
    return _memory

def memory_subtract(x):
    """m- — вычесть из памяти"""
    global _memory
    _memory -= x
    return _memory

def memory_clear():
    """mc — очистить память"""
    global _memory
    _memory = 0.0
    return _memory

def memory_recall():
    """mr — показать значение из памяти"""
    return _memory

if __name__ == '__main__':
    print("=== Добро пожаловать в Калькулятор ===")
    while True:
        print("\nВыберите операцию:")
        print("1. Сложение (+)")
        print("2. Вычитание (-)")
        print("3. Умножение (*)")
        print("4. Деление (/)")
        print("5. Квадратный корень")
        print("6. Возведение в степень")
        print("0. Выход")
        
        choice = input("Ваш выбор (0-6): ")
        
        if choice == '0':
            print("До свидания!")
            break
            
        if choice in ('1', '2', '3', '4', '6'):
            try:
                a = float(input("Введите первое число: "))
                b = float(input("Введите второе число: "))
                if choice == '1': print("Результат:", add(a, b))
                elif choice == '2': print("Результат:", subtract(a, b))
                elif choice == '3': print("Результат:", multiply(a, b))
                elif choice == '4': print("Результат:", divide(a, b))
                elif choice == '6': print("Результат:", power(a, b))
            except ValueError as e:
                print("Ошибка:", e)
            except Exception:
                print("Неверный ввод! Введите числа.")
                
        elif choice == '5':
            try:
                x = float(input("Введите число: "))
                print("Результат:", sqrt(x))
            except ValueError as e:
                print("Ошибка:", e)
            except Exception:
                print("Неверный ввод! Введите число.")
        else:
            print("Неверный пункт меню, попробуйте снова.")
