user_input = int(input())
div_list = []

for divider in range(2, (user_input // 2)):
    if user_input % divider == 0:
        div_list.append(divider)

print(div_list)
