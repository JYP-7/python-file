#while문을 사용해서
#1을 누르면 "게임 시작"
#2를 누르면 "게임 종료" -> while 종료됨

""" a= int(input("값을 입력해주세요 :"))
while True:
    
    if a==1:
        print("게임 시작")
        a=int(input(""))
    elif a==2:
        print("게임 종료")
        break
    else :
        print("잘못 입력하셨습니다")
        a=int(input("다시 입력해주세요 :")) """

while True:
    x=int(input("1. 게임시작, 2. 게임종료"))  #재할당
    if x == 1:
        print("게임을 시작합니다.")
    elif x==2:
        print("게임을 종료합니다.")
        break