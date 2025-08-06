import requests

while True:
    country = input("Enter Country: \n")
    if country.lower() == 'exit':
        break
    url = f"https://restcountries.com/v3.1/name/{country}"
    response = requests.get(url)
    data = response.json()[-1]
    print(f"Capital: {data['capital'][0]}")
    print(f"Region: {data['region']}")
    print(f"Population: {data['population']}")
    print(f"Languages: {data['languages']}")
    print(f"Flag: {data['flag']}")
