# 🔥 시험 직전 치트시트

## SQL
```sql
SELECT 컬럼 FROM 테이블 WHERE 조건 GROUP BY 묶을것 HAVING 집계조건 ORDER BY 정렬 [DESC] LIMIT n;
-- 실행순서: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
```
| 하고 싶은 것 | 쓰는 것 |
|---|---|
| 조건 여러 개 | `AND` / `OR` (섞으면 괄호) |
| 목록 중 하나 | `IN ('a','b')` |
| 글자 포함 | `LIKE '%el%'` |
| 비어 있는 값 | `IS NULL` / `IS NOT NULL` (❌ `= NULL`) |
| NULL 대신 다른 값 | `IFNULL(col, '대체')` / `COALESCE` |
| 개수 | `COUNT(*)`(NULL 포함) / `COUNT(col)`(NULL 제외) / `COUNT(DISTINCT col)` |
| ~별로 | `GROUP BY` (SELECT엔 묶은 컬럼 + 집계함수만) |
| 집계 결과로 거르기 | `HAVING COUNT(*) >= 2` |
| **중복 찾기** | `GROUP BY col HAVING COUNT(*) > 1` |
| 둘 다 있는 것 | `A JOIN B ON A.id = B.id` |
| **A엔 있고 B엔 없음** | `A LEFT JOIN B ON A.id=B.id WHERE B.id IS NULL` |
| 조건별 값 | `CASE WHEN 조건 THEN 'O' ELSE 'X' END` |
| 날짜 형식 | `DATE_FORMAT(dt, '%Y-%m-%d')`, `YEAR()`, `MONTH()`, `HOUR()` |
| 반올림 | `ROUND(AVG(x), 0)` |

✅ 제출 전 체크: 컬럼 **순서·이름(AS)** 문제와 같나? **ORDER BY** 빠뜨리지 않았나? 문자열 '작은따옴표'?

## Python
```python
s.strip()  s.split()  s.split(",")  "x" in s  int(s)  len(x)
lst.append(x)  sum(lst)  max(lst)  sorted(lst, reverse=True)  lst[0]  lst[-1]  lst[1:]
d.get(k, 0)  d.items()  for k, v in d.items():
cnt[k] = cnt.get(k, 0) + 1          # 세기
for line in lines:
    line = line.strip()
    if not line: continue           # 빈 줄 건너뛰기
```
🐞 자주 나오는 버그: 들여쓰기 / `int()` 안 해서 문자+숫자 / 인덱스 0부터 / `=` vs `==`

## 멘탈
- 처음 보는 문제 → 일단 `SELECT * FROM 테이블` 로 데이터 모양부터 확인
- 한 번에 다 쓰지 말고 **WHERE → GROUP BY → ORDER BY 순으로 한 줄씩 붙이며** 실행
- 부분 점수 있으면 다 못 풀어도 끝까지 제출
