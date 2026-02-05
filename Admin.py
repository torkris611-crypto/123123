import json
class Admin:
    def Read(self):

        try:
            with open('output.txt', 'r', encoding='utf-8') as file:
                content = file.readlines()
                return content
        except FileNotFoundError:
            print("Файл не найден. Сначала создайте аккаунт.")
            return []

    def Dellfa(self):
        print("Внимание только для админов!!")
        pas = input("Введите пароль админа: ")
        if pas != "" and pas == "Step93":
            print("Ты уверен??")
            pa = input("Введите да или нет: ")
            if pa.lower() in ["да", "yes", "y"]:

                from RegistrationLogin import Reg
                reg = Reg()
                reg.DeleteFile()
            else:
                print("Ты молодец")
        else:
            print("Ты не админ!!")

    def UserSearch(self):
        nameuser = input("Введите логин для поиска: ").strip()

        if not nameuser:
            print("Вы не ввели логин!")
            return
        users = self.GetAllUsers()

        if not users:
            print("В системе нет пользователей")
            return

        found_users = {}
        for username, user_data in users.items():
            if nameuser.lower() in username.lower():
                found_users[username] = user_data

        if not found_users:
            print(f"Пользователь с логином '{nameuser}' не найден")
            return

        print(f"\n{'=' * 60}")
        print(f"НАЙДЕНО ПОЛЬЗОВАТЕЛЕЙ: {len(found_users)}")
        print(f"{'=' * 60}")

        for i, (username, user_data) in enumerate(found_users.items(), 1):
            balance = user_data.get('balans', 0)
            crypto_count = len(user_data.get('crypto', {}))
            achievements = user_data.get('achievements', {})
            trades = achievements.get('trades', 0)

            print(f"\n{i}. Логин: {username}")
            print(f"   Баланс: ${balance:.2f}")
            print(f"   Криптоактивов: {crypto_count}")
            print(f"   Сделок: {trades}")
            print(f"   {'=' * 40}")



    def DellUser(self, username=None):

        print("\n=== УДАЛЕНИЕ ПОЛЬЗОВАТЕЛЯ ===")

        if username is None:
            username = input("Введите имя пользователя для удаления: ")

        if not username:
            print("Имя пользователя не может быть пустым!")
            return False


        users = self.GetAllUsers()

        if username not in users:
            print(f"Пользователь '{username}' не найден!")
            return False


        print(f"\nВы собираетесь удалить пользователя: {username}")
        print(f"Баланс: ${users[username].get('balans', 0):.2f}")
        print(f"Криптоактивов: {len(users[username].get('crypto', {}))}")

        confirm = input("\nВы уверены? (да/нет): ")
        if confirm.lower() not in ["да", "yes", "y", "д", "yes"]:
            print("Удаление отменено")
            return False


        del users[username]

        if self.SaveAllUsers(users):
            print(f"\n✓ Пользователь '{username}' успешно удален!")
            return True
        else:
            print(f"\n✗ Ошибка при удалении пользователя '{username}'")
            return False


    def ReadKod(self):

        lines = self.Read()
        if lines:
            print("\nВсе пользователи в системе:")
            print("=" * 40)
            users = {}
            for i, line in enumerate(lines, 1):
                try:
                    line = line.strip()
                    name, data = line.split(': ', 1)
                    user_data = json.loads(data)
                    users[name] = user_data

                    print(f"Пользователь #{i}:")
                    print(f"  Имя: {name}")
                    print(f"  Баланс: ${user_data['balans']:.2f}")

                    if user_data['crypto']:
                        print("  Криптовалюта:")
                        for crypto, crypto_data in user_data['crypto'].items():
                            amount = crypto_data['amount']
                            buy_price = crypto_data.get('buy_price', 'неизвестно')
                            buy_time = crypto_data.get('buy_time', 'неизвестно')
                            print(f"    - {crypto}: {amount:.6f}")
                            print(f"      Куплено по: ${buy_price:.4f}")
                            print(f"      Время покупки: {buy_time}")
                    else:
                        print("  Криптовалюта: нет")
                    print("-" * 20)
                except Exception as e:
                    print(f"Ошибка при чтении строки {i}: {e}")
            return users
        return {}

    def GetAllUsers(self):

        lines = self.Read()
        users = {}
        if lines:
            for line in lines:
                try:
                    line = line.strip()
                    name, data = line.split(': ', 1)
                    users[name] = json.loads(data)
                except Exception as e:
                    print(f"Ошибка при чтении пользователя: {e}")
                    continue
        return users


    def SaveAllUsers(self, users):
        try:
            with open('output.txt', 'w', encoding='utf-8') as file:
                for name, data in users.items():
                    file.write(f"{name}: {json.dumps(data)}\n")

            return True
        except Exception as e:
            print(f"Ошибка при сохранении пользователей: {e}")
            return False



