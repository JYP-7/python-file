#중첩 for문
""" for dan in range(2,5):
    print(f"{dan}단")
    for num in range(1,10):
        print(f"{dan} x {num} = {dan * num}") """
#아예 안쓰는건 아니다
k=int(input("몇 층을 찍을까요? :"))
for i in range(1,4):
    print(f"{i}단계")
    if i ==1:
        for a in range(1,k+1):
            print("*"*a)
    elif i ==2:
        for b in range(1,k+1):
            print(" "*(b-1) + "*"*(k-b+1))
    else:
        for c in range(k):
            print(" "*(k-c-1)+"*"*(2*c+1))