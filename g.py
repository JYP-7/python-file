import random
while True:
    l=[]
    q=0
    t=random.randint(1,50)
    while True:
        q +=1
        try:
            k = int(input("숫자를 맞춰보세요!(범위는 50까지입니다.) :"))
        except ValueError:
            print("숫자를 입력하세요")
            
        else:
                if k==t:
                    print(f"정답입니다! 정답은{t}이고, 시도횟수는 {q}번입니다.")
                    
                    name = input("이름을 입력해주세요 :")
                    l.append([q,name])
                    break
                    
                elif k>t:
                    print("DOWN!")
                elif k<t:
                    print("UP!")
     
        
    retry=int(input("게임을 다시 하시겠습니까? 1. 예  2. 아니오"))
    if retry == 2:
        break