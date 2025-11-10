user_input = input()

new_digits = []
mark = user_input.find('3')
user_input1 = user_input[0:mark]
user_input2 = user_input[mark + 1:len(user_input)]
user_input = user_input1 + user_input2
digits = user_input.split(' ')

print(digits)
