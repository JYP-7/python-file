#반복문
""" for 변수 in 반복횟수/범위 :
    명령블록1
    명령블록2
    명령블록3 """

#숫자를 반환 받는 for문
for i in range(5):  #0 1 2 3 4
    print(i)
#문자 자체를 반복하는 for문
for i in range(5):
    print("안녕하세요")

for i in range(5):
    print(f"{i+1}위 입니다.")

for i in range(1,6):  #(start, end전까지)
    print(f"{i}위입니다.")

#300 400 500 출력
""" for i in range(3,6):
    print(i*100, end='') """

""" for i in range(1,6,2): #(start, end, step)
    print(i)  #1+step """

#3의 배수 출력(100까지) 1. step 사용 2. if 사용 

""" for i in range(3,101, 3):
    print(i) """

for i in range(1,101):
    if i%3 == 0 :
        print(i)
