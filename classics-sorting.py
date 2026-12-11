# Problem: Sorting (a4b1)
# Problem URL: https://dmoj.ca/problem/a4b1
# Submission: 3556091 (https://dmoj.ca/submission/3556091)
# Language: Python (PY3)
# Submitted: April 11, 2021 at 10:10:26 PM UTC

num = int(input())

num_list = []

for i in range(num):
    num_list.append(int(input()))

num_list = sorted(num_list)


for i in range(num):
    print(num_list[i])