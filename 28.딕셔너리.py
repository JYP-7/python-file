#리스트 1차원 2차원
#딕셔너리
person={"name1":"홍길동","age":22,"s":[1,2,3]} #이름:값 키:값
print(person)
print(person["s"])
[22,2000,170]
""" 나,학번,키 """
student = {"name":"박진영","age":20,"grade":3}
print("이름 :",student["name"])

person["이름"] = "김병철" #없는 경우엔 새로 만들어서 뒤에다 추가
person["name1"] = "김병철" #같은 경우엔 추가 
person["age"] = 21
print(person)

for k in person: #하나하나 출력
    print(k)        #key  이거만 출력하면 앞에 key만 나옴 - 인덱스 값으로 받는것
    print(person[k])#value 
#여러 학생 정보 관리
student = [
    {"name":"민수","score":80},
    {"name":"성민","score":60},
    {"name":"은혁","score":70}
]
for s in student: #리스트 반복문
    print(s["name"],s["score"])
total=0
for s in student: #리스트 반복문 s={"name":"은혁","score":70}
    total += s["score"]
print("평균 점수 :",total/len(student))
student = {"name":"박진영","age":20,"grade":3}
if student["grade"] >= 3:
    student["result"] = "우수학생"
else:
    student["result"] = "보통학생"
print(student)
#keys /values /items 자주 사용
student = {"name":"박진영","age":20,"grade":3}
print(student.keys())
print(student.values())
print(student.items())

for k,v in person.items(): #('name1','김병철')
    print(k,v)
#딕셔너리 메서드
print(person.get("age"))
print(person.get("name1")) #get으로 불러오면 값을 비교적 안전하게 가져온다.
#print(person.get("age", "-"))
print(person)
#값 추가/갱신
print(person.update({"age":22,"city":"seoul"}))
print(person)
#값 삭제1
a= person.pop("s") #a에 담아둠 a라는 변수에 재할당
print(a)
print(person)
#값 삭제2
del person["이름"] #완전 삭제
print(person)

#마지막 요소 삭제 - popitem()
k,v=person.popitem()
print(k,v)
print(person)
#전체 삭제 clear()
#person.clear()
print(person)
print(len(person)) #정수로 반환

#포함 여부 (키 기준) in
print("김병철" in person) #있으면 True 없으면 False
print("grade" in person) #while에서도 사용가능