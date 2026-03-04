str = input()

#단어는 공백 한 개로 구분되며,
cnt = str.count(' ')

#또한 문자열은 공백으로 시작하거나 끝날 수 있다.
if str[0]==' ':
    cnt -=1
if str[-1]==' ':
    cnt -=1

#공백이 2개면 단어는 3개
#사과 바나나 수박
print(cnt+1)