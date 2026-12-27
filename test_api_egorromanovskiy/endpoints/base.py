import allure
import requests


def check_object_by_id(object_id):
    response = requests.get(url=f'http://objapi.course.qa-practice.com/object/{object_id}')
    return response.status_code


class Base:
    url = 'http://objapi.course.qa-practice.com/object'
    response = None
    response_json = None
    status_code = None

    @allure.step('Check response code is 200')
    def check_response_code_is_200(self):
        assert self.status_code == 200, f'Expected status code 200 but was {self.status_code}'

    @allure.step('Check object name is the same as sent')
    def check_name_is_correct(self, name):
        assert self.response_json['name'] == name, f"Expected name {name} but was {self.response_json['name']}"

    @allure.step('Check object color is the same as sent')
    def check_color_is_correct(self, color):
        assert self.response_json['data']['color'] == color, \
            f"Expected color {color} but was {self.response_json['data']['color']}"

    @allure.step('Check object size is the same as sent')
    def check_size_is_correct(self, size):
        assert self.response_json['data']['size'] == size, \
            f"Expected size {size} but was {self.response_json['data']['size']}"

    @allure.step('Check delete response message is successful')
    def check_delete_response_message_is_successful(self, object_id):
        response_message = f'Object with id {object_id} successfully deleted'
        assert self.response.text == response_message, f"Expected text {response_message} but was {self.response.text}"

    @allure.step('Check response code is 404')
    def check_response_code_is_404(self, object_id):
        self.status_code = check_object_by_id(object_id)
        assert self.status_code == 404, \
            f'Expected status code 404 but was {self.status_code}'

    @allure.step('Check response contains objects')
    def check_response_contains_objects(self):
        assert len(self.response_json['data']) > 0, 'No objects returned in response'

    @allure.step('Check object id in response is correct')
    def check_object_id_in_response(self, object_id):
        assert self.response_json['id'] == object_id, \
            f"Expected id = {object_id} in response but was {self.response_json['id']}"
