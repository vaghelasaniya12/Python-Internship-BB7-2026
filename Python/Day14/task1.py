import requests

url = "https://httpbin.org/status/404"

response = requests.get(url)

print("Status Code:", response.status_code)

if response.status_code == 200:
    print("Request Successful")
elif response.status_code == 404:
    print("Error: Page Not Found")
else:
    print("Something went wrong")
