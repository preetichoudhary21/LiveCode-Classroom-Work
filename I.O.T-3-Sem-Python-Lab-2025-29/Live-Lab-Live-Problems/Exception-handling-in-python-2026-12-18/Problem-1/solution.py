# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Safe Division (ZeroDivisionError))
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 9:13 AM

# Write your Python solution below
num1=int(input())
num2=int(input())
try:
    if num2==0:
        print("cannot divide by zero!")
    else:
        print(num1/num2)
except:
    print("Somthing went wrong")
finally:
    print("The 'try execpt' is finishes")
