coffee= 10

while True:
    money=int(input("돈을 넣어주세요\n"))
    if money == 300:
        print("커피를 줍니다.\n")
        coffee-=1
        print("(남은 커피양: %d개)\n" % coffee)
        print("="*50)
        
    elif money>300:
        print("거스름돈 %d를 주고 커피를 줍니다.\n" %(money-300))
        coffee-=1
        print("(남은 커피양: %d개)\n" % coffee)
        print("="*50)
        
    else:
        print("돈이 부족합니다.\n")
       #print("남은 커피 양은 %d개입니다.\n" % coffee)
        print("="*50)
    if coffee==0:
        print("커피가 다 떨어졌습니다. 판매를 중지합니다.")
        break
