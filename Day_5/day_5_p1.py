def dec_to_oct(num: int) -> int:

    if num == 0:
        return 0

    oct_num = []

    while num > 0:
        remainder = num % 8
        oct_num.append(str(remainder))
        num = num // 8

    oct_num.reverse()

    return int("".join(oct_num))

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
    return num * 9

def divide_two(num: int) -> int:
    return num // 2

def append_four(num: int) -> int:
    list_num = list(str(num))
    list_num.append("4")
    return int("".join(list_num))

def append_nine(num: int) -> int:
    list_num = list(str(num))
    list_num.append("9")
    return int("".join(list_num))

def multiply_eight(num: int) -> int:
    return num * 8

buttons = [dec_to_oct, zero_to_seven, one_to_nine, bksp, multiply_nine, divide_two, append_four, append_nine, multiply_eight]

reachable = {0}
current_level = {0}

# Algorithm Idea: Utilize a form of BFS to explore every state of number results and store them in a set
for _ in range(3):
    next_level = set()

    for num in current_level:
        for button in buttons:
            res = button(num)
            next_level.add(res)
            reachable.add(res)

    current_level = next_level

print(sum(reachable))

# Answer: 29137