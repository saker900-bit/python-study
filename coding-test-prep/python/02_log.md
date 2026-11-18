# 파이썬 ② 로그·데이터 처리 — split / strip / 파일 읽기

## 1. 문자열 다루기 핵심 5개
```python
line = "  2024-11-25 10:03:12 ERROR user=kim msg=timeout \n"

line.strip()              # 앞뒤 공백·줄바꿈 제거
line.strip().split()      # 공백 기준 자르기 → 리스트
# ['2024-11-25', '10:03:12', 'ERROR', 'user=kim', 'msg=timeout']

"a,b,c".split(",")        # ['a', 'b', 'c']  (쉼표 기준)
"user=kim".split("=")     # ['user', 'kim']
"ERROR" in line           # True (포함 여부)
line.replace("ERROR", "E")
",".join(["a", "b"])      # 'a,b'  (split의 반대)
"Hello".lower(), "Hello".upper()
line.startswith("  2024") # True
```

## 2. 로그 한 줄 → 쪼개서 쓰기 (가장 흔한 패턴)
```python
parts = line.strip().split()
date, time, level = parts[0], parts[1], parts[2]
user = parts[3].split("=")[1]     # 'kim'
```

## 3. 여러 줄 로그 처리
```python
logs = [
    "2024-11-25 10:00:01 INFO user=kim msg=login",
    "2024-11-25 10:00:05 ERROR user=lee msg=timeout",
    "2024-11-25 10:01:10 ERROR user=kim msg=db_fail",
    "2024-11-25 10:02:00 INFO user=park msg=login",
    "",
]

error_count = 0
level_count = {}
for line in logs:
    line = line.strip()
    if not line:                  # 빈 줄 건너뛰기
        continue
    parts = line.split()
    level = parts[2]
    level_count[level] = level_count.get(level, 0) + 1
    if level == "ERROR":
        error_count += 1

print(error_count)    # 2
print(level_count)    # {'INFO': 2, 'ERROR': 2}
```

## 4. 파일에서 읽기 (실무 스크립트에 꼭 나옴 — 읽을 줄만)
```python
with open("app.log", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        ...
```

## 5. CSV 데이터 다루기
```python
rows = [
    "id,name,amount",
    "1,kim,3000",
    "2,lee,",          # 금액 누락!
    "3,kim,5000",
]
total = {}
for row in rows[1:]:              # 첫 줄(헤더) 건너뛰기
    id_, name, amount = row.split(",")
    if amount == "":              # 빈 값 = SQL의 NULL 처리
        continue
    total[name] = total.get(name, 0) + int(amount)   # 문자 → 숫자 int()
print(total)   # {'kim': 8000}
```
⚠️ split 결과는 **전부 문자열**. 숫자 계산하려면 `int()` / `float()`

---
## ✍️ 연습문제 (위 `logs` 사용)
1. ERROR 줄만 골라서 시간(`10:00:05`)만 출력
2. 사용자별 로그 개수 딕셔너리 `{'kim': 2, 'lee': 1, 'park': 1}`
3. ERROR를 낸 사용자 이름을 중복 없이 리스트로
4. msg 값만 모아 리스트로 `['login', 'timeout', ...]`
5. 🐞 버그 고치기: 아래 코드는 금액 합계를 구하려는데 에러가 난다
```python
data = ["kim,3000", "lee,2000"]
total = 0
for d in data:
    name, amount = d.split(",")
    total += amount
print(total)
```

<details><summary>정답 보기</summary>

```python
# 1
for line in logs:
    parts = line.split()
    if len(parts) >= 3 and parts[2] == "ERROR":
        print(parts[1])
# 2
users = {}
for line in logs:
    if not line.strip():
        continue
    user = line.split()[3].split("=")[1]
    users[user] = users.get(user, 0) + 1
# 3
err_users = []
for line in logs:
    parts = line.split()
    if parts and parts[2] == "ERROR":
        u = parts[3].split("=")[1]
        if u not in err_users:
            err_users.append(u)
# (또는 set 사용: list(set(...)))
# 4
msgs = [line.split()[4].split("=")[1] for line in logs if line.strip()]
# 5  amount가 문자열이라 숫자와 더할 수 없음 → int()
total += int(amount)
```
</details>
