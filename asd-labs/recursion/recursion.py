import math
from test_utils import test_all

# Implementare `sum_numbers(a,b)` (somma di tutti i numeri interi compresi tra `a` e `b`) in modo *ricorsivo*
def sum_numbers(a,b):
    if a == b:
        return a
    return a + sum_numbers(a + 1, b)

# Implementare `pow(a,n)` (elevamento a potenza) in modo *ricorsivo*
def pow(a, n):
    if n == 1:
        return a
    return a * pow(a, n - 1)

# Implementare `list_contains(lst,elem)` (funzione che restituisce `True` 
# se `elem` è contenuto nella lista `lst` o `False` altrimenti) in modo *ricorsivo*
def list_contains(lst, elem):
    if len(lst) == 0:
        return False
    elif lst[0] == elem:
        return True
    else:
        return list_contains(lst[1:], elem)

# Implementare `palindrome(string)` (funzione che restituisce `True` se `string` è una stringa palindroma) 
# in modo *ricorsivo*
def palindrome(s):
    string = s.lower().replace(" ", "")
    if len(string) <= 1:
        return True
    elif string[0] != string[-1]:
        return False
    else:
        return palindrome(string[1:-1])

# Implementare `filter(lst,pred)` (funzione che restituisce una nuova lista con soli gli elementi di `lst` 
# che soddisfano la funzione predicato `pred`) in modo ricorsivo
def list_filter(lst,pred):
    if len(lst) == 0:
        return []
    elif pred(lst[0]) == True:
        return [lst[0]]+ list_filter(lst[1:], pred)
    else:
        return list_filter(lst[1:], pred)

sum_numbers_tests = {
    "sum(2,4)": ((2,4), 9),
    "sum(2,6)": ((2,6), 20)
}
pow_tests = { 
    "pow(2,3)": ((2,3), 8),
    "pow(3,2)": ((3,2), 9),
    "pow(3,3)": ((3,3), 27)
}
contains_tests = {
    "empty list": (([],0), False), 
    "list[2, 5, 8],2": (([2, 5, 8],2), True),
    "list[2, 5, 8],4": (([2, 5, 8],4), False)
}
palindrome_tests = {
    "Angolo bar a Bologna": (("Angolo bar a Bologna",), True),
    "Voglio andare al mare": (("Voglio andare al mare",), False)
}
def even(x): return x%2==0
filter_tests = {
    "keep evens": ((list(range(0,10)), even), [0,2,4,6,8]),
    # add more tests
}

# Main: test delle funzioni
if __name__ == "__main__":
    test_all(sum_numbers_tests, sum_numbers) # OK
    test_all(pow_tests, pow) # OK
    test_all(contains_tests, list_contains)
    test_all(palindrome_tests, palindrome)
    test_all(filter_tests, list_filter)
