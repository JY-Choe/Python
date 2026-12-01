# `index` 메서드는 없는 값을 찾으면 오류가 발생하므로, 먼저 `in`으로 존재 여부를 확인하세요.
names = ["윤서", "지우", "민준", "서윤", "도윤", "예준"]
name = input()

# 입력받은 값이 리스트에 있는지 확인
if name in names:
    # 있다면 index로 해당 인원의 개수 확인
    index = names.index(name) + 1
    print(f"{index}번째에 있습니다")

# 리스트에 없다면 "명단에 없습니다" 출력
else:
    print("명단에 없습니다")