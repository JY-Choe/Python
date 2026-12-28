# 문자열의 `endswith(suffix)` 메서드를 사용하세요.
text = input()
suffix = input()

# endswith를 사용하여 true이면 "yes", false이면 "no"로 출력
print("yes" if text.endswith(suffix) else "no")