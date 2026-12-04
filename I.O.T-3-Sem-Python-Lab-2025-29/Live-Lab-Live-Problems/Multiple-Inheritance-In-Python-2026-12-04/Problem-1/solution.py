# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Q1. Person Information)
# Score: 1/1 (6/6 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 9:29 AM

# Write your Python solution below
class Father:
    def get_name(self,name):
        print(name)
class Mother:
    def get_age(self,age):
        print(age)
class Student(Father,Mother):
    pass
obj1=Student()
obj1.get_name("Preeti")
obj1.get_age(19)
