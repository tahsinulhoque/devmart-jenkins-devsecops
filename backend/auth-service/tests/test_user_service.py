
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database.base import Base
from app.models.user import User
from app.services.user_service import (
    create_user,
    get_user_by_email,
)
from app.utils.security import verify_password


@pytest.fixture
def db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine,
    )

    Base.metadata.create_all(bind=engine)

    session = TestingSessionLocal()

    yield session

    session.close()
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


def test_create_user(db):
    user = create_user(
        db,
        "Test User",
        "test@example.com",
        "password123",
    )

    assert user.email == "test@example.com"
    assert user.full_name == "Test User"
    assert user.password != "password123"
    assert verify_password("password123", user.password)


def test_get_user_by_email(db):
    create_user(
        db,
        "Test User",
        "test@example.com",
        "password123",
    )

    user = get_user_by_email(db, "test@example.com")

    assert user is not None
    assert user.email == "test@example.com"


def test_duplicate_email(db):
    create_user(
        db,
        "Test User",
        "test@example.com",
        "password123",
    )

    with pytest.raises(ValueError, match="Email already registered"):
        create_user(
            db,
            "Another User",
            "test@example.com",
            "password456",
        )
