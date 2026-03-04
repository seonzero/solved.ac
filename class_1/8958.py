t = int(input())

for _ in range(t):
    str = input()

    score = 0
    total = 0
    for i in str:
        if i == 'O':
            score += 1
            total += score
        else:
            score = 0
    
    print(total)