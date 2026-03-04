max_num = 0
lst = [int(input()) for _ in range(9)]

max_num = int(max(lst))
idx = lst.index(max_num)

print(max_num)
print(idx+1)