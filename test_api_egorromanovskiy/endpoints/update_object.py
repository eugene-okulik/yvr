import requests
import allure
from test_api_egorromanovskiy.endpoints.base import Base


class UpdateObject(Base):

    @allure.feature('PUT methods')
    @allure.story('Update object')
    def send_update_object_request(self, new_object_id, body):
        self.response = requests.put(url=f'{self.url}/{new_object_id}', json=body)
        self.response_json = self.response.json()
        self.status_code = self.response.status_code
