import requests
head = {'Content-Type': 'application/json',
        'Authorization': 'Bearer 445bd3d6cb37b81630ee7ad58ab099c0a4753ef6d65ecba90378183803fca590'
        }
body={

    "name": "priya singh",
    "email": "teeest12347700hyyedwhhjdddu5yyyy@gmail.com",
    "gender": "female",
    "status": "active"
}
url="https://gorest.co.in/public/v2/users"

response=requests.post(url,json=body,headers=head)
getrespons=requests.get(url+'/'+str(response.json()['id']),headers=head)
print(response.json())
print(getrespons.json())
assert response.status_code == 201