import json

with open('test.json', 'r') as file:
    data = json.load(file)
    print(data)
    print(data['skills'][1]['name'])
    l = data['projects'][0]['technologies']

    for i in l:
        print(i)

    print(data['address']['city'])
