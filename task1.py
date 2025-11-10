lines = []
counter = 0
while counter < 10:
    user_input = input()
    lines.append(user_input)
    counter += 1

text = ''.join(lines)
print(lines)

new_lines = []
for digit in range(1, len(lines) - 1):
    new_lines.append(int((lines[digit - 1])) + int((lines[digit + 1])))

print(new_lines)
