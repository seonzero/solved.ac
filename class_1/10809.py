word = input()
lst = [-1] * 26

for i in range(len(word)):
    #a~z
    num = ord(word[i]) - 97

    #등장숫자 위치시키기
    if lst[num] == -1:
        lst[num] = i

for i in lst:
    print(i, end=" ")