import random
import string

def generate_password(length):
    # Собираем все возможные символы в одну строку
    # string.ascii_letters = abc...xyzABC...XYZ
    # string.digits = 0123456789
    # string.punctuation = !@#$%^&*()_+...
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Создаем пароль: берем случайные символы из строки characters
    # length раз, и склеиваем их в одну строку (join)
    password = ''.join(random.choice(characters) for i in range(length))
    
    return password

print("--- Генератор надежных паролей ---")

while True:
    try:
        # Спрашиваем длину пароля
        length = int(input("\nВведите длину пароля (рекомендуется от 8 до 20 символов): "))
        
        # Проверяем, чтобы длина была адекватной
        if length < 4:
            print("Слишком короткий пароль! Введите число от 4 и больше.")
            continue
            
        # Генерируем пароль и выводим его
        my_password = generate_password(length)
        print(f"🔐 Ваш пароль: {my_password}")
        
    except ValueError:
        print("Ошибка! Введите целое число (цифрами).")
        
    # Спрашиваем, хочет ли пользователь продолжить
    again = input("\nСгенерировать еще один? (да/нет): ")
    if again.lower() != "да":
        print("Безопасность превыше всего! Пока!")
        break
