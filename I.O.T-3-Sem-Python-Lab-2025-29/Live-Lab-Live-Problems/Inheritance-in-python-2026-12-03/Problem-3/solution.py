# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 3 (Q.3 Vehicle System)
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Thursday, December 3, 2026 at 10:04 AM

# Write your Python solution below
class Vehicle:
    def start(self):
        print(f" {self.name} is starting...")
class Car(Vehicle):
    name="car"
class Bike(Vehicle):
    name="bike"
obj1=Car()
obj1.start()
obj2=Bike()
obj2.start()