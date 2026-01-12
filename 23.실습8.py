#내장/외장 라이브러리
import random #내장 라이브러리
a = random.randint(1,100)  #1부터 100까지 정수값 반환
#업앤다운  1번 누르면 시작 2번 누르면 종료

while True:
    x=int(input("1. 게임시작  2. 게임종료"))
    if x==1:
        print("게임을 시작합니다.")
        q=0
        t=random.randint(1,100)
        while True:
            q+=1
            k = int(input("숫자를 맞춰보세요! :"))
            
            if k==t :
                print(f"정답입니다! 정답은{t}이고, 시도횟수는 {q}번입니다.")
                break    #break 걸어서 첫번째 while문으로 나왔다.
            elif k>t:
                print("DOWN!")
                
            elif k<t:
                print("UP!")
                

    elif x==2:
        print("게임을 종료합니다.")
        break
    else:
        print("잘못 입력하셨습니다.")