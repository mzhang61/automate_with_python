import requests

response = requests.get('https://automatetheboringstuff.com/files/rj.txt')

print(response.status_code)
print(len(response.text))
print(response.text[0:])

# raise exception
response.raise_for_status()

# not found
badResponse = requests.get('https://automatetheboringstuff.com/files/9879494156459879')
print(badResponse.status_code)
print(len(badResponse.text))
print(badResponse.text[:100])
# raise exception if download failed , do nothing if succeeded
badResponse.raise_for_status()