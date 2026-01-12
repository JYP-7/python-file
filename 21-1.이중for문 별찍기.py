k=int(input("몇 층까지 찍을까요? :"))

#한번에 다 찍기
""" for i in range(1,4):
    print(f"{i}단계")
    if i ==1:
        for a in range(1,k+1):
            print("*"*a)
    elif i ==2:
        for b in range(1,k+1):
            print(" "*(b-1) + "*"*(k-b+1))
    else:
        for c in range(k):
            print(" "*(k-c-1)+"*"*(2*c+1)) """


#층별 트리
""" for i in range(1,k+1):        #1단계
    print(f"{i}층")
    for j in range(1,i+1):
        print("*"*j)

for i in range(1,k+1):             #2단계
    print(f"{i}층")
    
    for j in range(1,i+1):
        print(" "*(j-1) + "*"*(i-j+1))


for i in range(1,k+1):                 #3단계
    print(f"{i}층")
    
    for j in range(i):
        print(" "*(i-j-1) +"*"*(2*j+1)) """


#트리 하나
""" for i in range (1,k+1):         #1단계 트리하나만
    for j in range(i):
        print("*", end="")
    print()

for i in range(k,0,-1):             #2단계 트리하나
    for j in range(i):
        print("*",end="")
    print() """


""" for i in range(k):                  #3단계 트리
    print(" "*(k-i-1) , end="")
    for j in range(2*i+1):
        print("*",end="")
    print() """

""" for i in range(k):                  #3단계 트리
    print(" "*(k-i-1) , end="")
    for j in range():
        print("*"*j,end="")
    print() """
