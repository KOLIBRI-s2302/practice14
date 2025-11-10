def sorting(text):
    ntext = []
    text_sorted = ''
    for literal in text:
        ntext.append(literal)
    ntext.sort()
    for literal in ntext:
        text_sorted = text_sorted + literal
    print(text_sorted)


def main():
    text = input()
    sorting(text)


main()
