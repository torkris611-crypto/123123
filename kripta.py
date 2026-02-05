import json
import requests
import time
import random
API_KEY = "CG-jGaQCmThkWjAfAv4iidjKoVm"


class Kripta:
    def __init__(self):
        self.kripta = {}
        self.current_user = None
        self.current_user_data = None
        self.reg_instance = None
        self.last_update_time = 0
        self.update_interval = 60
        self.SUPERADMIN_COMMISSION_RATE = 0.01
        self.update_kripta_from_api()

    def update_kripta_from_api(self, force=False):
        current_time = time.time()

        if not force and current_time - self.last_update_time < self.update_interval:
            return

        crypto_map = {
            "Bitcoin": "bitcoin",
            "Ethereum": "ethereum",
            "Tether": "tether",
            "Binance Coin": "binancecoin",
            "Solana": "solana",
            "XRP": "ripple",
            "Cardano": "cardano",
            "Dogecoin": "dogecoin"
        }

        try:
            url = "https://api.coingecko.com/api/v3/simple/price"
            params = {
                'ids': ','.join(crypto_map.values()),
                'vs_currencies': 'usd'
            }
            headers = {
                'accept': 'application/json',
                'x-cg-demo-api-key': API_KEY
            }

            response = requests.get(url, params=params, headers=headers)
            data = response.json()

            print("\n" + "=" * 50)
            print("АКТУАЛЬНЫЕ ЦЕНЫ КРИПТОВАЛЮТ")
            print("=" * 50)

            for name, api_id in crypto_map.items():
                if api_id in data and 'usd' in data[api_id]:
                    self.kripta[name] = data[api_id]['usd']
                    print(f"✓ {name:20}: ${data[api_id]['usd']:,.4f}")
                else:
                    if name in self.kripta:
                        print(f" {name:20}: ${self.kripta[name]:,.4f} (старые данные)")
                    else:
                        default_prices = {
                            "Bitcoin": 69632.38,
                            "Ethereum": 3523.85,
                            "Tether": 1.00,
                            "Binance Coin": 578.11,
                            "Solana": 187.77,
                            "XRP": 0.6253,
                            "Cardano": 0.6464,
                            "Dogecoin": 0.20
                        }
                        self.kripta[name] = default_prices.get(name, 0)
                        print(f"⚠ {name:20}: ${self.kripta[name]:,.4f} (данные по умолчанию)")

            self.last_update_time = current_time
            print(f"\n✓ Цены обновлены: {time.strftime('%H:%M:%S')}")
            print("=" * 50)

        except Exception as e:
            print(f" Ошибка обновления цен: {e}")
            if not self.kripta:
                default_prices = {
                    "Bitcoin": 69632.38,
                    "Ethereum": 3523.85,
                    "Tether": 1.00,
                    "Binance Coin": 578.11,
                    "Solana": 187.77,
                    "XRP": 0.6253,
                    "Cardano": 0.6464,
                    "Dogecoin": 0.20
                }
                self.kripta = default_prices.copy()
                print("Используются данные по умолчанию")


    def Roulette(self):
        roulette ={
            1: "провал",3: "провал",4: "провал", 5: "криптобосс",
            6: "провал",7: "провал",8: "провал",9: "провал",
            10: "провал",11: "провал",12: "первыйраз",13: "провал",
            14: "провал",15: "провал",16: "провал",
            17: "провал",18: "провал",19: "провал",20: "провал",21: "провал",22: "первыйраз",
            23: "провал",24: "провал",25: "провал",26: "провал",27: "провал",
            28: "провал",29: "провал",30: "криптобосс",31: "провал",32: "провал",33: "криптобосс",
            34: "провал",35: "провал",36: "провал",37: "провал",38: "провал",
            39: "провал",40: "провал",41: "провал",42: "криптобосс", 43: "провал",44: "первыйраз"
        }
        balans = self.GetBalans()

        yes = input("\nГотовы сыграть? (да/нет): ").strip().lower()

        if yes in ["да", "yes", "y", "д"]:


            keyy = random.randint(1, 44)
            result = roulette.get(keyy, "провал")

            print(f"\n Выпало число: {keyy}")
            print(f" Результат: {result}")


            self.current_user_data['balans'] = balans - 5


            if self.reg_instance:
                self.reg_instance.AddCommissionToSuperadmin(5, "рулетка")



            if result == "первыйраз":
                print(" ПОЗДРАВЛЯЕМ! ВЫ ВЫИГРАЛИ! ")
                print(" Промокод 'первыйраз' на 5000$ ")
                print("\n Используйте промокод в разделе 'Промокоды'")

            elif result == "криптобосс":
                print(" ПОЗДРАВЛЯЕМ! ВЫ ВЫИГРАЛИ! ")
                print(" Промокод 'криптобосс' на 2000$ ")
                print("\n Используйте промокод в разделе 'Промокоды'")

            else:  #
                print(" К сожалению, вы ничего не выиграли ")
                print("\n Попробуйте еще раз! Удача ждет!")


            self.SaveUserToFile()

            print(f"\nВаш новый баланс: ${self.GetBalans():.2f}")
            print("=" * 50)


            again = input("\n Сыграть еще раз? (да/нет): ").strip().lower()
            if again in ["да", "yes", "y", "д"]:
                self.Roulette()

        else:
            print("Игра отменена")




    def Promo_Codes(self):
        if not self.current_user_data:
            print("Вы не вошли в систему!")
            return

        print("\n" + "=" * 40)
        print("ПРОМОКОДЫ")
        print("=" * 40)
        print("дайтеденег - 10000$ (один раз)")
        print("Другие промокоды ищите на сайтах и выигрывайте в конкурсе!!!")
        print("=" * 40)

        promo = input("\nВведите промокод: ")

        if 'promo_codes' not in self.current_user_data:
            self.current_user_data['promo_codes'] = {}

        if promo == "дайтеденег":
            if 'дайтеденег' in self.current_user_data['promo_codes']:
                print("Этот промокод уже использован!")
                return

            bonus = 10000
            self.current_user_data['balans'] = self.current_user_data.get('balans', 10000) + bonus

            self.current_user_data['promo_codes']['дайтеденег'] = {
                'used': True,
                'date': time.strftime("%Y-%m-%d %H:%M:%S"),
                'bonus': bonus
            }

            self.SaveUserToFile()
            print(f" Промокод применен!")
            print(f" Вам начислили: ${bonus}")
            print(f" Ваш баланс: ${self.GetBalans():.2f}")

        elif promo == "первыйраз":
            if 'первыйраз' in self.current_user_data['promo_codes']:
                print("Этот промокод уже использован!")
                return

            bonus = 5000
            self.current_user_data['balans'] = self.current_user_data.get('balans', 10000) + bonus

            self.current_user_data['promo_codes']['первыйраз'] = {
                'used': True,
                'date': time.strftime("%Y-%m-%d %H:%M:%S"),
                'bonus': bonus
            }

            self.SaveUserToFile()
            print(f" Промокод применен!")
            print(f" Вам начислили: ${bonus}")
            print(f" Ваш баланс: ${self.GetBalans():.2f}")

        elif promo == "криптобосс":
            if 'криптобосс' in self.current_user_data['promo_codes']:
                print("Этот промокод уже использован!")
                return

            bonus = 2000
            self.current_user_data['balans'] = self.current_user_data.get('balans', 10000) + bonus

            self.current_user_data['promo_codes']['криптобосс'] = {
                'used': True,
                'date': time.strftime("%Y-%m-%d %H:%M:%S"),
                'bonus': bonus
            }

            self.SaveUserToFile()
            print(f" Промокод применен!")
            print(f" Вам начислили: ${bonus}")
            print(f" Ваш баланс: ${self.GetBalans():.2f}")

        else:
            print("Неверный промокод!")

    def Sale(self):
        self.update_kripta_from_api()

        if not self.current_user_data or 'crypto' not in self.current_user_data or not self.current_user_data['crypto']:
            print("У вас нет криптовалюты для продажи!")
            return

        crypto_data = self.current_user_data.get('crypto', {})

        print("\n" + "=" * 50)
        print("ВАШИ КРИПТОАКТИВЫ ДЛЯ ПРОДАЖИ")
        print("=" * 50)

        crypto_list = list(crypto_data.keys())
        for i, crypto in enumerate(crypto_list, 1):
            amount = crypto_data[crypto]['amount']
            buy_price = crypto_data[crypto].get('buy_price', 0)
            current_price = self.kripta.get(crypto, 0)
            current_value = amount * current_price
            profit_loss = current_value - (amount * buy_price)

            print(f"{i}. {crypto}:")
            print(f"   Количество: {amount:.6f}")
            print(f"   Цена покупки: ${buy_price:.4f}")
            print(f"   Текущая цена: ${current_price:.4f}")
            print(f"   Текущая стоимость: ${current_value:.2f}")
            if buy_price > 0:
                profit_percent = (profit_loss / (amount * buy_price)) * 100 if amount * buy_price > 0 else 0
                print(f"   Прибыль/убыток: ${profit_loss:+.2f} ({profit_percent:+.2f}%)")
            print("-" * 50)

        try:
            crypto_num = int(input(f"\nВыберите номер криптовалюты для продажи (1-{len(crypto_list)}): "))
            if crypto_num < 1 or crypto_num > len(crypto_list):
                print("Неверный номер криптовалюты!")
                return
        except ValueError:
            print("Пожалуйста, введите число!")
            return

        selected_crypto = crypto_list[crypto_num - 1]
        crypto_info = crypto_data[selected_crypto]
        available_amount = crypto_info['amount']

        print(f"\nВы выбрали: {selected_crypto}")
        print(f"Доступное количество: {available_amount:.6f}")
        print(f"Текущая цена: ${self.kripta.get(selected_crypto, 0):.4f}")

        try:
            amount_to_sell = float(
                input(f"Сколько {selected_crypto} вы хотите продать? (макс: {available_amount:.6f}): "))
            if amount_to_sell <= 0:
                print("Количество должно быть больше 0!")
                return
            if amount_to_sell > available_amount:
                print(f"Недостаточно {selected_crypto} для продажи!")
                print(f"Доступно: {available_amount:.6f}, запрошено: {amount_to_sell:.6f}")
                return
        except ValueError:
            print("Пожалуйста, введите число!")
            return

        current_price = self.kripta.get(selected_crypto, 0)
        total_revenue = amount_to_sell * current_price


        commission = total_revenue * self.SUPERADMIN_COMMISSION_RATE
        revenue_after_commission = total_revenue - commission

        buy_price = crypto_info.get('buy_price', 0)
        profit_loss = revenue_after_commission - (amount_to_sell * buy_price)

        print(f"\n" + "=" * 50)
        print("ПОДТВЕРЖДЕНИЕ ПРОДАЖИ")
        print("=" * 50)
        print(f"Криптовалюта: {selected_crypto}")
        print(f"Количество: {amount_to_sell:.6f}")
        print(f"Цена продажи: ${current_price:.4f}")
        print(f"Общая выручка: ${total_revenue:.2f}")


        if self.current_user != 'admin':
            print(f"Комиссия суперадмина ({self.SUPERADMIN_COMMISSION_RATE * 100}%): -${commission:.4f}")
            print(f"Выручка после комиссии: ${revenue_after_commission:.2f}")
        else:
            print(f" Суперадмин освобожден от комиссии")
            revenue_after_commission = total_revenue

        if buy_price > 0:
            profit_percent = (profit_loss / (amount_to_sell * buy_price)) * 100 if amount_to_sell * buy_price > 0 else 0
            print(f"Прибыль/убыток: ${profit_loss:+.2f} ({profit_percent:+.2f}%)")

        confirm = input("\nВы уверены, что хотите продать? (да/нет): ")

        if confirm.lower() not in ['да', 'yes', 'y', 'д']:
            print("Продажа отменена.")
            return

        try:
            if self.current_user != 'admin':

                self.current_user_data['balans'] = self.current_user_data.get('balans',
                                                                              10000) + revenue_after_commission

                if self.reg_instance:
                    self.reg_instance.AddCommissionToSuperadmin(commission, "продажа")
            else:

                self.current_user_data['balans'] = self.current_user_data.get('balans', 100000) + total_revenue
                print("✓ Суперадмин освобожден от комиссии")

            new_amount = available_amount - amount_to_sell
            if new_amount > 0:
                self.current_user_data['crypto'][selected_crypto]['amount'] = new_amount
            else:
                del self.current_user_data['crypto'][selected_crypto]

            if 'achievements' in self.current_user_data:
                self.current_user_data['achievements']['trades'] += 1

            self.SaveUserToFile()

            print(f"\nПродажа успешно совершена!")
            print(f" Продано: {amount_to_sell:.6f} {selected_crypto}")
            print(f" Цена продажи: ${current_price:.4f}")
            if self.current_user != 'admin':
                print(f" Общая выручка: ${total_revenue:.2f}")
                print(f" Комиссия: -${commission:.4f}")
                print(f" Получено после комиссии: ${revenue_after_commission:.2f}")
            else:
                print(f" Получено: ${total_revenue:.2f}")
            print(f"Прибыль: ${profit_loss:+.2f}")
            print(f" Новый баланс: ${self.GetBalans():.2f}")

        except Exception as e:
            print(f"Ошибка при продаже: {e}")

    def SetRegInstance(self, reg):
        self.reg_instance = reg

    def SaveUserToFile(self):
        if self.current_user and self.current_user_data and self.reg_instance:
            self.reg_instance.SaveUserData(self.current_user, self.current_user_data)

    def GetBalans(self):
        if self.current_user_data:
            return self.current_user_data.get('balans', 10000.00)
        return 10000.00

    def PrintKripta(self):
        self.update_kripta_from_api()

        print("\n" + "=" * 50)
        print("ДОСТУПНЫЕ КРИПТОВАЛЮТЫ")
        print("=" * 50)
        for i, (name, price) in enumerate(self.kripta.items(), 1):
            print(f"{i:2}. {name:20}: ${price:,.4f}")
        print("=" * 50)

    def Purchase(self):
        self.update_kripta_from_api()

        balans = self.GetBalans()
        if balans <= 0:
            print("Недостаточно средств на балансе!")
            return

        print("\n" + "=" * 50)
        print("ПОИСК КРИПТОВАЛЮТЫ ДЛЯ ПОКУПКИ")
        print("=" * 50)

        try:
            url = "https://api.coingecko.com/api/v3/coins/markets"
            params = {
                'vs_currency': 'usd',
                'order': 'market_cap_desc',
                'per_page': 50,
                'page': 1,
                'sparkline': 'false'
            }

            response = requests.get(url, params=params)
            data = response.json() if response.status_code == 200 else []

            if not data:
                print("Ошибка получения данных с API")
                print("Используем локальные данные...")
                self.PrintKripta()
                crypto_list = list(self.kripta.keys())
                price_dict = self.kripta
            else:
                crypto_list = []
                price_dict = {}

                print("ТОП-20 КРИПТОВАЛЮТ ДЛЯ ПОКУПКИ:")
                print("-" * 50)

                for i, coin in enumerate(data[:20], 1):
                    name = coin.get('name', 'Unknown')
                    symbol = coin.get('symbol', '').upper()
                    price = coin.get('current_price', 0)

                    crypto_list.append(name)
                    price_dict[name] = price

                    print(f"{i:2}. {name:25} ({symbol:6}) - ${price:,.4f}")

                print("-" * 50)
                print(f"Всего доступно: {len(crypto_list)} криптовалют")
                print("=" * 50)

        except Exception as e:
            print(f"Ошибка API: {e}")
            print("Используем локальные данные...")
            self.PrintKripta()
            crypto_list = list(self.kripta.keys())
            price_dict = self.kripta

        print("\nКак найти криптовалюту:")
        print("1. Ввести полное название (например: Bitcoin)")
        print("2. Ввести символ (например: BTC)")
        print("3. Поиск по части названия (например: bit)")

        search_input = input("\nВведите название или символ криптовалюты: ").strip().lower()

        found_coins = []

        for coin_name in crypto_list:
            if search_input == coin_name.lower():
                selected_crypto = coin_name
                price = price_dict[coin_name]
                print(f"\n✓ Найдено точное совпадение: {selected_crypto}")
                break

            if search_input in coin_name.lower():
                found_coins.append(coin_name)
        else:
            if found_coins:
                print(f"\nНайдено {len(found_coins)} совпадений:")
                print("-" * 40)
                for i, coin in enumerate(found_coins, 1):
                    price = price_dict[coin]
                    print(f"{i}. {coin} - ${price:,.4f}")
                print("-" * 40)

                try:
                    choice = int(input(f"Выберите номер (1-{len(found_coins)}): "))
                    if 1 <= choice <= len(found_coins):
                        selected_crypto = found_coins[choice - 1]
                        price = price_dict[selected_crypto]
                    else:
                        print("Неверный номер!")
                        return
                except ValueError:
                    print("Введите число!")
                    return
            else:
                print("Криптовалюта не найдена!")
                return

        print(f"\nВы выбрали: {selected_crypto}")
        print(f"Текущая цена: ${price:,.4f}")
        print(f"Ваш баланс: ${balans:.2f}")

        if price > 0:
            max_amount = balans / price
            print(f"Максимум можно купить: {max_amount:.6f} {selected_crypto}")
        else:
            print("Цена не доступна")
            return

        try:
            amount = float(input(f"Сколько {selected_crypto} вы хотите купить? "))
            if amount <= 0:
                print("Количество должно быть больше 0!")
                return
        except ValueError:
            print("Пожалуйста, введите число!")
            return

        total_cost = amount * price


        commission = total_cost * self.SUPERADMIN_COMMISSION_RATE
        total_cost_with_commission = total_cost + commission

        if total_cost_with_commission > balans:
            print(f"Недостаточно средств!")
            print(f"Стоимость покупки: ${total_cost:.2f}")
            print(f"Комиссия суперадмина ({self.SUPERADMIN_COMMISSION_RATE * 100}%): ${commission:.4f}")
            print(f"Итого: ${total_cost_with_commission:.2f}")
            print(f"Ваш баланс: ${balans:.2f}")
            return

        print(f"\nДетали покупки:")
        print(f"Стоимость покупки: ${total_cost:.2f}")
        print(f"Комиссия суперадмина ({self.SUPERADMIN_COMMISSION_RATE * 100}%): ${commission:.4f}")
        print(f"Итого к списанию: ${total_cost_with_commission:.2f}")

        if self.current_user_data:

            if self.current_user != 'admin':

                self.current_user_data['balans'] = self.current_user_data.get('balans',
                                                                              10000) - total_cost_with_commission


                if self.reg_instance:
                    self.reg_instance.AddCommissionToSuperadmin(commission, "покупка")
            else:

                self.current_user_data['balans'] = self.current_user_data.get('balans', 100000) - total_cost
                print("✓ Суперадмин освобожден от комиссии")

            if 'crypto' not in self.current_user_data:
                self.current_user_data['crypto'] = {}

            if selected_crypto not in self.current_user_data['crypto']:
                self.current_user_data['crypto'][selected_crypto] = {
                    'amount': amount,
                    'buy_price': price,
                    'buy_time': time.strftime("%Y-%m-%d %H:%M:%S")
                }
            else:
                existing = self.current_user_data['crypto'][selected_crypto]
                total_amount = existing['amount'] + amount
                avg_price = (existing['buy_price'] * existing['amount'] + price * amount) / total_amount
                self.current_user_data['crypto'][selected_crypto] = {
                    'amount': total_amount,
                    'buy_price': avg_price,
                    'buy_time': time.strftime("%Y-%m-%d %H:%M:%S")
                }

            if 'achievements' not in self.current_user_data:
                self.current_user_data['achievements'] = {'topup_count': 0, 'crypto_count': 0, 'trades': 0}

            self.current_user_data['achievements']['trades'] += 1

            if selected_crypto not in self.current_user_data.get('crypto_before', []):
                if 'crypto_before' not in self.current_user_data:
                    self.current_user_data['crypto_before'] = []
                self.current_user_data['crypto_before'].append(selected_crypto)
                self.current_user_data['achievements']['crypto_count'] = len(self.current_user_data['crypto_before'])

            self.SaveUserToFile()

        print(f"\n Покупка успешно совершена!")
        print(f" Куплено: {amount:.6f} {selected_crypto}")
        print(f" Цена покупки: ${price:,.4f} за 1 {selected_crypto}")
        print(f" Стоимость покупки: ${total_cost:.2f}")
        if self.current_user != 'admin':
            print(f" Комиссия суперадмина: ${commission:.4f}")
            print(f" Итого списано: ${total_cost_with_commission:.2f}")
        else:
            print(f" Итого списано: ${total_cost:.2f}")
        print(f" Остаток баланса: ${self.GetBalans():.2f}")
        print(f" Время покупки: {time.strftime('%H:%M:%S')}")

    def ShowCryptoBalance(self):
        self.update_kripta_from_api()

        if not self.current_user_data or 'crypto' not in self.current_user_data or not self.current_user_data['crypto']:
            print("У вас нет купленных криптовалют!")
            return

        print("\n" + "=" * 60)
        print("ВАШ КРИПТО-БАЛАНС")
        print("=" * 60)

        total_value = 0
        total_investment = 0
        balans = self.GetBalans()
        crypto_data = self.current_user_data.get('crypto', {})

        for crypto, crypto_info in crypto_data.items():
            amount = crypto_info['amount']
            buy_price = crypto_info.get('buy_price', 0)

            if crypto in self.kripta:
                current_price = self.kripta[crypto]
                current_value = amount * current_price
                investment_value = amount * buy_price
                profit_loss = current_value - investment_value
                profit_loss_percent = (profit_loss / investment_value * 100) if investment_value > 0 else 0

                total_value += current_value
                total_investment += investment_value

                print(f"{crypto}:")
                print(f"  Количество: {amount:.6f}")
                print(f"  Цена покупки: ${buy_price:.4f}")
                print(f"  Текущая цена: ${current_price:.4f}")
                print(f"  Инвестировано: ${investment_value:.2f}")
                print(f"  Текущая стоимость: ${current_value:.2f}")
                print(f"  Прибыль/убыток: ${profit_loss:+.2f} ({profit_loss_percent:+.2f}%)")
                print(f"  {'-' * 40}")

        total_profit = total_value - total_investment
        total_profit_percent = (total_profit / total_investment * 100) if total_investment > 0 else 0

        print("=" * 60)
        print(f"Общая инвестиция: ${total_investment:.2f}")
        print(f"Общая стоимость криптовалют: ${total_value:.2f}")
        print(f"Общая прибыль/убыток: ${total_profit:+.2f} ({total_profit_percent:+.2f}%)")
        print(f"Баланс в долларах: ${balans:.2f}")
        print(f"Общий капитал: ${total_value + balans:.2f}")
        print("=" * 60)

    def Achievement(self):
        if not self.current_user_data:
            print("Войдите в систему!")
            return

        if 'achievements' not in self.current_user_data:
            self.current_user_data['achievements'] = {
                'topup_count': 0,
                'crypto_count': 0,
                'trades': 0,
                'profit': 0.0,
                'days_active': 0
            }

        if 'last_login_date' not in self.current_user_data:
            self.current_user_data['last_login_date'] = time.strftime("%Y-%m-%d")

        today = time.strftime("%Y-%m-%d")
        if self.current_user_data['last_login_date'] != today:
            self.current_user_data['achievements']['days_active'] += 1
            self.current_user_data['last_login_date'] = today

        ach = self.current_user_data['achievements']

        print("\n" + "=" * 40)
        print("ВАШИ ДОСТИЖЕНИЯ")
        print("=" * 40)

        if ach['topup_count'] >= 5:
            print(" Пополнили баланс 5 раз")
            print("  Бонус: +100$")
        else:
            print(f"Пополнить баланс 5 раз: {ach['topup_count']}/5")

        if ach['crypto_count'] >= 3:
            print(" Купили 3+ разных крипты")
            print("  Бонус: +100$")
        else:
            print(f" Купить 3+ разных крипты: {ach['crypto_count']}/3")

        if ach['trades'] >= 10:
            print(" Сделали 10+ сделок")
            print("  Бонус: +200$")
        else:
            print(f" Сделать 10+ сделок: {ach['trades']}/10")

        current_balance = self.GetBalans()
        earned_profit = current_balance - 10000
        ach['profit'] = max(ach['profit'], earned_profit)

        if ach['profit'] >= 5000:
            print(" Заработали 5000$ прибыли")
            print("  Бонус: +500$")
        else:
            print(f" Заработать 5000$ прибыли: ${ach['profit']:.2f}/$5000")

        if ach['days_active'] >= 7:
            print("✓ Активны 7 дней подряд")
            print("  Бонус: +300$")
        else:
            print(f"Быть активным 7 дней: {ach['days_active']}/7")

        print("=" * 40)

        print("\nВАША СТАТИСТИКА:")
        print(f"  Всего пополнений: {ach['topup_count']}")
        print(f"  Разных криптовалют: {ach['crypto_count']}")
        print(f"  Всего сделок: {ach['trades']}")
        print(f"  Макс. прибыль: ${ach['profit']:.2f}")
        print(f"  Дней активности: {ach['days_active']}")
        print("=" * 40)

        self.SaveUserToFile()

    def TopUpBalance(self):
        try:
            amount = float(input("Введите сумму для пополнения ($): "))
            if amount <= 0:
                print("Сумма должна быть больше 0!")
                return
        except ValueError:
            print("Пожалуйста, введите число!")
            return


        if self.current_user != 'admin':
            commission = amount * 0.01
            amount_after_commission = amount - commission

            print(f"\nДетали пополнения:")
            print(f"Сумма пополнения: ${amount:.2f}")
            print(f"Комиссия суперадмина (1%): -${commission:.4f}")
            print(f"Будет зачислено: ${amount_after_commission:.2f}")

            confirm = input("Подтвердить пополнение? (да/нет): ")
            if confirm.lower() not in ['да', 'yes', 'y', 'д']:
                print("Пополнение отменено.")
                return

            if self.current_user_data:
                self.current_user_data['balans'] = self.current_user_data.get('balans', 10000) + amount_after_commission


                if self.reg_instance:
                    self.reg_instance.AddCommissionToSuperadmin(commission, "пополнение баланса")
        else:

            if self.current_user_data:
                self.current_user_data['balans'] = self.current_user_data.get('balans', 100000) + amount
            print("Суперадмин освобожден от комиссии")

        if self.current_user_data:
            if 'achievements' not in self.current_user_data:
                self.current_user_data['achievements'] = {'topup_count': 0, 'crypto_count': 0, 'trades': 0}
            self.current_user_data['achievements']['topup_count'] += 1

            self.SaveUserToFile()

        print(f"Баланс успешно пополнен!")
        print(f" Новый баланс: ${self.GetBalans():.2f}")

    def Leader_board(self):
        print("\n" + "=" * 60)
        print("ТАБЛИЦА ЛИДЕРОВ")
        print("=" * 60)

        lines = self.reg_instance.Read()

        if not lines:
            print("Нет пользователей")
            return

        leaders = []
        for line in lines:
            try:
                line = line.strip()
                username, data_str = line.split(': ', 1)
                user_data = json.loads(data_str)

                current_balance = user_data.get('balans', 10000.00)
                earned_profit = current_balance - 10000.00

                achievements_count = 0
                if 'achievements' in user_data:
                    ach = user_data['achievements']

                    if ach.get('topup_count', 0) >= 5:
                        achievements_count += 1
                    if ach.get('crypto_count', 0) >= 3:
                        achievements_count += 1
                    if ach.get('trades', 0) >= 10:
                        achievements_count += 1
                    if ach.get('profit', 0) >= 5000:
                        achievements_count += 1
                    if ach.get('days_active', 0) >= 7:
                        achievements_count += 1

                leaders.append({
                    'username': username,
                    'profit': earned_profit,
                    'achievements': achievements_count
                })

            except:
                continue

        if not leaders:
            print("Нет данных")
            return

        leaders.sort(key=lambda x: x['profit'], reverse=True)

        print(f"{'№':<3} {'ЛОГИН':<20} {'ПРИБЫЛЬ':<15} {'ДОСТИЖЕНИЯ':<12}")
        print("-" * 60)

        for i, leader in enumerate(leaders, 1):
            username = leader['username']
            profit = leader['profit']
            achievements = leader['achievements']

            if profit > 0:
                profit_str = f"+${profit:.2f}"
            elif profit < 0:
                profit_str = f"-${abs(profit):.2f}"
            else:
                profit_str = f"${profit:.2f}"

            print(f"{i:<3} {username:<20} {profit_str:<15} {achievements}/5")

        print("=" * 60)
        if leaders:
            top_user = leaders[0]
            print(f"\nСТАТИСТИКА:")
            print(f"  Всего пользователей: {len(leaders)}")
            print(f"  Лидер: {top_user['username']} (${top_user['profit']:.2f})")

            if self.current_user:
                for i, leader in enumerate(leaders):
                    if leader['username'] == self.current_user:
                        position = i + 1
                        print(f"  Ваша позиция: {position}")
                        print(f"  Ваша прибыль: ${leader['profit']:.2f}")
                        break

            print("=" * 60)

    def CoinRating(self):
        self.update_kripta_from_api()

        print("\n" + "=" * 40)
        print("ТОП РАСТУЩИХ МОНЕТ")
        print("=" * 40)

        try:
            url = "https://api.coingecko.com/api/v3/coins/markets"
            params = {
                'vs_currency': 'usd',
                'order': 'market_cap_desc',
                'per_page': 50,
                'page': 1,
                'sparkline': 'false'
            }

            response = requests.get(url, params=params)
            data = response.json()
            growing_coins = []
            for coin in data:
                change = coin.get('price_change_percentage_24h', 0)
                if change and change > 0:
                    growing_coins.append(coin)

            growing_coins.sort(key=lambda x: x.get('price_change_percentage_24h', 0), reverse=True)

            top_coins = growing_coins[:10]

            print("Топ растущих монет за 24 часа:")
            print("-" * 40)

            for i, coin in enumerate(top_coins, 1):
                name = coin.get('name', 'Unknown')
                symbol = coin.get('symbol', '').upper()
                price = coin.get('current_price', 0)
                change = coin.get('price_change_percentage_24h', 0)

                print(f"{i}. {name} ({symbol})")
                print(f"   Цена: ${price:,.4f}")
                print(f"   Рост: +{change:.2f}%")
                print("-" * 30)

            print(f"Всего монет в росте: {len(growing_coins)} из {len(data)}")
            print("=" * 40)

        except Exception as e:
            print(f"Ошибка: {e}")
            print("Используем локальные данные...")