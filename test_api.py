import requests
from jsonschema import validate
from schema_format import *



URL = "https://reqres.in/api"
API_KEY = "reqres_32aacffc6af6438c8b06e0d85382e118"


def test_get_user():
    response = requests.get(f"{URL}/users/11",
                            headers={"x-api-key": API_KEY})

    full_response_body = response.json()
    main_user_response = full_response_body["data"]

    assert response.status_code == 200
    validate(main_user_response,schema=get_user)



def test_create_user():
    response = requests.post(f"{URL}/users",
                            headers={"x-api-key": API_KEY},
                             json={"username":"Vadim","email":"examplemail@mail.ru","password":"qwerty1234"})

    full_response_body = response.json()
    assert response.status_code == 201
    validate(full_response_body,schema=create_user)


def test_update_user():
    response = requests.put(f"{URL}/users/11",
                            headers={"x-api-key": API_KEY},
                             json={"username":"Vadim1","email":"examplemail@mail.ru","password":"qwerty1234"})

    full_response_body = response.json()
    assert response.status_code == 200
    validate(full_response_body, schema=update_user)


def test_delete_user():
    response = requests.delete(f"{URL}/users/11",
                               headers={"x-api-key": API_KEY})

    assert response.status_code == 204


def test_error_create_user():
    response = requests.post(f"{URL}/register",
                             headers={"x-api-key": API_KEY},
                             )
    full_response_body = response.json()
    assert response.status_code == 400
    assert full_response_body['error'] == "Missing email or username"


def test_dont_find_user():
    response = requests.get(f"{URL}/users/717",
                            headers={"x-api-key": API_KEY})

    full_response_body = response.json()
    assert response.status_code == 404

def test_without_token():
    response = requests.get(f"{URL}/users",
                            headers={"x-api-key":"test_token_error"})
    full_response_body = response.json()
    assert response.status_code == 403
    assert full_response_body['error'] == 'invalid_api_key'
   