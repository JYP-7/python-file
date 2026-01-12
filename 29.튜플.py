#튜플
# ()
t= (10,20,30) #튜플
print(t)

t2=10,20,30 #튜플 소괄호 안써도 되긴하는데 확실하게 하기 위해서
print(type(t2))

t3 = (10,)
print(type(t3))
print(t[0],t[1],t[2])
""" t[0]=30 #에러 나온다 불변 자료형 """
#반복문
for x in t:
    print(x)
#슬라이싱
print(t[1:])
#튜플 메서드
#count()
print(t.count(20))
#index()
print(t.index(20))
t= (10,20,30)
a,b,c =t
print(a,b,c)