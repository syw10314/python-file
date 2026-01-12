""" #자료구조 - 리스트/튜플/딕셔너리/셋
nums = [1,2,3] #리스트 : 순서가 있고, 값을 바꿀 수 있다.
num = (1,2,3) #튜플 : 순서가 있지만, 값을 바꿀 수는 없다.
person = {"name1" : "손영욱","name2" : "홍길동"} #딕셔너리 : 이름:값(키:값)
u = {1,2,3} #셋 : 중복을 허용하지 않는 구조입니다.

#리스트
nums = [1,2,3]
print(nums[1]) #2
print(nums[2]) #인덱스 번호
nums[2] = 25
print(nums)
nums2 = [34, 23, 78]
print(nums*3) #곱하기 3이 아닌 3번 반복
print(type(nums))
#구조 변경
for n in nums2:
    print(n*3)

for n in range(len(nums2)):
    print(n*4) """
#리스트 슬라이싱
nums = [10,20,30,40,50]
print(nums[1:4]) #range
print(nums[:4])
print(nums[2:])
print(nums[::2])
print(nums[::-1])