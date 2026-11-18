# SQL ① 기본 조회 — SELECT / WHERE / ORDER BY / LIMIT

## 0. SQL이 뭐냐
DB = **엑셀 시트(테이블) 여러 개**. SQL = "이 시트에서 이런 줄만 뽑아줘" 라고 말하는 문장.

이 교재 전체에서 쓰는 예시 테이블 (프로그래머스 문제와 거의 같은 모양):

**ANIMAL_INS** (보호소에 들어온 동물)

| ANIMAL_ID | ANIMAL_TYPE | DATETIME | INTAKE_CONDITION | NAME | SEX_UPON_INTAKE |
|---|---|---|---|---|---|
| A001 | Dog | 2024-01-03 10:00 | Normal | Lucy | Intact Female |
| A002 | Cat | 2024-01-05 14:20 | Sick | Ella | Spayed Female |
| A003 | Dog | 2024-02-11 09:10 | Aged | NULL | Neutered Male |
| A004 | Cat | 2024-02-20 16:45 | Normal | Max | Intact Male |
| A005 | Dog | 2024-03-01 11:30 | Normal | Lucy | Spayed Female |

## 1. 문장 뼈대 (순서 외우기!)
```sql
SELECT   가져올 컬럼
FROM     테이블
WHERE    줄 거르는 조건
ORDER BY 정렬 기준
LIMIT    몇 개만;
```

## 2. SELECT — 어떤 컬럼?
```sql
SELECT * FROM ANIMAL_INS;                 -- * = 전부
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS;   -- 원하는 컬럼만, 쉼표로 구분
```

## 3. WHERE — 어떤 줄?
```sql
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS
WHERE INTAKE_CONDITION = 'Sick';          -- 문자는 '작은따옴표'
```
| 연산자 | 뜻 | 예 |
|---|---|---|
| `=` / `!=` 또는 `<>` | 같다 / 다르다 | `ANIMAL_TYPE = 'Dog'` |
| `>` `<` `>=` `<=` | 크기 비교 | `PRICE >= 10000` |
| `AND` / `OR` | 그리고 / 또는 | `TYPE='Dog' AND NAME='Lucy'` |
| `IN (...)` | 목록 중 하나 | `NAME IN ('Lucy','Ella')` |
| `BETWEEN a AND b` | a 이상 b 이하 | `AGE BETWEEN 10 AND 20` |
| `LIKE '%el%'` | 글자 포함 | `%` = 아무 글자 여러 개 |

⚠️ `OR` 와 `AND` 섞으면 괄호! `WHERE (A OR B) AND C`

## 4. ORDER BY — 정렬
```sql
ORDER BY ANIMAL_ID            -- 오름차순(기본, ASC)
ORDER BY DATETIME DESC        -- 내림차순 (최신순)
ORDER BY NAME, DATETIME DESC  -- 이름순, 이름 같으면 최신순
```

## 5. LIMIT — 위에서 N개만 (MySQL)
```sql
SELECT NAME FROM ANIMAL_INS ORDER BY DATETIME LIMIT 1;   -- 가장 먼저 들어온 동물
```
> Oracle 선택 시엔 LIMIT이 안 됨. **시험에서 언어 고를 수 있으면 MySQL 고르세요.**

## 6. 별칭 AS
```sql
SELECT ANIMAL_ID AS 아이디 FROM ANIMAL_INS;
```

---
## ✍️ 연습문제 (위 테이블 기준)
1. 모든 동물의 이름과 보호 시작일을 ANIMAL_ID 역순으로 조회
2. 아픈(Sick) 동물의 ID와 이름을 ID 순으로
3. 강아지(Dog) 중 Normal 상태인 동물의 ID
4. 이름이 Lucy 또는 Ella인 동물의 ID, 이름 (ID 순)
5. 가장 늦게 들어온 동물 1마리의 이름

<details><summary>정답 보기</summary>

```sql
-- 1
SELECT NAME, DATETIME FROM ANIMAL_INS ORDER BY ANIMAL_ID DESC;
-- 2
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS WHERE INTAKE_CONDITION = 'Sick' ORDER BY ANIMAL_ID;
-- 3
SELECT ANIMAL_ID FROM ANIMAL_INS WHERE ANIMAL_TYPE = 'Dog' AND INTAKE_CONDITION = 'Normal';
-- 4
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS WHERE NAME IN ('Lucy', 'Ella') ORDER BY ANIMAL_ID;
-- 5
SELECT NAME FROM ANIMAL_INS ORDER BY DATETIME DESC LIMIT 1;
```
</details>
