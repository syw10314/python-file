#while문을 사용해서
# 1을 누르면 "게임 시작"
# 2를 누르면 "게임 종료" -> while 종료됨

""" count = 0

while count <= 5:
    count += 1
    print(count) """

""" num = 1
while True:
    if num ==5:
        break
    print(num)
    num += 1 """

""" while True :
    N = int(input("1. 게임시작\n2. 게임 종료\n원하시는 번호를 입력해주세요. : "))
    if (N == 2) :
        print("게임 종료")
        break
    print("게임 시작") """

x = input("1. 게임시작, 2. 게임종료") #고정
while True:
    x = input("1. 게임시작, 2. 게임종료") #재할당
    if x == "1" :
        print("게임을 시작합니다.")
    elif x == "2":
        print("게임을 종료합니다.")
        break

