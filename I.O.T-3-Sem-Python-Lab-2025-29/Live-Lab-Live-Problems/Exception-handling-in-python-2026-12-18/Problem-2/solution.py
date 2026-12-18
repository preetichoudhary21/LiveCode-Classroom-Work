# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Valid Integer Input (ValueError))
# Score: Submitted (Evaluation Completed)
# Synced: Friday, December 18, 2026 at 9:45 AM


try:
    age=int(input("enter age"))
    if age>=0 and age<=100:
        print("your age is:" , age)
    else:
        raise ValueError
except ValueError:
    print("something went wrong")
finally:
    print(" the 'try except' is finished")

