# Problem: Another Contest 7 Problem 1 - Lonely Users (acc7p1)
# Problem URL: https://dmoj.ca/problem/acc7p1
# Submission: 3557676 (https://dmoj.ca/submission/3557676)
# Language: Python (PY3)
# Submitted: April 12, 2021 at 04:11:21 PM UTC

# Another Contest 7 Problem 1 - Lonely Users

num = int(input())

num_list = []

for i in range(num):
    num_list.append(int(input()))

for i in range(num):
    if num_list[i] == 2:
        print(num_list[i])
    else:
        print(num_list[i] - 1)