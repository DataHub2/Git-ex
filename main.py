import requests

url="https://journeyplanner.integration.sl.se/v2/system-info"

response=requests.get(url)
print(response.status_code)



data = response.json()
print(data)