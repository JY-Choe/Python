# 리스트 멤버십 검사에는 `in` 연산자를 사용합니다.
members = ["윤서", "지우", "민준", "서윤", "도윤"]
name = input()

# 리스트에 있는 이름과 입력받은 이름이 있는지 확인(삼항 연산자)
print("있음" if name in members else "없음")