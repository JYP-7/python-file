import random
import os
import math
correct= []

fruit = ["apple","banana","grape","melon","mango","watermelon","muskmelon","strawberry","orange","pineapple","peach","pear","cherry","lemon","lime","blueberry","raspberry","papaya","coconut","avocado"]
animal = ["dog", "cat", "lion", "tiger", "elephant", "giraffe", "monkey", "bear", "wolf", "fox", "rabbit", "deer", "horse", "cow", "pig", "sheep", "goat", "zebra", "kangaroo", "panda"]
nation = [
    "south korea",
    "japan",
    "china",
    "thailand",
    "vietnam",
    "singapore",
    "india",
    "australia",
    "canada",
    "mexico",
    "brazil",
    "argentina",
    "france",
    "germany",
    "italy",
    "spain",
    "united kingdom",
    "netherlands",
    "sweden",
    "turkey",
]


def game(a,q): #게임진행
    answer = random.choice(a)
    correct.extend(answer)
    life = 10
    attempt =0
    now_word = []
    while True:
        
        o = input("\n단어를 추측해보세요 : ")
        o.lower()
        if o in now_word:
            print("이미 시도한 글자입니다!")
            continue
        
        if len(o) >=2:
            print("한글자만 입력하세요!")
            continue

        if o.count(" ") > 0:
            print("다시 입력하세요")
            continue

        if o.isalpha() != True:
            print("영문 1글자만 입력해주세요")
            continue

        now_word.extend(o)

        if o in correct:
            print("단어 안에 있습니다!")
            life -=1
            attempt += 1
            print(f"[남은 목숨] : {life}")
            print("[현재 시도 현황] :" ,end="")
            for i in now_word:
                print(f"'{i}' ",end="")
            print()
            if all(letter in now_word for letter in answer):
                print("정답입니다!!!")
                print("정답 :",answer)
                print("랭킹 등록을 위해 닉네임 입력을 진행합니다")
                name = input("닉네임을 입력해주세요 :").strip()
                print(f"총 시도 횟수는 {attempt}회입니다.")
                ranking.append([attempt,name,q])
                f = open("ranking.txt", "a", encoding="utf-8")
                f.write(f"{attempt},{name},{q}\n") #이스케이프 문자/함수 \n
                f.close()
                break

                

        elif o not in answer:
            print("단어 안에 없습니다!")
            life -= 1
            attempt += 1
            print(f"[남은 목숨] : {life}")
            print("[현재 시도 현황] :" ,end="")
            for i in now_word:
                print(f"'{i}' ",end="")
            print()
            
            
        
        for i in range(len(correct)):
            if correct[i] in now_word:
                print(correct[i],end=" ")
            else :
                print("_" , end=" ")

        if life == 0 :
            print("\n기회를 전부 소진하였습니다!")
            print("\nUser의 패배입니다.")
            print(f"\n정답은 {answer}이었습니다.")
            break
        

filename= "ranking.txt" #만들 파일명 계속 쓰기 힘드니 미리 지정

if not os.path.exists(filename): #파일명 겹치는게 없다면 지정 파일명으로 파일 생성
    f = open(filename, "w", encoding = "utf-8") 
    f.close() #with문이 아니라면 close로 마감 필요

ranking=[] #메모의 랭킹을 받아줄 리스트 만들기

f = open(filename,"r",encoding="utf-8") #파일 열고
lines = f.readlines() #lines 라는 변수에 메모 다 읽기
f.close()

for line in lines: #리스트 별로 공백 지우고 횟수와 이름 분해
    line = line.strip()
    if line == "":
        continue
    parts = line.split(",")
    if len(parts) != 2:
        continue

    try_str = parts[0].strip() #횟수와 이름 분해 후 다시 공백 제거
    name = parts[1].strip()
    if try_str.isdigit():  #문자들이 숫자로만 이루어져있다면 정수로 바꾼 후 랭킹 항목에 복사
        tries = int(try_str)
        ranking.append([tries,name])




while True:
    q = int(input("1. 게임시작 2. 랭킹보기 3. 규칙보기(Help) 4.관리자모드 5.게임종료" ))
    if q == 1:
        print("난이도를 선택해주세요")
        level = int(input("1.쉬움 (카테고리 : 과일)\n2.보통 (카테고리 : 동물)\n3.어려움 (카테고리 : 나라이름) : "))
        if level == 1:
            game(fruit,level)

        elif level == 2:
            game(animal,level)

        elif level == 3:
            game(nation,level)
    
    elif q == 2:
        ranking.sort() #오름차순 정렬
        print("--- 게임 순위 ---")
        if len(ranking)<=5: #데이터 내역이 5개 이하일 경우 오류 뜨는 것 방지를 위하여 5단위로 나눔
            for i in range(len(ranking)): #데이터가 5개 이하일 경우
                print(f"{i+1}위 - {ranking[i][1]}  {ranking[i][0]}회",end=" ")


                for j in range(len(ranking)):
                    if ranking[j][2] == 1:
                        print("난이도 쉬움")
                    elif ranking[j][2] == 2:
                        print("난이도 보통")
                    elif ranking[j][2] == 3:
                        print("난이도 어려움")
        else:
            for i in range(5): #데이터가 5개 이상부터 적용
                print(f"{i+1}위 - {ranking[i][1]}  {ranking[i][0]}회",end =" ")

                for j in range(len(ranking)):
                    if ranking[j][2] == 1:
                        print("난이도 쉬움")
                    elif ranking[j][2] == 2:
                        print("난이도 보통")
                    elif ranking[j][2] == 3:
                        print("난이도 어려움")
    elif q==3:
        print("---규칙---")
        print("행맨 규칙과 동일")

    elif q ==4:
        k = int(input("1. 랭킹초기화 2. ..."))
        if k == 1:
            pw = input("관리자 비밀번호를 입력해주세요 : ")
            if pw == "asd":
                print("정말 초기화하시겠습니까?")
                really=int(input("초기화시 모든 랭킹이 사라집니다. 1. 예 2. 아니오 : ")) #랭킹초기화를 진짜로 진행할지 한번 더 묻는 질문
                if really ==1: #리스트 비우고 함수밖으로 반환
                    with open("ranking.txt", "w", encoding="utf-8"):
                        pass
                    
                


    elif q == 5:
        break

    else:
        print("다시 입력해주세요")

    