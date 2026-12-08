def dec_to_oct(num: int) -> int:    

    orig_num = num

    if num == 0:
        return 0

    oct_num = []

    while num > 0:
        remainder = num % 8
        oct_num.append(str(remainder))
        num = num // 8

    oct_num.reverse()

    oct_rep = int("".join(oct_num))

    if oct_rep > 9999:
        return orig_num
    
    return oct_rep

def zero_to_seven(num: int) -> int:
    str_num = str(num)

    res = str_num.replace("0", "7")

    return int(res)

def one_to_nine(num: int) -> int:
    str_num = str(num)
    
    res = str_num.replace("1", "9")

    return int(res)
    
def bksp(num: int) -> int:
    return num // 10

def multiply_nine(num: int) -> int:
    if num * 9 > 9999:
        return num
    return num * 9

def divide_two(num: int) -> int:
    return num // 2

def append_four(num: int) -> int:
    list_num = list(str(num))
    list_num.append("4")

    new_num = int("".join(list_num))

    if new_num > 9999:
        return num

    return new_num

def append_nine(num: int) -> int:
    list_num = list(str(num))
    list_num.append("9")
    
    new_num = int("".join(list_num))

    if new_num > 9999:
        return num

    return new_num

def multiply_eight(num: int) -> int:
    if num * 8 > 9999:
        return num
    return num * 8

buttons = [dec_to_oct, zero_to_seven, one_to_nine, bksp, multiply_nine, divide_two, append_four, append_nine, multiply_eight]

reachable = {0}
current_level = {0}

# Algorithm Idea: Utilize a form of BFS to explore every state of number results and store them in a set
# For part 2: We fully utilize BFS by using a while loop to track visited numbers and numbers left to explore

while current_level:
    next_level = set()

    for num in current_level:
        for button in buttons:
            res = button(num)

            if res not in reachable:
                next_level.add(res)
                reachable.add(res)

    current_level = next_level

print(sum(reachable))

# Answer: 39690633