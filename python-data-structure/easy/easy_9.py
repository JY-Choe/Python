# 빈 리스트에서 시작해 N번 입력을 받아 append로 추가하세요. 출력 시 join을 활용하면 깔끔합니다.
n = int(input())

# 빈 리스트 생성
names = []

# 입력 받은 수만큼 반복
for _ in range(n):
# 문자 불러오기
    name = input()
    # 불러온 문자 append로 추가
    names.append(name)

# 문자 사이 공백을 넣음
text = ' '.join(names)

# 출력
print(f"출석 {n}명")

if text:
    print(f"명단: {text}")

else:
    print("명단:")