# model/pgsql_test.py

import psycopg
import psycopg_pool # 커넥션 풀
from config import config

pool_default = psycopg_pool.ConnectionPool(
    config.PGSQL_TEST_DATABASE_STRING,
    min_size=config.PGSQL_TEST_POOL_MIN_SIZE,
    max_size=config.PGSQL_TEST_POOL_MAX_SIZE,
    max_idle=config.PGSQL_TEST_POOL_MAX_IDLE,
)

def list_admin(): # admin 테이블 내용 가져옴
    with pool_default.connection() as conn: # 커넥션 하나 얻어옴
        cur = conn.cursor(row_factory=psycopg.rows.dict_row) # cursor 객체 가져옴

        try:
            cur.execute("CALL SP_L_ADMIN('out1')")
            results = cur.execute("FETCH ALL FROM out1").fetchall()
            conn.commit()
        except psycopg.OperationalError as err:
            print(f'Error querying: {err}')
        except psycopg.ProgrammingError as err:
            print('Database error via psycopg. %s', err)
            results = False
        except psycopg.IntegrityError as err:
            print('PostgreSQL integrity error via psycopg. %s', err)
            results = False

    return results

# def list_admin(): # admin 테이블 내용 가져옴
#     with pool_default.connection() as conn: # 커넥션 하나 얻어옴
#         cur = conn.cursor(row_factory=psycopg.rows.dict_row) # cursor 객체 가져옴
#
#         try:
#             results = cur.execute("SELECT * FROM TB_ADMIN").fetchall()
#         except psycopg.OperationalError as err:
#             print(f'Error querying: {err}')
#         except psycopg.ProgrammingError as err:
#             print('Database error via psycopg. %s', err)
#             results = False
#         except psycopg.IntegrityError as err:
#             print('PostgreSQL integrity error via psycopg. %s', err)
#             results = False
#
#     return results