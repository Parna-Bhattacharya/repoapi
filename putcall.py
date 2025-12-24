import requests
head={
    'Accept':'text/plain'
}

response = requests.get('https://fakerestapi.azurewebsites.net/api/v1/Activities/12',headers=head)

print("before update")
print(response.json())
hearder={
    'Accept':'text/plain',
    'Content-Type':'application/json'

}
put_payload={
    "id": 15,
    "title": "parna",
    "dueDate": "2025-12-08T21:36:11.9714517+00:00",
    "completed": False

}
response_put=requests.put('https://fakerestapi.azurewebsites.net/api/v1/Activities/3',headers=hearder,json=put_payload)
print("after update")
print(response_put.json())
