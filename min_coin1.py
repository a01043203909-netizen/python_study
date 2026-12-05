
# 둘 중 비교해서 최솟값 출력하는 함수
def min(a,b):
    if a<=b:
        return a
    else:
        return b


# 최소 동전 개수 구하는 함수
def min_coin(n):
    coin = [-1]*(n+1)   #index가 0부터 시작하니까 n+1으로 써줌.
    coin[0] = 0

    for i in range(1,n+1):    # range(a,b)는 a~b-1까지니까 여기도 n+1.
        temp1 = float('inf')
        temp2 = float('inf') 

        if i>=2 and coin[i-2] !=-1:
            temp1 = coin[i-2]+1
        if i>=5 and coin[i-5] != -1:
            temp2 = coin[i-5]+1

        coin[i] = min(temp1, temp2)     # coin[i] = min(coin[i-2], coin[i-5]) + 1과 동일한 동작

        if coin[i] == float('inf'):
           coin[i] = -1

    return coin[n]


# 예시: i=2일 때, temp1=coin[0]+1 = 1 , 따라서 coin[2] = min(1, 무한대) = 1


n = int(input("거스름돈을 입력해주세요: "))

change = min_coin(n)


if change == -1:
    print("거스름돈을 줄 수 없습니다.")
else:
    print("최소 동전 개수:", change)

