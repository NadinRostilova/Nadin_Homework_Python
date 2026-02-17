from base_client import APIClient
import requests

class ProjectsAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def create_project(self, data: dict) -> requests.Response:
       # """POST /api-v2/projects"""
        return self.client.request("POST", "/projects", json=data)

    def get_project(self, project_id: str) -> requests.Response:
        #"""GET /api-v2/projects/{id}"""
        return self.client.request("GET", f"/projects/{project_id}")

    def update_project(self, project_id: str, data: dict) -> requests.Response:
        #"""PUT /api-v2/projects/{id}"""
        return self.client.request("PUT", f"/projects/{project_id}", json=data)

    def list_projects(self, params: dict = None) -> requests.Response:
        #"""GET /api-v2/projects"""
        return self.client.request("GET", "/projects", params=params)
