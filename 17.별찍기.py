#for문은 무조건 1개만 / input("몇 층 찍으실건가요?")
""" *
**
***
****
*****

*****
 ****
  ***
   **
    *

    *
   ***
  *****
 ******* 
********* """

a=int(input("몇 층 찍으실건가요? :"))
for i in range(1,a+1):
    print("*"*i)

b=int(input("몇 층 찍으실건가요? :"))
for i in range(b):
    print(" "*i + "*"*(b-i))

c=int(input("몇 층 찍으실건가요? :"))
for i in range(c):
    print(" "*(c-i-1)+"*"*(2*i+1))
for i in range(c-2,-1,-1):
    print(" "*(c-i-1)+"*"*(2*i+1))

