from typing import TypeVar
T= TypeVar('T',int , float)


def square(a:'T')->T:
    return a*a
print(square(12))
print(square(3.5))