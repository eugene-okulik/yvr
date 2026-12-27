import requests
import allure
from test_api_egorromanovskiy.endpoints.base import Base


class PatchObject(Base):
    @allure.feature('PATCH methods')
    @allure.story('Change object')
    def send_change_object_request(self, new_object_id, body):
        self.response = requests.patch(url=f'{self.url}/{new_object_id}', json=body)
        self.response_json = self.response.json()
        self.status_code = self.response.status_code
