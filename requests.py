import requests

response = requests.get('https://err.ee')

if response.status_code == 200:
    with open('err.html', 'w', encoding='utf-8') as file:
        file.write(response.text)
print(response.text)