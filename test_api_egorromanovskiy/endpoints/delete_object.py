import allure
import requests
from test_api_egorromanovskiy.endpoints.base import Base


class DeleteObject(Base):
    @allure.feature('DELETE methods')
    @allure.story('Delete object')
    def send_delete_object_request(self, new_object_id):
        self.response = requests.delete(url=f'{self.url}/{new_object_id}')
