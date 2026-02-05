import os
import json
import hashlib

API_KEY = "CG-jGaQCmThkWjAfAv4iidjKoVm"


class Reg:
    count = 0
    ADMIN_FILE = 'admins.txt'
    SUPERADMIN_USERNAME = 'admin'
    COMMISSION_RATE = 0.01

    def __init__(self):
        from Admin import Admin
        self.admin = Admin()

        if not os.path.exists(self.ADMIN_FILE):
            with open(self.ADMIN_FILE, 'w', encoding='utf-8') as f:
                default_admin = {
                    'admin': {
                        'password_hash': self._hash_password('admin123'),
                        'is_superadmin': True,
                        'total_commission': 0.0
                    }
                }
                f.write(json.dumps(default_admin, ensure_ascii=False, indent=2))


        self._create_superadmin_account()

    def _create_superadmin_account(self):

        if not self.CheckUserExists(self.SUPERADMIN_USERNAME):

            superadmin_data = {
                'password': 'admin123'.encode('utf-8').hex(),
                'balans': 10.00,
                'crypto': {},
                'achievements': {'topup_count': 0, 'crypto_count': 0, 'trades': 0},
                'is_superadmin_account': True,
                'commission_earned': 0.0
            }

            with open('output.txt', 'a', encoding='utf-8') as file:
                file.write(f"{self.SUPERADMIN_USERNAME}: {json.dumps(superadmin_data)}\n")

            print(f"Создан аккаунт суперадмина '{self.SUPERADMIN_USERNAME}'")

    def _hash_password(self, password):
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    def _verify_password(self, password, password_hash):
        return self._hash_password(password) == password_hash

    def DeleteFile(self):
        try:
            if os.path.exists('output.txt'):
                os.remove('output.txt')
                print("Файл 'output.txt' успешно удален")
                return True
            else:
                print("Файл 'output.txt' не найден")
                return False
        except Exception as e:
            print(f"Ошибка при удалении файла: {e}")
            return False

    def Read(self):
        return self.admin.Read()

    def ReadAdmins(self):
        try:
            with open(self.ADMIN_FILE, 'r', encoding='utf-8') as file:
                content = json.load(file)
                return content
        except (FileNotFoundError, json.JSONDecodeError):
            return {}

    def SaveAdmins(self, admins):
        with open(self.ADMIN_FILE, 'w', encoding='utf-8') as file:
            json.dump(admins, file, ensure_ascii=False, indent=2)

    def Create(self, name, password):
        if name == "" or password == "":
            print("Введите логин и пароль")
            return None, None

        if len(password) < 6:
            print("Пароль должен содержать не менее 6 символов")
            return None, None

        print("Успешно создан аккаунт для:", name)
        print("Мы начислили вам бонус за регистрацию\nВаш баланс: 10000$")

        return name, password

    def CreateAdmin(self, name, password, current_admin_name=None):
        admins = self.ReadAdmins()

        if current_admin_name:
            if current_admin_name not in admins:
                print("Ошибка: вы не являетесь администратором!")
                return False
            if not admins[current_admin_name].get('is_superadmin', False):
                print("Ошибка: у вас нет прав для создания администраторов!")
                return False

        if name in admins:
            print(f"Администратор с именем '{name}' уже существует!")
            return False

        if len(password) < 8:
            print("Пароль админа должен содержать не менее 8 символов")
            return False

        admins[name] = {
            'password_hash': self._hash_password(password),
            'is_superadmin': False,
            'created_by': current_admin_name if current_admin_name else 'system'

        }

        self.SaveAdmins(admins)
        print(f"Администратор '{name}' успешно создан!")
        return True

    def AdminLogin(self, name, password):
        admins = self.ReadAdmins()

        if name not in admins:
            print("Администратор не найден!")
            return False, None

        admin_data = admins[name]

        if self._verify_password(password, admin_data['password_hash']):
            print(f"Вход выполнен успешно как администратор!")
            return True, admin_data
        else:
            print("Неверный пароль!")
            return False, None

    def AddCommissionToSuperadmin(self, amount, transaction_type="сделка"):

        try:

            if amount <= 0:
                return False


            superadmin_data = self.LoadUserData(self.SUPERADMIN_USERNAME)

            if not superadmin_data:
                print("Ошибка: аккаунт суперадмина не найден!")
                return False


            current_balance = superadmin_data.get('balans', 100000.00)
            superadmin_data['balans'] = current_balance + amount


            current_commission = superadmin_data.get('commission_earned', 0.0)
            superadmin_data['commission_earned'] = current_commission + amount


            self.SaveUserData(self.SUPERADMIN_USERNAME, superadmin_data)


            admins = self.ReadAdmins()
            if self.SUPERADMIN_USERNAME in admins:
                current_total = admins[self.SUPERADMIN_USERNAME].get('total_commission', 0.0)
                admins[self.SUPERADMIN_USERNAME]['total_commission'] = current_total + amount
                self.SaveAdmins(admins)


            return True

        except Exception as e:
            print(f"Ошибка при зачислении комиссии: {e}")
            return False

    def GetSuperadminCommissionInfo(self):

        try:

            admins = self.ReadAdmins()
            admin_info = admins.get(self.SUPERADMIN_USERNAME, {})


            user_data = self.LoadUserData(self.SUPERADMIN_USERNAME)

            return {
                'commission_rate': self.COMMISSION_RATE * 100,
                'total_commission_admin_file': admin_info.get('total_commission', 0.0),
                'commission_earned_user_account': user_data.get('commission_earned', 0.0) if user_data else 0.0,
                'current_balance': user_data.get('balans', 100000.00) if user_data else 100000.00
            }
        except Exception as e:
            print(f"Ошибка получения информации о комиссиях: {e}")
            return None

    def SevePerson(self, name, password):
        password_hex = password.encode('utf-8').hex()

        user_data = {
            'password': password_hex,
            'balans': 10000.00,
            'crypto': {},
            'achievements': {'topup_count': 0, 'crypto_count': 0, 'trades': 0}
        }

        data_str = json.dumps(user_data)

        with open('output.txt', 'a', encoding='utf-8') as file:
            file.write(f"{name}: {data_str}\n")

        print(f"Пользователь '{name}' сохранен в системе")

    def Vxod(self, name, password):
        lines = self.Read()
        if lines:
            for line in lines:
                try:
                    line = line.strip()
                    enname, data = line.split(': ', 1)

                    if enname == name:
                        self.count += 1

                        if self.count > 3:
                            print("Превышено количество попыток входа!")
                            return False, None

                        user_data = json.loads(data)
                        hex_password = user_data['password']

                        password_bytes = bytes.fromhex(hex_password)
                        decrypted_password = password_bytes.decode('utf-8')

                        if password == decrypted_password:
                            print("Вход выполнен успешно!")
                            self.count = 0
                            return True, user_data
                except Exception:
                    continue

            print(f"Неверный логин или пароль. Попытка {self.count} из 3")
            return False, None
        print("Нет зарегистрированных пользователей")
        return False, None

    def CheckUserExists(self, name):
        lines = self.Read()
        if lines:
            for line in lines:
                try:
                    line = line.strip()
                    enname, _ = line.split(': ', 1)
                    if name == enname:
                        return True
                except:
                    continue
        return False

    def ChangePassword(self):
        print("\n--- Вход в систему ---")
        name = input("Введите логин: ")
        password = input("Введите пароль: ")

        success, user_data = self.Vxod(name, password)
        if success:
            print("\n--- Изменение пароля ---")
            new_password = input("Введите новый пароль: ")

            if len(new_password) < 6:
                print("Пароль должен содержать не менее 6 символов")
                return

            lines = self.Read()
            if lines:
                with open('output.txt', 'w', encoding='utf-8') as file:
                    for line in lines:
                        line = line.strip()
                        try:
                            enname, data = line.split(': ', 1)
                            if enname == name:
                                user_data = json.loads(data)
                                user_data['password'] = new_password.encode('utf-8').hex()
                                file.write(f"{enname}: {json.dumps(user_data)}\n")
                            else:
                                file.write(f"{line}\n")
                        except:
                            file.write(f"{line}\n")

                print(f"Пароль для пользователя '{name}' успешно изменен!")
        else:
            print("Не удалось войти в систему")

    def SaveUserData(self, name, user_data):
        users = self.admin.GetAllUsers()
        if name in users:
            users[name] = user_data
            return self.admin.SaveAllUsers(users)
        return False

    def LoadUserData(self, name):
        users = self.admin.GetAllUsers()
        return users.get(name)

    def ShowSuperadminBalance(self):
        try:
            superadmin_data = self.LoadUserData('admin')

            if not superadmin_data:
                print("Аккаунт суперадмина не найден!")
                return

            balance = superadmin_data.get('balans', 100000.00)

            print("\n" + "=" * 40)
            print("БАЛАНС СУПЕРАДМИНА")
            print("=" * 40)
            print(f"Логин: admin")
            print(f"Баланс: ${balance:.2f}")
            print("=" * 40)

        except Exception as e:
            print(f"Ошибка: {e}")

    def GetAllUsers(self):
        return self.admin.GetAllUsers()

    def UpdateUserBalance(self, username, new_balance):
        users = self.admin.GetAllUsers()
        if username in users:
            users[username]['balans'] = new_balance
            if self.admin.SaveAllUsers(users):
                print(f"Баланс пользователя '{username}' обновлен до ${new_balance:.2f}")
                return True
            else:
                print("Ошибка при сохранении данных")
                return False
        else:
            print(f"Пользователь '{username}' не найден!")
            return False