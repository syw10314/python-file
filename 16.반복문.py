#반복문
""" for 변수 in 반복횟수/범위:
    print(변수) """
#숫자를 반환 받는 for문
""" for i in range(5): #0 1 2 3 4
    print(i)
#문자 자체를 반복하는 for문
for i in range(5): #0 1 2 3 4
    print("안녕하세요")

for i in range(60,70): #1 2 3 4 5 (start, end)
    print(f"{i}위 입니다.")
#300,400,500

for i in range(3,6):
    print(i*100, end="") """

""" for i in range(1,6,2): #(start, end, step)
    print(i) # 1+step
#3의 배수를 출력하는 코드를 구성
# step 3의 배수
for i in range(3,100,3):
    print(i)
# step 사용하지 않고, if를 사용한 3의 배수
for x in range(1,100):
    if x % 3 == 0:
        print(x) """

""" for i in range(1,6):
    print("*"*i) """

"""
*
**
***
****
***** """
#for문은 무조건 1개만 / input("몇 층 찍으실 건가요?")

""" n=int(input("몇 층 찍으시나요?"))
for i in range(1,n+1):
    print("*"*(n+1-i)) """

"""""
*****
 ****
  ***
   **
    *
 """

n=int(input("몇 층 찍으시나요?"))
for i in range(1,2*n,2):
    print((" "*int((2*n-i)/2))+("*"*i)+(" "*int((2*n-i)/2)))

"""""
    * 4 1 4          i-1 / 2i-(2i-1) / i-1
   *** 3 3 3         i-2 
  ***** 2 5 2
 ******* 1 7 1
********* 0 9 0 """
#n=5 1 3 5 7 9
#i 1 2 3 4 5

#i-(2n-1) / 2i-(2i-(2n-1)) / i-(2n-1)
