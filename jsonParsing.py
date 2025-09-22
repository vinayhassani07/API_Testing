import json

courses = '{"name": "John Doe","skills": ["Python", "JavaScript", "SQL"]}'

data = json.loads(courses)
print(type(data))
print(data)
print(data['name'])
print(data['skills'][0])