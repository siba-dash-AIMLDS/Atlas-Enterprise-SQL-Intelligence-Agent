from sqlalchemy import inspect

from app.database.connection import engine


def main():

    inspector = inspect(engine)

    print("=" * 60)
    print("Foreign Keys")
    print("=" * 60)

    for table in inspector.get_table_names():

        print(f"\n{table}")

        for fk in inspector.get_foreign_keys(table):
            print(
                f"  -> {fk['constrained_columns']} "
                f"-> {fk['referred_table']}"
            )


if __name__ == "__main__":
    main()