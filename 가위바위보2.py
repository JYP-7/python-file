import random
c = ["가위", "바위", "보"]


#사용자가 입력을 하면 입력한 값과 랜덤으로 나온 값과 비ㅣ교해서
#승/패를 만듭니다.
#1. 게임시작
#   1.3판2선승제
#   2.단일 게임
#심화 3. 묵찌빠

while True:
    n = int(input("1. 게임시작 2. 게임종료 : "))
    if n == 1 :
        
        cpu=0
        user_win=0
        while 1:
            m = int(input("1. 3판2선승제 2. 단일 게임 3. 묵찌빠 4. 이전 메뉴 : "))

            if m==1:
                user = input("가위~! 바위~! 보!! : ")
                a = random.choice(c)
                if user == a:
                    print(f"컴퓨터는 {a}")
                    print(f"당신은 {user}")
                    print("비겼습니다.")
                elif (a=="가위" and user =="보") or (a=="바위" and user=="가위") or (a=="보" and user=="바위")   :
                    print(f"컴퓨터는 {a}")
                    print(f"당신은 {user}")
                    print("당신이 졌습니다.")
                    cpu +=1
                elif (a=="가위" and user =="바위") or (a=="바위" and user=="보") or (a=="보" and user=="가위") :
                    print(f"컴퓨터는 {a}")
                    print(f"당신은 {user}")
                    print("당신이 이겼습니다.")
                    user_win +=1
                else :
                    print("잘못 입력하셨습니다.")
                if cpu ==2:
                    print("컴퓨터의 승리입니다.")
                    print("YOU LOSE!")
                    break
                if user_win ==2:
                    print("당신의 승리입니다.")
                    print("YOU WIN!")
                    break
            elif m==2:
                print("단판 승부입니다!!")
                a = random.choice(c)
                user = input("가위~! 바위~! 보!! : ")
                if user == a:
                    print(f"컴퓨터는 {a}")
                    print(f"당신은 {user}")
                    print("비겼습니다.")
                elif (a=="가위" and user =="보") or (a=="바위" and user=="가위") or (a=="보" and user=="바위")   :
                    print(f"컴퓨터는 {a}")
                    print(f"당신은 {user}")
                    print("당신이 졌습니다.")
                    break
                elif (a=="가위" and user =="바위") or (a=="바위" and user=="보") or (a=="보" and user=="가위") :
                    print(f"컴퓨터는 {a}")
                    print(f"당신은 {user}")
                    print("당신이 이겼습니다.")
                    break
                else :
                    print("잘못 입력하셨습니다.")
            elif m==3:
                print("묵찌빠입니다!")
                a = random.choice(c)
                user = input("가위~! 바위~! 보!! : ")
                while True:
                    
                    if (a=="가위" and user =="보") or (a=="바위" and user=="가위") or (a=="보" and user=="바위")   :
                        
                        print(f"컴퓨터는 {a}")
                        print(f"당신은 {user}")
                        print("컴퓨터 차례입니다.")
                        a = random.choice(c)
                        user = input("가위~! 바위~! 보!! : ")
                    

                        if user == a:
                            print(f"컴퓨터는 {a}")
                            print(f"당신은 {user}")
                            print("컴퓨터가 이겼습니다.")
                            break
                        
                        
                        
                           
                        
                    elif (a=="가위" and user =="바위") or (a=="바위" and user=="보") or (a=="보" and user=="가위") :
                        

                        print(f"컴퓨터는 {a}")
                        print(f"당신은 {user}")
                        print("당신의 차례입니다.")
                        a = random.choice(c)
                        user = input("가위~! 바위~! 보!! : ")
                        

                        if user == a:
                            print(f"컴퓨터는 {a}")
                            print(f"당신은 {user}")
                            print("당신이 이겼습니다.")
                            break
                            
                            
                        
                            
                            

                    elif user == a:
                        print(f"컴퓨터는 {a}")
                        print(f"당신은 {user}")
                        print("비겼습니다.")
                        a = random.choice(c)
                        user = input("가위~! 바위~! 보!! : ")
                        
                               
                    
                   

            else :
                print("잘못 입력하셨습니다.")
                break
                
    if n ==2:
        print("게임을 종료합니다.")
        break
