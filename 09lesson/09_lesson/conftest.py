import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Строка подключения
db_connection_string = "postgresql://postgres:26_15_27_nim#@localhost:5432/postgres"

# Создаем движок и сессию
engine = create_engine(db_connection_string)
Session = sessionmaker(bind=engine)

@pytest.fixture(scope="function")
def db_session():
    """Фикстура для работы с БД: создает сессию, очищает после теста."""
    session = Session()
    try:
        yield session
    finally:
        # Очищаем созданные данные после теста
        session.execute("DELETE FROM users WHERE user_email LIKE 'test_%';")
        session.commit()
        session.close()
