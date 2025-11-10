user_input = input()
digits = user_input.split(' ')
all_sum = 0

for digit in digits:
    all_sum += int(digit)

print(all_sum / (len(digits)))
