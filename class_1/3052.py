lst =  [int(input()) for _ in range(10)]
nameoge = []
# print(f'lst: {lst}')


for i in lst:
    n = i %42
    # print(f'i: {i}, n:{n}')
    if n not in nameoge:
        nameoge.append(n)

print(len(nameoge))