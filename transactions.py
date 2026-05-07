from db import get_connection
from psycopg2 import extensions

ISOLATION_LEVELS = {
    "read_committed": extensions.ISOLATION_LEVEL_READ_COMMITTED,
    "repeatable_read": extensions.ISOLATION_LEVEL_REPEATABLE_READ,
    "serializable": extensions.ISOLATION_LEVEL_SERIALIZABLE,
}

def run_transaction(queries, isolation_level="read_committed"):
    conn = get_connection()
    conn.set_isolation_level(ISOLATION_LEVELS[isolation_level])
    try:
        cur = conn.cursor()
        for query, params in queries:
            cur.execute(query, params)
        conn.commit()
        cur.close()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()