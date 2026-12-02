# pop 의 반환값을 변수에 저장해두면 출력에 활용할 수 있습니다.
data_sets = [
    ["윤서", "지우", "민준", "서윤", "도윤"],
    ["A", "B", "C"],
    ["혼자"],
]
t = int(input())
applicants = data_sets[t]

# 리스트의 마지막 값 제거
last_item = applicants.pop()

# 출력값
print(f"취소된 사람: {last_item}")
print(f"남은 명단: {' '.join(applicants)}")