import random

def pick_it_up():
    b=[]
    while True:
        while True:
            m=int(input("수동 숫자를 입력해주세요 (없다면 0을 입력해주세요) : "))    
            if m==0:
                break
            b.append(m)
        while True:
            a = random.randint(1,45)
            if a not in b:
                b.append(a)
            if len(b) == 6:
                break
        b.sort()
        print("추천 로또번호 :",end=" ")
        for q in b:
            print(q, end=" ")
        k.append(b)
        print()
        break

def result ():
    for i in range(len(k)):
        print(f"{i+1}회 : ",end="")
        for j in range(6):
            print(k[i][j],end=" ")
        print()


k=[]
while True:
    t=int(input("1) 추첨  2) 이력  3) 종료 :"))
    if t == 1:
        pick_it_up()
    elif t == 2:
        result()
    elif t ==3:
        print("추첨을 종료합니다.")
        break
    else:
        print("잘못 입력하셨습니다.")