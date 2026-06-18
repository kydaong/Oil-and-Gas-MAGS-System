"""
Creates all MAGS_Demo tables in Azure SQL.
Safe to re-run — skips tables that already exist.
"""

from connection import get_connection
from schema import ALL_TABLES


def table_exists(cursor, table_name: str) -> bool:
    cursor.execute(
        "SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = ?",
        table_name,
    )
    return cursor.fetchone()[0] > 0


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    for table_name, ddl in ALL_TABLES:
        if table_exists(cursor, table_name):
            print(f"  SKIP  {table_name} (already exists)")
            continue

        print(f"  CREATE {table_name}...")
        # Split on GO-style separators in case of multiple statements (indexes)
        statements = [s.strip() for s in ddl.split(";") if s.strip()]
        for stmt in statements:
            cursor.execute(stmt)

        print(f"  OK     {table_name}")

    conn.commit()
    conn.close()
    print("\nDatabase initialised.")


if __name__ == "__main__":
    init_db()
