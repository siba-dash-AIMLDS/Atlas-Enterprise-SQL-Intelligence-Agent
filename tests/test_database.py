from sqlalchemy import inspect

from app.database.connection import engine


def main():
    inspector = inspect(engine)

    print("=" * 50)
    print("Atlas Database Verification")
    print("=" * 50)

    tables = inspector.get_table_names()

    print("\nTables Created:\n")

    for table in sorted(tables):
        print(table)

    print(f"\nTotal Tables : {len(tables)}")


if __name__ == "__main__":
    main()