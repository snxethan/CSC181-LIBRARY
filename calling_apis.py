# Import the requests library.
import requests


# Use the https://randomuser.me/apiLinks to an external site. endpoint to fetch a random user.
url = "https://randomuser.me/api/?results=10"

# Next, look at their documentation and find the endpoint the returns multiple users.
# Parse the JSON response.
resp = requests.get(url)

if(resp.status_code == 200):
    data = resp.json() # the response knows how to convert JSOn to python objects for us


# Get 10 users from the API and print the following details about each of them to the console.

# Full name (title + first + last)

# Email

# Phone

# Country and city

# Username and password

for user in data["results"]:
    print(f"Full Name: {user['name']['title']} {user['name']['first']} {user['name']['last']}")
    print(f"Email: {user['email']}")
    print(f"Phone: {user['phone']}")
    print(f"Location: {user['location']['country']}, {user['location']['city']}")
    print(f"Username: {user['login']['username']}, Password: {user['login']['password']}")
    print("="*20)