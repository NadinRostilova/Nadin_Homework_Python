import pytest
from sqlalchemy import text

def test_create_user(db_session):
    """Тест: создание пользователя."""
    # Данные для нового пользователя
    email = "test_user_1@example.com"
    subject_id = 1

    # Выполняем INSERT
    db_session.execute(
        text("INSERT INTO users (user_email, subject_id) VALUES (:email, :subject_id)"),
        {"email": email, "subject_id": subject_id}
    )
    db_session.commit()

    # Проверяем, что пользователь создан
    result = db_session.execute(
        text("SELECT user_id, user_email FROM users" \
        " WHERE user_email = :email"),
        {"email": email}
    ).fetchone()

    assert result is not None
    assert result.user_email == email

def test_update_user(db_session):
    """Тест: изменение пользователя."""
    # Создаем тестового пользователя
    email = "test_user_2@example.com"
    subject_id = 2
    db_session.execute(
        text("INSERT INTO users (user_email, subject_id)" \
        " VALUES (:email, :subject_id)"),
        {"email": email, "subject_id": subject_id}
    )
    db_session.commit()

    # Обновляем email
    new_email = "updated_test_user_2@example.com"
    db_session.execute(
        text("UPDATE users SET user_email = :new_email" \
        " WHERE user_email = :old_email"),
        {"new_email": new_email, "old_email": email}
    )
    db_session.commit()

    result = db_session.execute(
        text("SELECT user_email FROM users WHERE user_email = :new_email"),
        {"new_email": new_email}
    ).fetchone()

    assert result is not None
    assert result.user_email == new_email

def test_delete_user(db_session):
    """Тест: удаление пользователя."""
    # Создаем тестового пользователя
    email = "test_user_3@example.com"
    subject_id = 3
    db_session.execute(
        text("INSERT INTO users (user_email, subject_id) " \
        "VALUES (:email, :subject_id)"),
        {"email": email, "subject_id": subject_id}
    )
    db_session.commit()

    # Удаляем пользователя
    db_session.execute(
        text("DELETE FROM users WHERE user_email = :email"),
        {"email": email}
    )
    db_session.commit()

    # Проверяем удаление
    result = db_session.execute(
        text("SELECT * FROM users WHERE user_email = :email"),
        {"email": email}
    ).fetchone()

    assert result is None


