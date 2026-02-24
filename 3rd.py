from typing import TypeVar

T=TypeVar('T')
def add(a: T, b: T)-> T:
    return a + b

print(add(5, 10))
print(add(5.1,5.3))
print(add("ama","zept"))
