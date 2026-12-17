# 항목 삭제는 `del d[key]` 또는 `d.pop(key)` 로 가능합니다.
scores = {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95}
name = input()

# 항목 삭제
del scores[name]

# 출력
for name, score in scores.items():
    print(f"{name}: {score}")