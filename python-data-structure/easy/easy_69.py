# f-string 정렬: `:<폭` 왼쪽, `:>폭` 오른쪽, `:^폭` 가운데
name = input()
opt = input()

# 입력 받은 정렬 옵션으로 정렬하여 출력
if opt == "L":
    print(f"|{name:<10}|")

elif opt == "R":
    print(f"|{name:>10}|")

elif opt == "C":
    print(f"|{name:^10}|")