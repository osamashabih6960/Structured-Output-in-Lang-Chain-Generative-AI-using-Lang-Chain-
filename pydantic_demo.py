from pydantic import BaseModel

class Student(BaseModel):
    
    name: str = "Osama"
    
# new_student = {'name': 'Osama'}
new_student = {}


student = Student(**new_student)

print(student) 
# print(type(student))