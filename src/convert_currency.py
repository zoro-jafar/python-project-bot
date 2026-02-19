import requests


def exchange_rate(base, target):
    url = f'https://api.exchangerate-api.com/v4/latest/{base}'
    response = requests.get(url)
    if response.status_code != 200:
        return "Error"

    else:
        response = response.json()
        return response['rate'][target]



if __name__ == '__main__':
    base = input('enter base currency: ').upper()
    target = input('enter base currency: ').upper()
    rate = exchange_rate(base, target)
    print(rate)