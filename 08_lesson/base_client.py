import requests
import logging
from config import BASE_URL

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class APIClient:
    def __init__(self, api_key: str):
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        })
        self.base_url = BASE_URL

    def request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        logger.info(f"→ {method} {url}")
        
        if 'json' in kwargs:
            logger.info(f"!Данные: {kwargs['json']}")
        
        try:
            response = self.session.request(method, url, **kwargs)
            logger.info(f"!← Статус: {response.status_code}")
            logger.info(f"!← Ответ: {response.text}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"Ошибка запроса: {e}")
            raise
