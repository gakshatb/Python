import requests
from urllib.parse import urlencode


def getlocid(city):
    # Convert into an API call using URL encoding
    location_url = 'https://locator-service.api.bbci.co.uk/locations?' + urlencode({
        'api_key': 'AGbFAKx58hyjQScCXIYrxuEwJh2W2cmv',
        's': city,
        'stack': 'aws',
        'locale': 'en',
        'filter': 'international',
        'place-types': 'settlement,airport,district',
        'order': 'importance',
        'a': 'true',
        'format': 'json'
    })
    result = requests.get(location_url).json()['response']['results']['results']
    data = []
    for res in result:
        data.append(tuple([res['name'], res['id']]))
    return data


if __name__ == '__main__':
    while True:
        test_city = input("Enter city: ").lower()
        if test_city == "exit":
            break
        for res in getlocid(test_city):
            print(f'Location ID Of {res[0].capitalize()} is {res[1]}')
