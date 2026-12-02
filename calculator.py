# calculator.py
import math

def add(a, b):
    """Сложение двух чисел"""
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
