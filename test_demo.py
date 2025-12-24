# import requests
# import pytest
# def test_get_demo():
#     header={
#         'Content-Type': 'application/json',
#     }
#     base_url = 'https://reqres.in'
#     response = requests.get(url=base_url+'/api/users/2', headers=header)
#     assert response.status_code == 200
#     print(response.text)
import requests
import pytest

def test_demo():
    headers = {
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0"   # This is the KEY fix
    }

    base_url = "https://reqres.in"
    response = requests.get(base_url + "/api/users/2", headers=headers)

    print(response.status_code)
    print(response.text)
    assert response.status_code == 200
