user_input = input()
digits = user_input.split(' ')
all_sum_odd = 0
all_sum_unodd = 0

for digit in digits:
    if int(digit) % 2 == 0:
        all_sum_odd += int(digit)
    if int(digit) % 2 != 0:
        all_sum_unodd += int(digit)

print(all_sum_odd)
print(all_sum_unodd)
