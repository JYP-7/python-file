import random
korean=["분식","국밥","칼국수", "설렁탕", "찌개", "도시락", "백반","닭갈비","막국수","쭈꾸미"]
japanese=["초밥", "우동", "돈카츠", "소바" , "카레", "라멘", "함바그","텐동","돈부리", "샤브샤브"]
western=["피자", "버거", "파스타","핫도그","샌드위치" ]
etc=["중식", "베트남", "멕시칸", "타이" ]

while True:
    

    #점메추를 해준다
    #1. 카테고리 고르기 2. all random 
    while True:

        
        food=[]
        food.extend(korean+japanese+western+etc)
        food_list=[korean,japanese,western,etc]
        print(food)
        a= int(input("1. 카테고리 고르기 2. all random 3. 관리자모드 : "))
        if a == 1 :
            print("카테고리를 골라주세요")
            b=int(input("1. 한식 2. 일식 3. 양식 4. 기타"))
            if b == 1 :
                korea = random.randint(0,len(korean))
                print(korean[korea])
            elif b==2:
                japan=random.randint(0,len(japanese))
                print(japanese[japan])
            elif b==3:
                america=random.randint(0,len(western))
                print(western[america])
            elif b==4:
                etc_a=random.randint(0,len(etc))
                print(etc[etc_a])
            break
        elif a== 2 :
            k=random.randint(0,len(food))
            print(food[k])
            break
        elif a == 3 :

            s = int(input("1. 메뉴 추가하기 2. 준비중 3. 준비중 : "))

            if s == 1 :
                new_food = input("새로운 메뉴명을 입력해주세요 :")
                if new_food in food:
                    print("이미 존재하는 메뉴입니다.")
                    break
                else:
                    print("추가할 카테고리를 고르세요.")
                    q = int(input("1. 한식 2. 일식 3. 양식 4. 기타 : "))
                    for i in range(1,5):
                        if i == q :
                            food_list[i-1].extend([new_food])
                    print(food_list)
                    break
