# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Smart Device Hierarchy (Multilevel + Multiple))
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 9:20 AM

# Write your Python solution below
class Device:
    def power_on(self):
        print("Device is on")
class Phone (Device):
    def call(self):
        print("Making a call")
class FitnessTracker:
    def track_steps(self):
        print("Counting steps")
class SmartWatch(Phone, FitnessTracker):
    def show_time(self):
        print("showing time")
c1=SmartWatch()
c1.power_on()
c1.call()
c1.track_steps()
c1.show_time()