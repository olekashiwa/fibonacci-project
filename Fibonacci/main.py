# -*- coding: utf-8 -*- 
from Fibonacci.call.caller import call_fib 
 
try: 
    n = int(input("Введите номер числа Фибоначчи (n): ")) 
    result = call_fib(n) 
    print(f"F({n}) = {result}") 
except ValueError: 
    print("Ошибка: введите целое число.") 
except Exception as e: 
    print(f"Произошла ошибка: {e}") 
