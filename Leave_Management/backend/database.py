try:
    from sqlalchemy import create_engine  # type: ignore[import]
    from sqlalchemy.orm import sessionmaker, declarative_base  # type: ignore[import]
except ImportError as exc:
    raise ImportError(
        "sqlalchemy is required. Install it with 'pip install sqlalchemy'"
    ) from exc

DATABASE_URL = "sqlite:///leave_management.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()