# Problem: CCC '17 J1 - Quadrant Selection (ccc17j1)
# Problem URL: https://dmoj.ca/problem/ccc17j1
# Submission: 3319925 (https://dmoj.ca/submission/3319925)
# Language: Python (PY3)
# Submitted: January 24, 2021 at 04:24:09 PM UTC

#CCC '17 J1 - Quadrant Selection

num1 = int(input())
num2 = int(input())

if num1 > 0 and num2 > 0:
    print("1")
elif num1 > 0 and num2 < 2:
    print("4")
elif num1 < 0 and num2 > 0:
    print("2")
else:
    print("3")