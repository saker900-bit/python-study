# SQL ③ NULL 처리 + 문자열·날짜

## 1. NULL = "값이 비어 있음" (0도 아니고 '' 도 아님)
⚠️ **`= NULL` 은 절대 안 됨!** 항상 `IS NULL` / `IS NOT NULL`
```sql
SELECT ANIMAL_ID FROM ANIMAL_INS WHERE NAME IS NULL;       -- 이름 없는 동물
SELECT ANIMAL_ID FROM ANIMAL_INS WHERE NAME IS NOT NULL;   -- 이름 있는 동물
```

## 2. NULL을 다른 값으로 바꿔서 출력
```sql
-- MySQL
SELECT ANIMAL_TYPE, IFNULL(NAME, 'No name') AS NAME FROM ANIMAL_INS;
-- 어디서나 되는 표준 함수
SELECT ANIMAL_TYPE, COALESCE(NAME, 'No name') AS NAME FROM ANIMAL_INS;
```

## 3. 조건에 따라 다른 값 — CASE WHEN (중요!)
```sql
SELECT ANIMAL_ID, NAME,
       CASE
         WHEN SEX_UPON_INTAKE LIKE '%Neutered%' OR SEX_UPON_INTAKE LIKE '%Spayed%' THEN 'O'
         ELSE 'X'
       END AS 중성화
FROM ANIMAL_INS
ORDER BY ANIMAL_ID;
```
MySQL 간단 버전: `IF(조건, 참일때, 거짓일때)`

## 4. 문자열 검색 LIKE
| 패턴 | 뜻 |
|---|---|
| `'el%'` | el로 **시작** |
| `'%el'` | el로 **끝** |
| `'%el%'` | el **포함** |
```sql
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS
WHERE ANIMAL_TYPE = 'Dog' AND NAME LIKE '%el%'
ORDER BY NAME;
```
(MySQL은 LIKE가 대소문자 구분 안 함. 구분하려면 `LOWER(NAME) LIKE '%el%'`)

## 5. 자주 쓰는 문자열 함수
```sql
LENGTH('hello')            -- 5
UPPER(NAME), LOWER(NAME)   -- 대/소문자
SUBSTRING('ABCDE', 2, 3)   -- 'BCD' (2번째부터 3글자)
LEFT(NAME, 2)              -- 앞 2글자
CONCAT(A, '-', B)          -- 이어붙이기
REPLACE(PHONE, '-', '')    -- 바꾸기
TRIM('  ab  ')             -- 앞뒤 공백 제거
```

## 6. 날짜 형식 (MySQL)
```sql
DATE_FORMAT(DATETIME, '%Y-%m-%d')   -- 2024-01-03
DATE(DATETIME)                       -- 날짜만
WHERE DATETIME >= '2024-02-01' AND DATETIME < '2024-03-01'   -- 2월 데이터
WHERE YEAR(DATETIME) = 2024 AND MONTH(DATETIME) = 2           -- 같은 뜻
DATEDIFF(끝날짜, 시작날짜)           -- 며칠 차이
```
`%Y`=4자리 연도, `%m`=월, `%d`=일, `%H`=시

---
## ✍️ 연습문제
1. 이름이 없는 동물의 ID (ID 순)
2. 이름이 없으면 'No name'으로 바꿔 ANIMAL_TYPE, NAME, SEX_UPON_INTAKE 출력 (ID 순)
3. 이름이 'Lucy', 'Ella', 'Max' 중 하나인 동물 ID, 이름
4. 이름에 'el' 들어가는 동물의 ID, 이름 (이름순)
5. 들어온 날짜를 `2024-01-03` 형식으로 ID와 함께 출력
6. 회원 테이블 `USERS(USER_ID, AGE)`에서 나이 정보 없는 회원 수

<details><summary>정답 보기</summary>

```sql
-- 1
SELECT ANIMAL_ID FROM ANIMAL_INS WHERE NAME IS NULL ORDER BY ANIMAL_ID;
-- 2
SELECT ANIMAL_TYPE, IFNULL(NAME, 'No name') AS NAME, SEX_UPON_INTAKE
FROM ANIMAL_INS ORDER BY ANIMAL_ID;
-- 3
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS WHERE NAME IN ('Lucy', 'Ella', 'Max');
-- 4
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS
WHERE NAME LIKE '%el%' ORDER BY NAME;
-- 5
SELECT ANIMAL_ID, DATE_FORMAT(DATETIME, '%Y-%m-%d') AS 날짜 FROM ANIMAL_INS ORDER BY ANIMAL_ID;
-- 6
SELECT COUNT(*) AS USERS FROM USERS WHERE AGE IS NULL;
```
</details>
