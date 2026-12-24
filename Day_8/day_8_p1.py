seed = "rhkgtncq"
seed_list = list(seed)

passwd_start = 1320
passwd_len = 16

total_len = passwd_start + passwd_len - 1

count = 1
while len(seed_list) < total_len:
    sub_arr = "".join(reversed(seed_list[count-1:count-1+count]))
    seed_list.extend(sub_arr)    
    count += 1

print("".join(seed_list[passwd_start-1:passwd_start-1 + passwd_len]))

# Answer: qckhtgkcntgrrkhh