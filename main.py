from app.config.settings import settings


def main() -> None:
    print("=" * 60)
    print("🚀 Project Atlas - Enterprise SQL Intelligence Agent")
    print("=" * 60)
    print(f"Environment : {settings.environment}")
    print(f"Database    : {settings.database_url}")
    print("=" * 60)


if __name__ == "__main__":
    main()