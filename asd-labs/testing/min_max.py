import math

def min_max(lst):
    if len(lst) == 0: raise ValueError("Input list must be more than 0 elements")
    if len(lst) == 1: return lst[0], lst[0]
    min = lst[0]
    max = lst[0]
    for item in lst:
        if item < min: min = item
        elif item > max: max = item
    return min, max
