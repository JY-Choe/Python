# `d.get(key, 기본값)` 은 키가 없을 때 KeyError 대신 기본값을 반환합니다.
scores = {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95}
name = input()

# scores의 dict안에 name이 있다면 출력, 그렇지 않다면 기본 값 출력
print(scores.get(name, 0))