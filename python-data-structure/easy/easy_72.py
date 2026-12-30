# `sub in text` 형태로 부분문자열 존재 여부를 확인할 수 있습니다 (위치는 모름).
text = input()
sub = input()

# 찾고자 하는 문자가 있다면 "포함" / 없다면 "미포함"
if sub in text:
    print("포함")
else:
    print("미포함")