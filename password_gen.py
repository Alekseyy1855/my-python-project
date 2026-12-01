import random
import string
import subprocess

def generate_password(length):
    # Собираем все возможные символы в одну строку
    characters = string.ascii_letters + string.digits + string.punctuation
    # Создаем пароль
    password = ''.join(random.choice(characters) for i in range(length))
    return password

def copy_to_clipboard(text):
    try:
        subprocess.run(["termux-clipboard-set", text], check=True)
        return True
    except Exception:
        return False

print("--- Генератор надежных паролей ---")

while True:
    try:
        # Спрашиваем длину пароля
        length = int(input("\nВведите длину пароля (рекомендуется от 8 до 20 символов): "))
        
        # Проверяем длину
        if length < 4:
            print("Слишком короткий пароль! Введите число от 4 и больше.")
            continue
            
        # Генерируем пароль и выводим его
        my_password = generate_password(length)
        print(f"🔐 Ваш пароль: {my_password}")
        
        # Пытаемся скопировать
        if copy_to_clipboard(my_password):
            print("✅ Пароль успешно скопирован в буфер обмена Android!")
        else:
            print("⚠️ Не удалось скопировать. Выделите пароль вручную.")
            
    except ValueError:
        print("Ошибка! Введите целое число (цифрами).")
        
    # Спрашиваем про продолжение
    again = input("\nСгенерировать еще один? (да/нет): ")
    if again.lower() != "да":
        print("Безопасность превыше всего! Пока!")
        break
