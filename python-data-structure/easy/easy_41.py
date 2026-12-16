# dict는 `d[key]` 로 값을 조회합니다.
scores = {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95}
name = input()

# 학생의 점수 출력
if name in scores:
    print(scores[name])