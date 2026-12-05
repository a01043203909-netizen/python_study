n= int(input("n*n행렬의 n값을 입력하시오.: "))

matrix = []

for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# input().split()으로 문자열을 공백 기준으로 분리 -> map으로 문자열을 정수로 변환. -> 그 값들을 리스트에 저장.
# append로 한 행씩 matrix에 추가.


def min(a,b):
    if a<=b:
        return a
    else:
        return b


#행렬 c는 최소 경로를 저장하는 행렬 / 행렬 m은 각 칸마다 고유한 weight 가짐. (min_path의 parameter m으로 받음.)
def min_path(m, n):
    c = [[0]*n for _ in range(n)]  
    # [0]*n -> 0을 n개 가진 리스트 / for_ in range(n) -> 그 만든 리스트를 n번 반복.
    # n=3이면, [0]*3 -> [0,0,0]  / for_ in range(3) -> [[0,0,0],[0,0,0],[0,0,0]]

    c[0][0] = m[0][0]
    
    #첫 번째 열 채우기 - 위에서 아래로만 이동 가능하니까 c행렬에 누적값 저장 
    for i in range(1, n):
        c[i][0] = m[i][0] + c[i-1][0]  # m[i][0]는 현 위치의 값, c[i-1][0]는 위에 있던 값. 

    #첫 번째 행 채우기 - 얘도 마찬가지로 왼->오만 가능하니까 확정된 값 저장 가능.
    for j in range(1,n):
        c[0][j] = m[0][j] + c[0][j-1]

    #나머지 칸
    for i in range(1,n):
        for j in range(1,n):
            c[i][j] = m[i][j] + min(c[i-1][j], c[i][j-1])

    #c행렬 출력
    print("\nc행렬")
    for row in c:
        print(row)
        
    return c[n-1][n-1]



print("\n행렬 m의 최소 경로 값: ", min_path(matrix, n))
