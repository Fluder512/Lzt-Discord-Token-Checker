import requests
import os
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_colored(text, color_code):
    print(f"\033[{color_code}m{text}\033[0m")

def check_token(token):
    headers = {
        'Authorization': token,
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }

    try:
        user_info = requests.get('https://discord.com/api/v9/users/@me', headers=headers)
        if user_info.status_code != 200:
            return {'valid': False}

        user_data = user_info.json()
        user_id = user_data['id']

        billing_info = requests.get('https://discord.com/api/v9/users/@me/billing/subscriptions', headers=headers)
        has_nitro = len(billing_info.json()) > 0

        friends_resp = requests.get('https://discord.com/api/v9/users/@me/relationships', headers=headers)
        friends_count = len(friends_resp.json())

        guilds_resp = requests.get('https://discord.com/api/v9/users/@me/guilds', headers=headers)
        guilds = guilds_resp.json()
        owned_guilds_count = 0
        for guild in guilds:
            if 'owner' in guild and guild['owner']:
                owned_guilds_count += 1

        return {
            'valid': True,
            'username': user_data.get('username'),
            'email': user_data.get('email', 'None'),
            'phone': user_data.get('phone', 'None'),
            'nitro': 'Yes' if has_nitro else 'No',
            'friends': friends_count,
            'owned_guilds': owned_guilds_count,
            'token': token
        }
    except Exception:
        return {'valid': False}
# by @libexploit
def check_tokens_from_file():
    file_path = input("Введите путь к файлу с токенами (.txt): ").strip()

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            tokens = [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        print_colored("Файл не найден!", "31")
        input("Нажмите Enter для возврата в меню...")
        return
    except Exception as e:
        print_colored(f"Ошибка при чтении файла: {e}", "31")
        input("Нажмите Enter для возврата в меню...")
        return

    total_tokens = len(tokens)
    if total_tokens == 0:
        print_colored("Файл пустой!", "31")
        input("Нажмите Enter для возврата в меню...")
        return

    valid_count = 0
    nitro_count = 0
    invalid_count = 0

    valid_tokens = []
    nitro_tokens = []

    print_colored(f"\nПроверка {total_tokens} токенов из файла...", "33")

    for i, token in enumerate(tokens, 1):
        info = check_token(token)

        if info['valid']:
            valid_count += 1
            valid_tokens.append(token)
            if info['nitro'] == 'Yes':
                nitro_count += 1
                nitro_tokens.append(token)
                print_colored(
                    f"✅ [{i}/{total_tokens}] VALID | {info['username']} | Nitro: {info['nitro']} | "
                    f"Friends: {info['friends']} | Guilds Owned: {info['owned_guilds']} | "
                    f"Email: {info['email']} | Phone: {info['phone']}", "35")
            else:
                print_colored(
                    f"✅ [{i}/{total_tokens}] VALID | {info['username']} | Nitro: {info['nitro']} | "
                    f"Friends: {info['friends']} | Guilds Owned: {info['owned_guilds']} | "
                    f"Email: {info['email']} | Phone: {info['phone']}", "32")
        else:
            invalid_count += 1
            print_colored(f"❌ [{i}/{total_tokens}] INVALID", "31")

    print_colored(f"\n📊 Результаты:", "33")
    print_colored(f"Всего: {total_tokens}", "33")
    print_colored(f"Валидных: {valid_count}", "32")
    print_colored(f"С Nitro: {nitro_count}", "35")
    print_colored(f"Невалидных: {invalid_count}", "31")

    if valid_tokens:
        print_colored(f"\n📋 Валидные токены ({len(valid_tokens)}):", "32")
        for token in valid_tokens:
            print_colored(token, "32")

    if nitro_tokens:
        print_colored(f"\n🎁 Токены с Nitro ({len(nitro_tokens)}):", "35")
        for token in nitro_tokens:
            print_colored(token, "35")

    input("\nНажмите Enter для возврата в меню...")

def main():
    while True:
        clear_screen()
        print_colored("╔══════════════════════════════════╗", "36")
        print_colored("║   LolzTeam-Discord-Token-Check   ║", "36")
        print_colored("╚══════════════════════════════════╝", "36")
        print_colored("\n1. Check Tokens", "33")
        print_colored("2. Exit", "33")

        choice = input("\nВыберите опцию (1-2): ").strip()

        if choice == '1':
            check_tokens_from_file()
        elif choice == '2':
            print_colored("Выход из программы...", "33")
            break
        else:
            print_colored("Неверный выбор! Попробуйте снова.", "31")
            time.sleep(2)

if __name__ == "__main__":
    main()