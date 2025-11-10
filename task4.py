user_input = input()
user_input = user_input + ' '
words = []
new_words = []
final_words = []

while user_input != '':
    mark = user_input.find(' ')
    words.append(user_input[0:mark])
    user_input = user_input[mark + 1:len(user_input)]

for word in words:
    if word.endswith('...'):
        word = word[:-3]
        new_words.append(word)
        continue

    if word.endswith('?!'):
        word = word[:-2]
        new_words.append(word)
        continue

    if word.endswith((',', ':', ';', '!', '?', '.')):
        word = word[:-1]
        new_words.append(word)
    else:
        new_words.append(word)

for word in new_words:
    if word not in final_words:
        final_words.append(word)

print(final_words)
