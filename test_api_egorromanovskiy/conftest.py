import pytest
import requests
from test_api_egorromanovskiy.endpoints.create_object import CreateObject
from test_api_egorromanovskiy.endpoints.delete_object import DeleteObject
from test_api_egorromanovskiy.endpoints.get_object import GetObject
from test_api_egorromanovskiy.endpoints.update_object import UpdateObject
from test_api_egorromanovskiy.endpoints.change_object import PatchObject


@pytest.fixture()
def create_object():
    return CreateObject()


@pytest.fixture()
def update_object():
    return UpdateObject()


@pytest.fixture()
def change_object():
    return PatchObject()


@pytest.fixture()
def delete_object():
    return DeleteObject()


@pytest.fixture()
def get_object():
    return GetObject()


@pytest.fixture()
def new_object_id(create_object):
    body = {'data': {'color': 'color', 'size': 'size'}, 'name': 'name'}
    create_object.send_create_object_request(body=body)
    object_id = create_object.response_json['id']
    yield object_id
    requests.delete(url=f'http://objapi.course.qa-practice.com/object/{object_id}')
