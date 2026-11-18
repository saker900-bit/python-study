# SQL ④ JOIN — 테이블 2개 붙이기

**ANIMAL_INS** (들어온 기록)

| ANIMAL_ID | NAME | DATETIME |
|---|---|---|
| A001 | Lucy | 2024-01-03 |
| A002 | Ella | 2024-01-05 |
| A003 | NULL | 2024-02-11 |

**ANIMAL_OUTS** (입양 나간 기록)

| ANIMAL_ID | NAME | DATETIME |
|---|---|---|
| A001 | Lucy | 2024-01-10 |
| A003 | NULL | 2024-02-01 |
| A009 | Rex  | 2024-03-03 |

- A002 = 들어왔는데 아직 안 나감
- A009 = 나간 기록만 있음 (들어온 기록 **누락** → 데이터 오류!)
- A003 = 나간 날이 들어온 날보다 **빠름** (데이터 오류!)

## 1. INNER JOIN — 양쪽에 다 있는 것만
```sql
SELECT I.ANIMAL_ID, I.NAME, I.DATETIME AS 입소, O.DATETIME AS 입양
FROM ANIMAL_INS I
INNER JOIN ANIMAL_OUTS O ON I.ANIMAL_ID = O.ANIMAL_ID;
```
→ A001, A003 만 나옴. (`I`, `O` 는 테이블 별명. 컬럼 이름 겹칠 때 꼭 `I.` `O.` 붙이기)

## 2. LEFT JOIN — 왼쪽은 전부 + 오른쪽 짝 없으면 NULL
```sql
SELECT I.ANIMAL_ID, O.ANIMAL_ID
FROM ANIMAL_INS I
LEFT JOIN ANIMAL_OUTS O ON I.ANIMAL_ID = O.ANIMAL_ID;
```
| I.ANIMAL_ID | O.ANIMAL_ID |
|---|---|
| A001 | A001 |
| A002 | **NULL** |
| A003 | A003 |

## 3. ⭐ 공식: "A에는 있는데 B에는 없는 것" = LEFT JOIN + IS NULL
데이터 검증 문제에서 **제일 많이 나오는 패턴**.
```sql
-- 들어왔는데 아직 입양 안 간 동물
SELECT I.ANIMAL_ID, I.NAME
FROM ANIMAL_INS I
LEFT JOIN ANIMAL_OUTS O ON I.ANIMAL_ID = O.ANIMAL_ID
WHERE O.ANIMAL_ID IS NULL;              -- → A002

-- 입양 기록은 있는데 입소 기록이 없는 (누락된) 동물
SELECT O.ANIMAL_ID, O.NAME
FROM ANIMAL_OUTS O
LEFT JOIN ANIMAL_INS I ON O.ANIMAL_ID = I.ANIMAL_ID
WHERE I.ANIMAL_ID IS NULL               -- → A009
ORDER BY O.ANIMAL_ID;
```
👉 **기준이 되는 테이블(전부 보고 싶은 쪽)을 FROM 바로 뒤(왼쪽)에!**

## 4. JOIN + 조건 비교 (잘못된 데이터 찾기)
```sql
-- 입양일이 입소일보다 빠른 이상한 데이터
SELECT I.ANIMAL_ID, I.NAME
FROM ANIMAL_INS I
JOIN ANIMAL_OUTS O ON I.ANIMAL_ID = O.ANIMAL_ID
WHERE O.DATETIME < I.DATETIME
ORDER BY I.DATETIME;                    -- → A003
```

## 5. JOIN + GROUP BY (실무형)
```sql
-- USERS(USER_ID, NAME), ORDERS(ORDER_ID, USER_ID, AMOUNT)
-- 회원 이름별 총 주문금액 (주문 없는 회원도 0으로)
SELECT U.NAME, IFNULL(SUM(O.AMOUNT), 0) AS TOTAL
FROM USERS U
LEFT JOIN ORDERS O ON U.USER_ID = O.USER_ID
GROUP BY U.USER_ID, U.NAME
ORDER BY TOTAL DESC;
```

---
## ✍️ 연습문제
1. 입소·입양 기록이 둘 다 있는 동물의 ID와 이름
2. 아직 입양 안 간 동물 중 가장 오래된 1마리 이름 (`ORDER BY I.DATETIME LIMIT 1`)
3. 입소 기록이 없는 동물의 ID, 이름 (ID 순)
4. 입양일이 입소일보다 빠른 동물의 ID, 이름
5. (응용) 주문이 한 번도 없는 회원 이름

<details><summary>정답 보기</summary>

```sql
-- 1
SELECT I.ANIMAL_ID, I.NAME FROM ANIMAL_INS I
JOIN ANIMAL_OUTS O ON I.ANIMAL_ID = O.ANIMAL_ID;
-- 2
SELECT I.NAME FROM ANIMAL_INS I
LEFT JOIN ANIMAL_OUTS O ON I.ANIMAL_ID = O.ANIMAL_ID
WHERE O.ANIMAL_ID IS NULL ORDER BY I.DATETIME LIMIT 1;
-- 3
SELECT O.ANIMAL_ID, O.NAME FROM ANIMAL_OUTS O
LEFT JOIN ANIMAL_INS I ON O.ANIMAL_ID = I.ANIMAL_ID
WHERE I.ANIMAL_ID IS NULL ORDER BY O.ANIMAL_ID;
-- 4
SELECT I.ANIMAL_ID, I.NAME FROM ANIMAL_INS I
JOIN ANIMAL_OUTS O ON I.ANIMAL_ID = O.ANIMAL_ID
WHERE O.DATETIME < I.DATETIME;
-- 5
SELECT U.NAME FROM USERS U
LEFT JOIN ORDERS O ON U.USER_ID = O.USER_ID
WHERE O.ORDER_ID IS NULL;
```
</details>
