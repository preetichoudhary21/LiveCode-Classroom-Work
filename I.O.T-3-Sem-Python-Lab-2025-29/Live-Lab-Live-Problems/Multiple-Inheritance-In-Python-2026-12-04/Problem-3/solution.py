# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 3 (Constructor in Two Parent Classes)
# Score: 1/1 (6/6 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 10:03 AM

# Write your Python solution below
class Father:
    def __init__(self,father_name):
        self.father_name=father_name
class Mother:
    def __init__(self , mother_name):
        self.mother_name=mother_name
class Child(Father,Mother):
    def __init__(self,father_name,mother_name):
        Father.__init__(self,father_name)
        Mother.__init__(self,mother_name)

    def display(self):
        print(self.father_name)
        print(self.mother_name)
obj1=Child("papa","mumma")
obj1.display()