# `a, b = b, a` 한 줄로 임시 변수 없이 두 값을 동시에 교환합니다.
a = int(input())
b = int(input())

# 교환 전
print(f"교환 전: a={a} b={b}")

# 교환 후
a, b = b, a
print(f"교환 후: a={a} b={b}")