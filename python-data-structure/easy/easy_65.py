# 문자열의 `startswith(prefix)` 메서드를 사용하세요.
text = input()
prefix = input()

# prefix로 시작하는 문자열확인
result = text.startswith(prefix)

# 있다면 "yes" / 없다면 "no"
if result:
    print("yes")

else:
    print("no")