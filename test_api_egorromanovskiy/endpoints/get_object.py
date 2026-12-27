import requests
import allure
from test_api_egorromanovskiy.endpoints.base import Base


class GetObject(Base):
    @allure.feature('GET methods')
    @allure.story('Get all objects')
    @allure.step('Run request to get all objects')
    def send_get_all_objects_request(self):
        self.response = requests.get(url=self.url)
        self.response_json = self.response.json()
        self.status_code = self.response.status_code

    @allure.feature('GET methods')
    @allure.story('Get object by ID')
    @allure.step('Run request to get object')
    def send_get_object_by_id(self, new_object_id):
        self.response = requests.get(url=f'http://objapi.course.qa-practice.com/object/{new_object_id}')
        self.response_json = self.response.json()
        self.status_code = self.response.status_code
