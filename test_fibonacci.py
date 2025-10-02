# -*- coding: cp866 -*- 
import sys 
sys.path.append('.') 
from Fibonacci.fib import fibonacci 
 
def test_fibonacci(): 
    assert fibonacci(0) == 0 
    assert fibonacci(1) == 1 
    assert fibonacci(5) == 5 
    assert fibonacci(10) == 55 
 
if __name__ == "__main__": 
    test_fibonacci() 
    print("Все тесты пройдены!") 
