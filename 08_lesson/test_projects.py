import pytest
import requests
from base_client import APIClient
from projects_api import ProjectsAPI

# Фикстура: инициализация API‑клиента
@pytest.fixture
def projects_api(api_key: str):
    client = APIClient(api_key)
    return ProjectsAPI(client)

# Фикстура: данные для создания проекта
@pytest.fixture
def valid_project_data():
    return {
        "title": "Test Project",
        "users": {}
    }

# Фикстура: некорректные данные
@pytest.fixture
def invalid_project_data():
    return {
        "title": "",  # Пустое название — ошибка
        "users": {}
    }

# --- ПОЗИТИВНЫЕ ТЕСТЫ ---

def test_create_project_positive(projects_api, valid_project_data):
    response = projects_api.create_project(valid_project_data)
    assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"
    
    json_resp = response.json()
    assert "id" in json_resp  # Проверяем, что ID вернулся
    assert json_resp["id"] != ""  # ID не пустой

def test_get_project_positive(projects_api, valid_project_data):
    # Позитивный тест: получение проекта по ID
    # Создаём проект
    create_resp = projects_api.create_project(valid_project_data)
    assert create_resp.status_code == 201
    project_id = create_resp.json()["id"]
    
    # Получаем проект
    response = projects_api.get_project(project_id)
    assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"
    
    json_resp = response.json()
    assert json_resp["id"] == project_id
    assert json_resp["title"] == valid_project_data["title"]



def test_list_projects_positive(projects_api):
    #Позитивный тест: получение списка проектов
    params = {"limit": 10, "offset": 0}
    response = projects_api.list_projects(params)
    assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"
    
    json_resp = response.json()
    assert "paging" in json_resp
    assert "content" in json_resp
    assert isinstance(json_resp["content"], list)

# --- НЕГАТИВНЫЕ ТЕСТЫ ---

def test_create_project_negative_empty_title(projects_api, invalid_project_data):
    #Негативный тест: создание проекта с пустым названием
    response = projects_api.create_project(invalid_project_data)
    assert response.status_code in [400, 422], (
        f"Ожидался 400/422, получен {response.status_code}: {response.text}"
    )

def test_get_project_negative_invalid_id(projects_api):
    #Негативный тест: получение проекта с неверным ID
    response = projects_api.get_project("invalid-id-123")
    assert response.status_code == 404, (
        f"Ожидался 404, получен {response.status_code}: {response.text}"
    )

def test_update_project_negative_nonexistent(projects_api):
    #Негативный тест: обновление несуществующего проекта
    update_data = {"title": "Nonexistent", "users": {}}
    response = projects_api.update_project("nonexistent-id", update_data)
    assert response.status_code == 404, (
        f"Ожидался 404, получен {response.status_code}: {response.text}"
    )

def test_list_projects_negative_limit_exceed(projects_api):
    params = {"limit": 2000}  # Превышение лимита
    response = projects_api.list_projects(params)
    assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

    json_resp = response.json()
    content = json_resp["content"]
    assert len(content) <= 1000  # Сервер должен вернуть не больше 1000 записей
    assert json_resp["paging"]["limit"] == 1000  # Лимит ограничен на 1000