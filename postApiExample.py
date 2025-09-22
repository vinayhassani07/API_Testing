import requests
from utilities.configuration import *

# import configparser
# config=configparser.ConfigParser()
# config.read('utilities/properties.ini')
config = getConfig()
response = requests.post(config['API']['endpoint'] + '/Library/Addbook.php',
                         json={
                             "name": "Learn Appium Automation with Java",
                             "isbn": "bcdef",
                             "aisle": "22777",
                             "author": "John foe"
                         }, headers={'Content-Type': 'application/json'}, )

print(response.json())

book_id = response.json()['ID']
print(book_id)

response_delete = requests.post('http://216.10.245.166/Library/DeleteBook.php', json={"ID": book_id},
                                headers={'Content-Type': 'application/json'}, )

print(response_delete.json())

# Authentication
aut_url = "https://api.github.com/user/repos"

github_response = requests.get(aut_url, auth=('vinayhassani07', '*Vinay@123*'), )
print(github_response.status_code)
