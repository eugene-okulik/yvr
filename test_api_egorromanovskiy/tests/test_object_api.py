import requests
import pytest


@pytest.mark.parametrize(
    'name, color, size',
    [
        ('first', 'red', 'small'),
        ('second', 'green', 'medium'),
        ('third', 'yellow', 'big')
    ]
)
def test_create_object(create_object, name, color, size):
    body = {'data': {'color': color, 'size': size}, 'name': name}
    create_object.send_create_object_request(body=body)
    response_json = create_object.response_json
    create_object.check_response_code_is_200()
    create_object.check_name_is_correct(name)
    create_object.check_color_is_correct(color)
    create_object.check_size_is_correct(size)
    requests.delete(url=f"http://objapi.course.qa-practice.com/object/{response_json['id']}")


def test_update_object(new_object_id, update_object):
    body = {'data': {'color': 'red', 'size': 'big'}, 'id': new_object_id, 'name': 'third'}
    update_object.send_update_object_request(new_object_id, body)
    update_object.check_response_code_is_200()
    update_object.check_name_is_correct(body['name'])
    update_object.check_color_is_correct(body['data']['color'])
    update_object.check_size_is_correct(body['data']['size'])


def test_change_object(new_object_id, change_object):
    body = {'data': {'color': 'color_patched'}, 'name': 'name_patched'}
    change_object.send_change_object_request(new_object_id, body)
    change_object.check_response_code_is_200()
    change_object.check_name_is_correct(body['name'])
    change_object.check_color_is_correct(body['data']['color'])


def test_delete_object(new_object_id, delete_object):
    delete_object.send_delete_object_request(new_object_id)
    delete_object.check_delete_response_message_is_successful(new_object_id)
    delete_object.check_response_code_is_404(new_object_id)


def test_get_all_objects(get_object):
    get_object.send_get_all_objects_request()
    get_object.check_response_code_is_200()
    get_object.check_response_contains_objects()


def test_get_object(new_object_id, get_object):
    get_object.send_get_object_by_id(new_object_id)
    get_object.check_response_code_is_200()
    get_object.check_object_id_in_response(new_object_id)
