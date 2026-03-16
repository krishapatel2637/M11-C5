a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))

multiple1 = []
multiple2 = []

for i in range(1, 21):
    multiple1.append(a * i)

for i in range(1, 21):
    multiple2.append(b * i)

print(multiple1)
print(multiple2)

common = []

for i in multiple1:
    for j in multiple2:
        if i == j and i not in common:
            common.append(i)

print(common)

lcm = common[0]

for i in common:
    if i < lcm:
        lcm = i

print(f"The LCM of {a} and {b} is {lcm}.")