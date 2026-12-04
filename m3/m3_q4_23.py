a = 10
b = 1
x = []

while b <= 3:
    y = divmod(a, b)
    y = list(y)
    x += y
    b += 1

x = tuple(x)
print(x)
