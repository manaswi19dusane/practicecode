#searching
from typing import TypeVar,List

T=TypeVar('T')

def search(arr: List[T],Key: T): 
    for item in arr:
        if item==Key:
            return"Found"
    return"Not found"
    
print(search([1,2,3,4],3))
print(search(["apple",'banana'],'banana'))

