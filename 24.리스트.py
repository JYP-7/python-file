""" #자료구조 - 리스트/튜플/딕셔너리/셋
nums = [1,2,3] #리스트 : 순서가 있고, 값을 바꿀 수 있다. -> 선입선출
nums = (1,2,3) #튜플  : 순서가 있지만, 값을 바꿀 수는 없다. ->박물관 전시품
person = {"name1":"박진영","name2":"홍길동"} 
#딕셔너리 : 이름:값(키:값)지정한 이름으로 불러오는 형태 -> 사물함  중복일 경우 재할당
u = {1,2,3}    #셋    :중복을 허용하지 않는 구조입니다.
#리스트와 딕셔너리 제일 많이 씀 튜플도 종종

#리스트
nums = [1,2,3]
print(nums[0])  #1
print(nums[1])  #2  -> 인덱스번호
print(nums[2])  #3
nums[2] = 25
print(nums[2])
print(nums)
nums2 = [34,23,78]
print(nums+nums2)
print(nums*3)
print(type(nums))
#구조를 변경 - 리스트 반복문
for n in nums2:
    print(n*3)
for n in range(len(nums2)): #안의 개수만큼 계산해줘 ex) 3 --> 0 1 2
    print(n*3) """
#리스트 슬라이싱
nums = [10,20,30,40,50]
print(nums[1:4])  #4되기 전까지 출력 for문의 start end 값 그대로 사용
print(nums[:4])   #range 무조건 처음부터 4되기 전까지
print(nums[2:])     # 처음 시작은 2부터하고 데이터 끝까지 출력해줘
print(nums[::2])  #step =2 2칸씩 띄워서 출력해줘
print(nums[::-1])  #맨뒤로 간다

scores=[70,75,65,43,14] # -3 -2 -1 0 1 2 3
r_scores=scores[-3:]
print(r_scores) #최근 점수를 받겠다. 뒤에서부터 가져오니까 시간이 줄어든다
[70,75,65,43,14] #시간복잡도 공간복잡도

#리스트 메서드 - 도구, 방법
#리스트.메서드()
nums =[]
#nums = 0
nums.append("박진영") #이름 추가
nums.append(12) #12추가
nums.append([10,20]) #2차원 리스트 
print(nums[2][1]) #20만 출력 - 리스트 내에서 20이 1번

nums.insert(0, 30) #원하는 위치에 끼워넣어주는 것
print(nums)
nums.extend([10,20])
nums.extend("박진영") # 값 하나하나를 그대로 넣고싶다

print(nums)

for s in scores: #위에 스코어 있음
    if s >= 75:
        nums.append(s)
print(nums)

#삭제 nums - [30, '박진영', 12, [10, 20], 10, 20, '박', '진', '영', 75]
nums.remove(20) # 지정 값 삭제
print(nums)
#삭제2 - pop() 인덱스로 삭제 및 반환
last = nums.pop(3) #[10,20] 저장 후 삭제
print(last) #휴지통에 임시저장
print(nums)
#삭제3
del nums[0] #30  재사용불가 삭제
print(nums)
#삭제4
""" nums.clear() #초기화
print(nums) """
#리스트 길이 확인 - len
print(len(nums)) #정수 - range(len*)
#개수(탐색) - count
print(nums.count(12)) #12가 몇개 있니
#위치 찾기(탐색) - index
print(nums.index(12)) #12라는 값의 위치가 어디니

#순서 정렬 - sort()
nums = [30,10,20]
#nums.sort(reverse=True) #False 오름차순(굳이 안써도 됨)/True 내림차순
#뒤집기 - reverse()
nums.reverse() #뒤집기 정렬 안하고 순서만 뒤집는다
print(nums)