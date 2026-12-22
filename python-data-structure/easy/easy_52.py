# `in` 연산자로 set 멤버십을 검사하세요.
members = {"윤서", "지우", "민준", "서윤", "도윤"}
name = input()

# set에서 입력 받은 원소가 있다면 "있음" 없다면 "없음" 출력
print("있음" if name in members else "없음")