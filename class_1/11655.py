str = input()

# print(f'A: {ord('A')}, Z: {ord('Z')}')
# print(f'A: {ord('a')}, Z: {ord('z')}')

for i in str:
    ascii = ord(i)
    
    #대문자
    if 65 <= ascii and ascii<= 90:
        num = ascii + 13
        if num>90:
            num-=26
        print(chr(num), end="")
    
    #소문자
    elif 97 <= ascii and ascii <=122:
        num = ascii + 13
        if num>122:
            num-=26
        print(chr(num), end="")
    
    #공백
    elif i == ' ':
        print(' ', end='')
    
    #숫자
    else:
        print(i, end='')