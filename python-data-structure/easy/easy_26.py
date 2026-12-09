# 컴프리헨션 한 줄로 새 리스트를 만든 뒤 출력하세요.
data_sets = [
    [1, 2, 3, 4, 5, 6, 7],
    [10, 20, 30],
    [0],
]
t = int(input())
nums = data_sets[t]

#　컴프리헨션으로 제곱 만든 후 출력
num = [x ** 2 for x in nums]
print(' '.join(map(str, num)))