T = int(input())

for t in range(T):
    n = int(input())
    # 30*30 이중리스트 만들어주고 
    matrix =[[0 for _ in range(31)] for _ in range(31)]
    print(matrix)

    #n개의 영역 색칠해주기 
    cnt = 0
    for _ in range(n):
        x1, x2, y1, y2, color = map(int, input().split())
        
        for i in range(x1, y1+1):
            for j in range(x2, y2+1):
                matrix[i][j] += 1

                if matrix[i][j] == 2:
                    cnt += 1


    #색칠 끝
    #2번 색칠된 영역 찾기
    print(f'#{t+1} {cnt}')


