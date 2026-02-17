import pytest

# Здесь укажите ваш API‑ключ 
API_KEY = ""

@pytest.fixture
def api_key():
    return API_KEY