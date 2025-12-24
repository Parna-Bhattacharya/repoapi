# requests is a library which is used to testing the rest api
import json

import requests




headers = {
    'Accept': 'text/plain',
    'Content-Type': 'application/json'
}
# requests.payload={
#     "id": 100,
#     "title": "Parna",
#     "dueDate": "2025-12-08T07:19:22.084Z",
#     "completed": True
# }
json_file = open('./users.json')
json_data = json.load(json_file)
response=requests.post("https://fakerestapi.azurewebsites.net/api/v1/Activities",
                       headers=headers,
                       json=json_data)
# if you want not givving varriable name as json then you can use any other name but do suppose your varriable name data then data=json.dumps(json_payload)
print(response.status_code)
print(response.json())
data = response.json()
print(data['id'])
assert response.status_code == 200
assert data['id'] == 110
