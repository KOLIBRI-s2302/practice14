text1 = input()
list_text1 = text1.split(' ')

text2 = input()
list_text2 = text2.split(' ')

interval1 = int(input())
interval2 = int(input())

if interval2 > len(list_text1):
    print('Out of list range')
    exit()

if interval1 < 0:
    print('Out of list range')
    exit()

for iterator in range(interval2,interval1-1,-1):
   list_text2.append(list_text1[iterator])

del list_text1[interval1:interval2+1]

print(list_text1)
print(list_text2)

