# zip 으로 두 list 원소를 동시에 받아 순회.
names_sets = [
    ["윤서", "지우", "민준", "서윤", "도윤"],
    ["A", "B", "C"],
    ["X", "Y"],
]
scores_sets = [
    [85, 92, 65, 78, 95],
    [80, 90, 70],
    [50, 60],
]
t = int(input())
names = names_sets[t]
scores = scores_sets[t]

# 두 리스트 합치기
zips = zip(names, scores)

# 출력
for name, score in zips:
    print(f"{name}: {score}")