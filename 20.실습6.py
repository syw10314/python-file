#중첩 for문
""" for dan in range(2,5):
    print(f"{dan}단")
    for num in range(1,10):
        print(f"{dan} X {num} = {dan * num}")
#for
    print(end = " ")
print """

""" n=int(input("몇 층 찍으시나요?"))
for i in range(1,2*n,2):
    print((" "*int((2*n-i)/2))+("*"*i)+(" "*int((2*n-i)/2))) """

""" for i in range(1,6):
    for j in range(0,1):
        print("*"*j)
    print((" "*(5-i)),end="")
    print("*"*i) """

#직각삼각형
""" for i in range(1,6):
    print("*"*i) """

#역직각삼각형
""" for i in range(1,6):
    print("*"*(6-i)) """

#트리
""" for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end="")
    print("*"*(2*i-1)) """

#역트리
""" n=int(input("몇 층 찍으시나요?"))
for i in range(n, 0, -1):
    for j in range(n-i):
        print(" ", end = "")
    for j in range(2*i-1):
        print("*", end="")
    print() """ 


    * 4 1 4          i-1 / 2i-(2i-1) / i-1
   *** 3 3 3         i-2 
  ***** 2 5 2
 ******* 1 7 1
********* 0 9 0

#n=5 1 3 5 7 9
#i 1 2 3 4 5

#i-(2n-1) / 2i-(2i-(2n-1)) / i-(2n-1)
