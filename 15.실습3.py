#조건문
""" id = input("아이디를 입력해주세요.") 
password = input("비밀번호를 입력하세요.")
print(id, password)
if password == id:
    print("로그인 완료되었습니다")
else:
    print("로그인이나 비밀번호가 틀렸습니다.") """

""" id = "admin"
p = "1234"
if id == "admin" and p == "1234":
    print("로그인이 완료되었습니다.")
    p = input("고객님의 사용금액은 어느정도인가요?")
    if >= 100000000:
    elif p >= 50000000:
    else:
        print("혜택이")
    print("아이디와 비밀번호가 틀렸습니다.") """
#다중, 중첩 조건문
#로그인을 하고,
#사용한 금액이 어느정도인가요? input
#1천만원
#5천만원
#1억
#등급 어떤 등급이고, 혜택은 어떤게 있다.

""" money_spent = 150000000000
if money_spent >= 100000000:
    print("VVIP", "라운지 무료입장과 발렛")
elif money_spent < 100000000 and money_spent >= 50000000:
    print("Black", "발렛")
elif money_spent < 50000000 and money_spent >= 10000000:
    print("Jasmine", "하루에 공짜 커피 2잔")
elif money_spent <= 10000000:
    print("Sage", "혜택 없음") """

#여러분의 지갑에 얼마 있나요? 카드에...
t = "오늘 점심은"
p= int(input("여러분의 지갑에 얼마 있나요?"))
if p >= 20000:
    print(f"{t}", "치킨이다!")
elif p>= 10000:
    print(f"{t}", "떡볶이다!")
elif p >= 1000:
    print(f"{t}", "굶는다!")


