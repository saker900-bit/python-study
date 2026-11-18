# 파이썬 ① 기초 — 변수 / if / for / 리스트 / 딕셔너리

> 목표는 "알고리즘 잘하기"가 아니라 **남이 짠 짧은 코드를 읽고 한두 줄 고치기**.
> 연습은 프로그래머스 아무 문제 창에서 언어를 Python3로 놓고 치면 됨.

## 1. 변수와 출력
```python
name = "Lucy"        # 문자열
age = 3              # 정수
price = 9.5          # 실수
is_sick = True       # 참/거짓
print(name, age)     # Lucy 3
print(f"{name}는 {age}살")   # f-문자열: Lucy는 3살
```

## 2. if 문 (들여쓰기 4칸이 문법이다!)
```python
if age >= 10:
    print("노견")
elif age >= 3:
    print("성견")
else:
    print("강아지")
```
비교: `==` 같다, `!=` 다르다, `and`, `or`, `not`, `in`

## 3. 리스트 list — 순서 있는 묶음
```python
nums = [10, 20, 30]
nums[0]          # 10  (0부터 셈!)
nums[-1]         # 30  (맨 뒤)
nums[0:2]        # [10, 20]  (0 이상 2 미만)
nums.append(40)  # 뒤에 추가
len(nums)        # 4
sum(nums), max(nums), min(nums)
sorted(nums, reverse=True)   # 큰 순 정렬된 새 리스트
30 in nums       # True
```

## 4. for 문 — 하나씩 꺼내기
```python
for n in nums:
    print(n)

for i in range(5):        # 0,1,2,3,4
    print(i)

total = 0
for n in nums:
    if n % 2 == 0:        # 짝수면 (% = 나머지)
        total += n
print(total)
```
한 줄 버전(리스트 컴프리헨션) — 읽을 줄만 알면 됨:
```python
evens = [n for n in nums if n % 2 == 0]
```

## 5. 딕셔너리 dict — 이름표(key) : 값(value)
```python
user = {"id": "A001", "name": "Lucy", "age": 3}
user["name"]              # 'Lucy'
user["age"] = 4           # 수정
user.get("email", "없음")  # 키 없으면 기본값 → '없음'
for key, value in user.items():
    print(key, value)
```
⭐ **세기(count) 패턴 — SQL의 GROUP BY + COUNT 와 같음**
```python
animals = ["Dog", "Cat", "Dog", "Dog"]
count = {}
for a in animals:
    count[a] = count.get(a, 0) + 1
print(count)    # {'Dog': 3, 'Cat': 1}
```

## 6. 함수
```python
def solution(a, b):
    return a + b

print(solution(1, 2))   # 3
```
프로그래머스는 `def solution(...)` 안을 채우고 `return` 하는 방식.

---
## ✍️ 연습문제
1. `nums = [3, 8, 1, 9, 4]` 의 합과 최댓값 출력
2. 위 리스트에서 5보다 큰 수만 새 리스트로
3. `words = ["apple", "kiwi", "banana"]` 에서 글자 수가 5 이상인 단어 개수
4. `scores = {"kim": 80, "lee": 95, "park": 70}` 에서 80점 이상인 사람 이름 출력
5. `["a","b","a","c","a"]` 각 글자가 몇 번 나왔는지 딕셔너리로
6. 🐞 버그 고치기: 아래 코드는 평균을 구하려는데 틀렸다. 고쳐라
```python
nums = [10, 20, 30]
total = 0
for n in nums:
total += n
print(total / 2)
```

<details><summary>정답 보기</summary>

```python
# 1
nums = [3, 8, 1, 9, 4]
print(sum(nums), max(nums))
# 2
big = [n for n in nums if n > 5]
# 3
words = ["apple", "kiwi", "banana"]
cnt = 0
for w in words:
    if len(w) >= 5:
        cnt += 1
print(cnt)   # 2
# 4
scores = {"kim": 80, "lee": 95, "park": 70}
for name, s in scores.items():
    if s >= 80:
        print(name)
# 5
count = {}
for ch in ["a","b","a","c","a"]:
    count[ch] = count.get(ch, 0) + 1
# 6  (들여쓰기 빠짐 + 2가 아니라 len(nums)로 나눠야 함)
nums = [10, 20, 30]
total = 0
for n in nums:
    total += n
print(total / len(nums))
```
</details>
