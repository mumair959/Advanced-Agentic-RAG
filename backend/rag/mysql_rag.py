from db.mysql import get_conn
from services.cache import get_cache, set_cache

def get_schema():

    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SHOW TABLES")
    tables = cur.fetchall()

    schema = ""

    for t in tables:
        cur.execute(f"SHOW COLUMNS FROM {t[0]}")
        cols = cur.fetchall()

        schema += f"\nTable: {t[0]}\n"
        for c in cols:
            schema += f"- {c[0]}\n"

    return schema


def get_cached_schema():

    schema = get_cache("db_schema")

    if schema:
        return schema

    schema = get_schema()
    set_cache("db_schema", schema, ttl=3600)

    return schema


def run_sql(q):

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    cur.execute(q)
    return cur.fetchall()


def ask_mysql_rag(question):

    schema = get_cached_schema()

    if "customer" in question.lower():
        sql = "SELECT * FROM customers LIMIT 5"
    else:
        sql = "SELECT * FROM orders LIMIT 5"

    try:
        data = run_sql(sql)
    except:
        data = []

    return {"sql": sql, "data": data}