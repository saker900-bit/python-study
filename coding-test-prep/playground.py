"""SQL 연습장 (선택 사항)

실행: python playground.py
교재의 ANIMAL_INS / ANIMAL_OUTS / USERS / ORDERS 테이블이 들어 있는 임시 DB에서
SQL을 직접 쳐볼 수 있어요. 종료는 quit

※ 이 연습장은 SQLite라서 MySQL 전용 함수(DATE_FORMAT, HOUR 등)는 안 돼요.
   SELECT / WHERE / GROUP BY / HAVING / JOIN / IS NULL / IFNULL / CASE / LIKE 는 똑같이 됩니다.
"""
import sqlite3

SETUP = """
CREATE TABLE ANIMAL_INS (ANIMAL_ID TEXT, ANIMAL_TYPE TEXT, DATETIME TEXT,
    INTAKE_CONDITION TEXT, NAME TEXT, SEX_UPON_INTAKE TEXT);
INSERT INTO ANIMAL_INS VALUES
 ('A001','Dog','2024-01-03 10:00','Normal','Lucy','Intact Female'),
 ('A002','Cat','2024-01-05 14:20','Sick','Ella','Spayed Female'),
 ('A003','Dog','2024-02-11 09:10','Aged',NULL,'Neutered Male'),
 ('A004','Cat','2024-02-20 16:45','Normal','Max','Intact Male'),
 ('A005','Dog','2024-03-01 11:30','Normal','Lucy','Spayed Female');

CREATE TABLE ANIMAL_OUTS (ANIMAL_ID TEXT, ANIMAL_TYPE TEXT, DATETIME TEXT, NAME TEXT);
INSERT INTO ANIMAL_OUTS VALUES
 ('A001','Dog','2024-01-10 12:00','Lucy'),
 ('A003','Dog','2024-02-01 15:00',NULL),
 ('A009','Dog','2024-03-03 10:00','Rex');

CREATE TABLE USERS (USER_ID INTEGER, NAME TEXT, AGE INTEGER);
INSERT INTO USERS VALUES (1,'kim',30),(2,'lee',NULL),(3,'park',25);

CREATE TABLE ORDERS (ORDER_ID INTEGER, USER_ID INTEGER, AMOUNT INTEGER);
INSERT INTO ORDERS VALUES (100,1,3000),(101,1,5000),(102,3,2000);
"""


def main():
    db = sqlite3.connect(":memory:")
    db.executescript(SETUP)
    print("테이블: ANIMAL_INS, ANIMAL_OUTS, USERS, ORDERS  (종료: quit)")
    while True:
        sql = input("\nSQL> ").strip()
        if sql.lower() in ("quit", "exit", "q"):
            break
        if not sql:
            continue
        try:
            cur = db.execute(sql)
            if cur.description:
                print(" | ".join(c[0] for c in cur.description))
                for row in cur.fetchall():
                    print(" | ".join("NULL" if v is None else str(v) for v in row))
        except sqlite3.Error as e:
            print("에러:", e)


if __name__ == "__main__":
    main()
