# 이미 있는 키에 다시 대입하면 값이 갱신됩니다.
scores = {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95}
name = input()
new_score = int(input())

# 값 변경
scores[name] = new_score

# 출력
print(f"{name}: {new_score}")