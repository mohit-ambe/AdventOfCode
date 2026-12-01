file = open("input.txt", "r")
myin = [line.strip() for line in file.readlines()]
file.close()

freq = {}
for num in list(map(int, myin)):
    freq[num] = freq.get(num, 0) + 1

modes = [k for k, _ in sorted(freq.items(), key=lambda item:item[1])]

print(modes[-1] * modes[-2] * modes[-3])
print(modes[0] * modes[1] * modes[2])
