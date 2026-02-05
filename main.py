from kripta import Kripta
from RegistrationLogin import Reg
from Admin import Admin
API_KEY = "CG-jGaQCmThkWjAfAv4iidjKoVm"
admin = Admin()
reg = Reg()
krip = Kripta()
krip.SetRegInstance(reg)


def swcase(ch):
    if ch == 1:
        krip.PrintKripta()
    elif ch == 2:
        krip.Purchase()
    elif ch == 3:
        b = krip.GetBalans()
        print(f"\nВаш баланс в долларах: ${b:.2f}")
    elif ch == 4:
        krip.ShowCryptoBalance()
    elif ch == 5:
        krip.TopUpBalance()
    elif ch == 6:
        krip.update_kripta_from_api()
    elif ch == 7:
        krip.Sale()
    elif ch == 8:
        krip.Promo_Codes()
    elif ch == 9:
        krip.Leader_board()
    elif ch == 10:
        krip.CoinRating()
    elif ch == 11:
        krip.Roulette()
    elif ch == 0:
        print("Выход из системы...")
        return False
    else:
        print("Неверный ввод. Выберите от 1 до 12")

    return True


def admin_panel(current_admin):

    while True:
        print(f"""
        === Панель администратора ===
        Текущий админ: {current_admin}

        1 - Просмотр всех пользователей
        2 - Изменить баланс пользователя
        3 - Создать нового администратора
        4 - Просмотреть список администраторов
        5 - Удалить акк
        6 - Посмотреть баланс
        7 - Поиск пользователя
        0 - Выйти из панели администратора
        """)

        try:
            choice = int(input("Выберите действие (1-5): "))

            if choice == 1:
                admin.ReadKod()

            elif choice == 2:
                admin.ReadKod()
                username = input("Введите имя пользователя: ")
                try:
                    new_balance = float(input("Введите новый баланс: "))
                    reg.UpdateUserBalance(username, new_balance)
                except ValueError:
                    print("Ошибка: введите число для баланса")

            elif choice == 3:

                new_admin_name = input("Введите логин нового админа: ")
                new_admin_password = input("Введите пароль нового админа: ")
                reg.CreateAdmin(new_admin_name, new_admin_password, current_admin)

            elif choice == 4:

                admins = reg.ReadAdmins()
                if admins:
                    print("\n=== Список администраторов ===")
                    for admin_name, admin_data in admins.items():
                        is_super = "Суперадмин" if admin_data.get('is_superadmin', False) else "Админ"
                        created_by = admin_data.get('created_by', 'система')
                        print(f"{admin_name}: {is_super}, Создан: {created_by}")
                else:
                    print("Администраторы не найдены")

            elif choice == 5:
                username = input("Введите имя пользователя для удаления: ")
                admin.DellUser(username)

            elif choice == 6:
                reg.ShowSuperadminBalance()

            elif choice == 7:
                admin.UserSearch()


            elif choice == 0:
                print("Выход из панели администратора...")
                break
            else:
                print("Неверный ввод. Выберите от 1 до 5")

        except ValueError:
            print("Пожалуйста, введите число!")
        except KeyboardInterrupt:
            print("\nВыход из панели администратора...")
            break
def switch_case(argument):
    if argument == 1:
        name_input = input("Введите логин: ")
        password_input = input("Введите пароль: ")

        if reg.CheckUserExists(name_input):
            print(f"Пользователь с именем '{name_input}' уже существует!")
            return True

        validated_name, validated_password = reg.Create(name_input, password_input)

        if validated_name and validated_password:
            reg.SevePerson(validated_name, validated_password)

    elif argument == 2:
        reg.ChangePassword()

    elif argument == 3:
        print("\n--- Вход в систему ---")
        name = input("Введите логин: ")
        password = input("Введите пароль: ")
        success, user_data = reg.Vxod(name, password)

        if success:
            krip.current_user = name
            krip.current_user_data = user_data

            print(f"\nДобро пожаловать, {name}!")
            print(f"Ваш текущий баланс: ${krip.GetBalans():.2f}")

            if 'crypto' in user_data and user_data['crypto']:
                print("\nВаши криптоактивы:")
                for crypto, crypto_data in user_data['crypto'].items():
                    amount = crypto_data['amount']
                    buy_price = crypto_data.get('buy_price', 'неизвестно')
                    print(f"  - {crypto}: {amount:.6f} (куплено по ${buy_price:.4f})")

            while True:
                print("""
                   === Система Покупок ===
                   1 - Показ всех крипто монет
                   2 - Покупка крипто монет
                   3 - Показать баланс в долларах
                   4 - Показать баланс в крипте
                   5 - Пополнить баланс
                   6 - Обновить
                   7 - Продать 
                   8 - Промокоды
                   9 - Таблица лидеров
                   10 - Рейтинг монет
                   11 - Конкурс "Рулетка"
                   === 0 - Выйти ===
                   """)
                try:
                    ch = int(input("Выберите действие (1-12): "))
                    if not swcase(ch):
                        break
                except ValueError:
                    print("Пожалуйста, введите число!")
                except KeyboardInterrupt:
                    print("\nПрограмма завершена")
                    break

    elif argument == 5:
        print("\n--- Вход в систему администрирования ---")
        name = input("Введите логин администратора: ")
        password = input("Введите пароль администратора: ")

        success, admin_data = reg.AdminLogin(name, password)
        if success:
            admin_panel(name)
        else:
            print("Не удалось войти как администратор")

    elif argument == 4:
        print("Выход из программы...")
        return False
    else:
        print("Неверный ввод. Выберите от 1 до 5")

    return True


while True:
    print("""
    === Система регистрации и входа ===
    1 - Регистрация нового пользователя
    2 - Войти и изменить пароль
    3 - Вход в систему
    4 - Выйти
    5 - Панель администратора
    """)

    try:
        choice = int(input("Выберите действие (1-5): "))
        if not switch_case(choice):
            break
    except ValueError:
        print("Пожалуйста, введите число!")
    except KeyboardInterrupt:
        print("\nПрограмма завершена")
        break