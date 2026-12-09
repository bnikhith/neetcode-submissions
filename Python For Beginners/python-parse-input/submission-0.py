from typing import List

def read_integers() -> List[int]:
    l = input().split(",")
    nums = []
    for num in l:
        nums.append(int(num))
    return nums

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
