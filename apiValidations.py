import json

import requests

response=requests.get('http://216.10.245.166/Library/GetBook.php',
                      params={'AuthorName': 'Rahul Shetty'}, )
# print(response.text)
# print(type(response.text))
# dict_response=json.loads(response.text)
# for i in dict_response:
#     if i['isbn']=='PSRS':
#         print(i['isbn'])
json_response=response.json()
print(json_response[0]['isbn'])
print(type(json_response))
for i in json_response:
    if i['isbn']=='RGHCC':
        print(i)
print(json_response[0])
print(response.status_code)
