# 언패킹은 `좌변의 변수 개수`와 `tuple 원소 개수`가 같아야 합니다.
r = int(input())
g = int(input())
b = int(input())

# 입력 받은 수 tuple로 만들기
color = (r, g, b)

# 언패킹으로 새 변수 받기
r, g, b = color

# 출력
print(f"R: {r}")
print(f"G: {g}")
print(f"B: {b}")