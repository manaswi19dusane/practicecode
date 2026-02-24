from typing import TypeVar

T=TypeVar('T')

def get_first_ele(Seq:list[T])->T:
    "Retrive the first element  from a list of any type"
    return Seq[0]


print(get_first_ele([1,2,3]))
print(get_first_ele(['a','b','c','d']))