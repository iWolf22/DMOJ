# Problem: DMPG '18 B1 - Pizza Orders (dmpg18b1)
# Problem URL: https://dmoj.ca/problem/dmpg18b1
# Submission: 3557688 (https://dmoj.ca/submission/3557688)
# Language: Python (PY3)
# Submitted: April 12, 2021 at 04:15:37 PM UTC

import math

num1,num2,num3 = list(map(int,input().split()))

print(math.ceil(num1 / 3) + math.ceil(num2 / 3) + math.ceil(num3 / 3))