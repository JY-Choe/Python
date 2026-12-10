# 표현식과 if 조건을 함께 사용.
data_sets = [
    [3, -1, 0, 7, -5, 2, -8, 4],
    [10, -5, 20, 0],
    [-1, -2, -3],
]
t = int(input())
data = data_sets[t]

# 리스트 컴프리헨션으로 양수만 골라 제곱하기
positives = [num * num for num in data if num > 0]
print(' '.join(str(nums) for nums in positives))