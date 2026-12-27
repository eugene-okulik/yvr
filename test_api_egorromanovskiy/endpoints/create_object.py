import requests
import allure
from test_api_egorromanovskiy.endpoints.base import Base


class CreateObject(Base):

    @allure.feature('POST methods')
    @allure.story('Create object')
    @allure.step('Send create object request')
    def send_create_object_request(self, body):
        self.response = requests.post(url=self.url, json=body)
        self.response_json = self.response.json()
        self.status_code = self.response.status_code
