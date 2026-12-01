# 리스트에 같은 값이 몇 개인지 셀 때는 count 메서드가 편리합니다.
scores = [85, 92, 78, 85, 88, 85, 100, 65, 82, 90]
x = int(input())

# count 메서드로 해당 점수의 개수 확인
count = scores.count(x)

# 출력 값
print(count)