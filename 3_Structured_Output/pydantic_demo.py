from pydantic import BaseModel , EmailStr , Field
from typing import Optional

class Student(BaseModel):
    name  : str = 'Manish'
    age : Optional[int] = None
    email : EmailStr
    cgpa : float = Field(gt = 0 , lte = 10 , description='Float number to represent the CGPA of the student')

# newStudent = {'name':'Indo'}
newStudent = {'age' : 21 , 'email' : 'a@gmail.com' , 'cgpa' : 10}       # Type Coercing is done here i.e we want int but if you pass '21' it will automatically convert it to int Smart enough  

student = Student(**newStudent)

print(student)