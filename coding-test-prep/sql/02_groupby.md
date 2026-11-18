# SQL ② 집계 — COUNT / SUM / MAX / MIN / AVG / GROUP BY / HAVING

(예시 테이블은 [01_select.md](01_select.md)의 ANIMAL_INS)

## 1. 집계 함수 = 여러 줄 → 숫자 하나
```sql
SELECT COUNT(*) FROM ANIMAL_INS;             -- 전체 줄 수 → 5
SELECT COUNT(NAME) FROM ANIMAL_INS;          -- NAME이 NULL 아닌 줄 수 → 4
SELECT COUNT(DISTINCT NAME) FROM ANIMAL_INS; -- 중복 뺀 이름 수 → 3 (Lucy, Ella, Max)
SELECT MAX(DATETIME) FROM ANIMAL_INS;        -- 가장 최근
SELECT MIN(DATETIME) FROM ANIMAL_INS;        -- 가장 옛날
SELECT SUM(PRICE), AVG(PRICE) FROM ...;      -- 합계, 평균
SELECT ROUND(AVG(PRICE), 0) FROM ...;        -- 반올림 (소수 0자리)
```
⭐ `COUNT(*)` 는 NULL 포함, `COUNT(컬럼)` 은 NULL 제외. 시험 단골.

## 2. GROUP BY = "~별로" 묶어서 집계
"동물 **종류별** 몇 마리?"
```sql
SELECT ANIMAL_TYPE, COUNT(*) AS count
FROM ANIMAL_INS
GROUP BY ANIMAL_TYPE
ORDER BY ANIMAL_TYPE;
```
| ANIMAL_TYPE | count |
|---|---|
| Cat | 2 |
| Dog | 3 |

📌 규칙: **GROUP BY 쓰면 SELECT에는 "묶은 컬럼 + 집계함수"만** 쓸 수 있다.

## 3. HAVING = 묶은 *후에* 거르기
- `WHERE` : 묶기 **전** 줄을 거름
- `HAVING` : 묶은 **후** 그룹을 거름 (집계함수 조건은 여기!)

⭐ **중복 찾기** (공고의 "데이터 검증"이 바로 이거):
```sql
SELECT NAME, COUNT(*) AS COUNT
FROM ANIMAL_INS
WHERE NAME IS NOT NULL       -- 묶기 전: 이름 없는 건 빼고
GROUP BY NAME
HAVING COUNT(*) >= 2         -- 묶은 후: 2번 이상 나온 이름만
ORDER BY NAME;
```
→ `Lucy | 2`

## 4. 전체 실행 순서 (이해하면 안 헷갈림)
```
FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
```

## 5. 날짜에서 "시간/월" 뽑아서 묶기 (MySQL)
```sql
SELECT HOUR(DATETIME) AS HOUR, COUNT(*) AS COUNT
FROM ANIMAL_OUTS
WHERE HOUR(DATETIME) BETWEEN 9 AND 19
GROUP BY HOUR(DATETIME)
ORDER BY HOUR;
```
`YEAR()`, `MONTH()`, `DAY()`, `HOUR()` 다 같은 방식.

---
## ✍️ 연습문제
1. 동물이 총 몇 마리인지
2. 이름 종류가 몇 개인지 (NULL·중복 제외)
3. 고양이·개 각각 몇 마리인지 (Cat이 먼저)
4. 두 번 이상 쓰인 이름과 횟수 (이름순)
5. 상태(INTAKE_CONDITION)별 마릿수 중 2마리 이상인 상태만
6. (응용) 주문 테이블 `ORDERS(ORDER_ID, USER_ID, AMOUNT)`에서 회원별 총 주문금액, 큰 순으로

<details><summary>정답 보기</summary>

```sql
-- 1
SELECT COUNT(*) FROM ANIMAL_INS;
-- 2
SELECT COUNT(DISTINCT NAME) FROM ANIMAL_INS;
-- 3
SELECT ANIMAL_TYPE, COUNT(*) AS count FROM ANIMAL_INS GROUP BY ANIMAL_TYPE ORDER BY ANIMAL_TYPE;
-- 4
SELECT NAME, COUNT(*) AS COUNT FROM ANIMAL_INS
WHERE NAME IS NOT NULL GROUP BY NAME HAVING COUNT(*) >= 2 ORDER BY NAME;
-- 5
SELECT INTAKE_CONDITION, COUNT(*) FROM ANIMAL_INS
GROUP BY INTAKE_CONDITION HAVING COUNT(*) >= 2;
-- 6
SELECT USER_ID, SUM(AMOUNT) AS TOTAL FROM ORDERS
GROUP BY USER_ID ORDER BY TOTAL DESC;
```
</details>
