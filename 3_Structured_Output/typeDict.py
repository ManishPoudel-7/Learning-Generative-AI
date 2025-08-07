from typing import TypedDict

class Person(TypedDict):
    name : str
    age : int

newPerson : Person = {'name':'Manish' , 'age':21}
print(newPerson)