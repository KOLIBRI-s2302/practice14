lines = []
unique_words = {}

while True:
    user_input = input()
    if user_input == '':
        break
    else:
        lines.append(user_input + ' ')

text = ''.join(lines)
list_text = text.split(' ')

for word in list_text:
    if word not in unique_words:
        unique_words[word] = 0

for word in unique_words:
    counter = 0
    for innate_word in list_text:
        if innate_word == word:
            unique_words[word] += 1

unique_words = dict(sorted(unique_words.items(), key=lambda x: x[1]))
del unique_words['']

for counter in unique_words.keys():
    print(counter.lower())
