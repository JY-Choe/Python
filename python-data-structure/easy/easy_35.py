# 조건 검사 시 대소문자 차이를 없애려면 `c.lower() in "aeiou"` 가 편합니다.
# 결과를 한 문자열로 이어 붙이려면 `"".join(...)` 을 사용하세요.
s = input()

# 리스트 컴프리헨션으로 대소문자 차이를 없애고 모음이 있으면 있는 모음 출력
result = [char for char in s if char.lower() in "aeiou"]
print("".join(result))