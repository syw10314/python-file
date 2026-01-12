#내장/외장 라이브러리
import random #내장 라이브러리
a = random.randint(1, 100) #1부터 100까지 정수값 반환
#업앤다운
#56 input = 40 56>40 "더 높게 입력해주세요!"
#1. 값을 맞추면 "정답입니다! {}이였고, 시도횟수는 {}번이였습니다."
#2. 게임이 끝나면 > 메뉴
#3. 2번을 누르면 종료되는 게임.
b=0
while True:
    print(a)
    b+=1
    if(a <= 56 and b<2):
        print("더 높게 입력해주세요!")
        break
    elif (a > 56 and b == 2):
        print(f"정답입니다! {a}이였고, 시도횟수는 {b}번이었습니다.")
        break
print("게임 종료")

""" while True :
    N = int(input("1. 게임시작\n2. 게임 종료\n원하시는 번호를 입력해주세요. : "))
    if (N == 2) :
        print("게임 종료")
        break
    print("게임 시작") """