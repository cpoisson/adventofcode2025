# AOC 2025 Day 1

with open('input1.txt', 'r') as file:
    lines = file.readlines()

# Part 1
# Turn the dial based on the instructions, starting from 50
# Dial range is 0-99
# Each time the dial lands on 0, increment the count
# Each tine the dial crosses 0, it should also count

dial_position = 50
count = 0
for line in lines:
    direction = -1 if line[0] == 'L' else 1
    dial_position = (dial_position + direction * int(line[1:])) % 100
    if dial_position == 0:
        count += 1
print(count)

# Part 2
# Turn the dial based on the instructions, starting from 50
# Dial range is 0-99
# Each time the dial lands on 0, increment the count
# Each tine the dial crosses 0, it should also count

dial_position = 50
count = 0
for line in lines:
    direction = -1 if line[0] == 'L' else 1
    dial_steps = int(line[1:])
    for _ in range(dial_steps):
        dial_position = (dial_position + direction) % 100
        if dial_position == 0:
            count += 1
print(count)
