numbers = list(map(int, input().split()))
command = input()

direction = command[0]
shift = int(command[1:])

if direction == 'R':
    shift = shift % len(numbers)
    numbers = numbers[-shift:] + numbers[:-shift]

elif direction == 'L':
    shift = shift % len(numbers)
    numbers = numbers[shift:] + numbers[:shift]

print (numbers)