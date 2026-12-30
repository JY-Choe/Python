# `target in text` 로 먼저 검사하고, 있으면 `text.index(target)` 으로 위치를 구하세요.
text = input()
target = input()

# 입력받은 문자열이 있으면 index 출력, 없으면 "없음" 출력
if target in text:
    print(text.index(target))

else:
    print("없음")