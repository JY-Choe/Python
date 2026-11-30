# `not in` 으로 명단에 없는 경우를 먼저 분기하세요.
attendance = ["윤서", "민준", "도윤", "예준"]
name = input()

# 리스트에 없는 사람이면 "결석"
if name not in attendance:
    print("결석")
    
# 그렇지 않다면 "출석"
else:
    print("출석")