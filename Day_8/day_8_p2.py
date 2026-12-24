seed = "rhkgtncq"
seed_length = len(seed)

passwd_start = 1320 + 100000000000000
passwd_len = 16

import math

def find_iteration(index, seed_len):
    return math.ceil((-1 + math.sqrt(1 + 8 * (index - seed_len))) / 2)

def get_char(index, seed):
    n = find_iteration(index, seed_length)
    while n > 0:
        prev_len = n * (n - 1) // 2 + seed_length

        if index > prev_len:
            j = index - prev_len
            index = 2 * n - j
            
        n -= 1
    return seed[index-1]

new_passwd = []

for i in range(passwd_start, passwd_start + passwd_len):
    new_passwd.append(get_char(i, seed))

print("".join(new_passwd))

# Notes for myself:

# rhkgtncq r kh tgk cntg rqcnt hkrqcn

# Summation Formula:
# n(n + 1) / 2
# 5 steps --> 15 extra length

# Formula to calculate previous index: 2 * n - j (n is step number, j is position in appended string)

# Answer: kgthkrqtncthkrqc