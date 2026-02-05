import requests
import random

API_KEY = "CG-jGaQCmThkWjAfAv4iidjKoVm"
BASE_URL = "https://api.coingecko.com/api/v3"

session = requests.Session()
session.headers.update({
    "accept": "application/json",
    "x-cg-demo-api-key": API_KEY
})


def get_prices_by_ids(ids_list):
    if not ids_list:
        return {}

    url = f"{BASE_URL}/simple/price"
    params = {
        'ids': ','.join(ids_list),
        'vs_currencies': 'usd'
    }

    try:
        response = session.get(url, params=params)
        response.raise_for_status()  # return error
        data = response.json()
        return {coin_id: data.get(coin_id, {}).get('usd') for coin_id in ids_list}
    except Exception as e:
        print(f"Ошибка при получении цен: {e}")
        return {}


def get_random_coin_ids(n=5):
    url = f"{BASE_URL}/coins/list"
    try:
        response = session.get(url)
        response.raise_for_status()
        all_coins = response.json()

        random_samples = random.sample(all_coins, n)
        return [coin['id'] for coin in random_samples]
    except Exception as e:
        print(f"Ошибка API: {e}. Используем заглушку.")
        return ["bitcoin", "ethereum", "tether", "solana", "dogecoin"]


c = 0
while c < 5:
    random_ids = get_random_coin_ids(5)
    # print(f"Выбраны монеты: {random_ids}")
    # a = ["bitcoin", "ethereum", "tether", "solana", "dogecoin"]
    prices_dict = get_prices_by_ids(random_ids)
    # prices_dict2 = get_prices_by_ids(["bitcoin", "ethereum", "tether", "solana", "dogecoin"])
    print(f"Итоговый словарь цен: {prices_dict}")
    c += 1