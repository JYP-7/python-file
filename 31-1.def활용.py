import random #내장 라이브러리
def game(x,l):
    
    
    print("게임을 시작합니다.")      
    while x==4:
        t=random.randint(1,50000)
        while True:
            k = int(input("숫자를 맞춰보세요. (범위는 알려드리지 않습니다.) :"))
            if k==t:
                print(f"정답입니다! 정답은{t}입니다.")
                print("모든 것을 완료하셨습니다.")
                print("게임을 종료합니다.")
                exit() 
            elif k>t:
                print("DOWN!")
            elif k<t:
                print("UP!")
    a= int(input("난이도를 선택해주세요 : 1. 쉬움 2. 보통 3. 어려움 : "))
    if a ==1:
            while True:
                df = 50
                q=0
                t=random.randint(1,df)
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

                        hint(q,t,df)
                    
                retry=int(input("게임을 다시 하시겠습니까? 1. 예  2. 아니오"))
                if retry == 2:
                    break                    
    elif a==2:
            while True:
                df = 100
                q=0
                t=random.randint(1,df)
                while True:
                    q +=1
                    try:
                        k = int(input("숫자를 맞춰보세요!(범위는 100까지입니다.) :"))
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
                        hint(q,t,df)
                retry=int(input("게임을 다시 하시겠습니까? 1. 예  2. 아니오"))
                if retry == 2:
                    break
    elif a==3:
            while True:
                df=500
                q=0
                t=random.randint(1,df)
                while True:
                    q +=1
                    try:
                        k = int(input("숫자를 맞춰보세요!(범위는 500까지입니다.) :"))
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
                        hint(q,t,df)

                            
                retry=int(input("게임을 다시 하시겠습니까? 1. 예  2. 아니오"))
                if retry == 2:
                    break
    return l


def hint(q,t,dif):
    hint_q = q % 5
    num = dif /2

    if hint_q ==0:
        hint=input("힌트가 필요하신가요? Y/N :")
        hint=hint.upper()
        if hint == "Y":
            select=int(input("1. 범위 절반으로 줄이기  2. 짝수/홀수  3. 10단위 :"))
            if select == 1:
                if t>= num:
                    print(f"{num}이상입니다!")
                else :
                    print(f"{num}미만입니다!")
            elif select == 2:
                if t%2==0:
                    print("짝수입니다!")
                else :
                    print("홀수입니다!")
            elif select == 3 :
                ran = int(dif / 10)
                share = t // 10
                for j in range(1,ran):                                   
                    if share== j :
                        print(f"정답은 {j}0대 입니다!")

            else:
                print("잘못 입력하셨습니다. 힌트는 없습니다.")


def num_input(a):
    print(a,end="")
    o=int(input(": "))
    return o

def mastermode (x,l):
    print("--- 관리자 모드 ---")
    master=int(input("1. 랭킹 초기화  2. 최고 난이도 실행 : "))
    if master == 1:
        print("정말 초기화하시겠습니까?")
        really=int(input("초기화시 모든 랭킹이 사라집니다. 1. 예 2. 아니오 : "))
        if really ==1:
            l=[]
            return l
    elif master == 2:
        print("\n최 고 난 이 도 를 실 행 합 니 다 .")
        print("\n힌트는 존재하지 않습니다.\n")        
        game(x,l)
        return l
    

def legend(l):
    
    l.sort()
    print("--- 명예의 전당 ---")
    if len(l)<=5:
        for i in range(len(l)):
            print(f"{i+1}위 - {l[i][1]}  {l[i][0]}회")
    else:
        for i in range(5):
            print(f"{i+1}위 - {l[i][1]}  {l[i][0]}회")
def help():
    print("--- 도움말 ---")
    print("\n이것은 지정된 범위 내에서 자연수인 숫자를 맞추는 게임입니다.")
    print("일정 숫자 입력시 Up or Down을 알려드립니다.")
    print("숫자를 추측해 보세요!!!\n")

def main():
    l=[]
    while True:
        x=num_input("1. 게임시작 2. 랭킹보기 3.도움말 4.관리자모드 5.게임종료")
        if x==1:
            game(x,l)   
        elif x==2:
            legend(l)
        elif x==3:
            help()
        elif x==4:
            l = mastermode(x,l)
        elif x==5:
            print("게임을 종료합니다.")
            break
        else:
            print("잘못 입력하셨습니다.")
    

main()