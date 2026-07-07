def length_check(password):
    return len(password) >= 8

def has_digit(password):
    has_digit = False
    for symbol in password:
        if symbol.isdigit():
            has_digit = True
            break
    return has_digit

def has_uppercase(password):
    has_upper = False
    for symbol in password:
        if symbol.isupper():
            has_upper = True
            break
    return has_upper

def has_lowercase(password):
    has_lower = False
    for symbol in password:
        if symbol.islower():
            has_lower = True
            break
    return has_lower

def has_special_char(password):
    special_chars = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
    has_special = False
    for symbol in password:
        if symbol in special_chars:
            has_special = True
            break
    return has_special




password = input("Введите пароль: ")
score = 0
if length_check(password):
    print("✅ Длина подходит")
    score += 1
else:
    print("❌ Пароль слишком короткий")

if has_digit(password):
    print("✅ Есть цифра")
    score += 1
else:
    print("❌ Нет цифры")

if has_uppercase(password):
    print("✅ Есть заглавная буква")
    score += 1
else:
    print("❌ Нет заглавной буквы")

if has_lowercase(password):
    print("✅ Есть строчная буква")
    score += 1
else:
    print("❌ Нет строчной буквы")

if has_special_char(password):
    print("✅ Есть специальный символ")
    score += 1
else:
    print("❌ Нет специального символа")

print(f'Общий рейтинг пароля:{score}/5')
print("Рекомендации по улучшению пароля:")
if not length_check(password):
    print("- Сделайте пароль длиннее (не менее 8 символов)")
if not has_digit(password):
    print("- Добавьте хотя бы одну цифру")
if not has_uppercase(password):
    print("- Добавьте хотя бы одну заглавную букву")
if not has_lowercase(password):
    print("- Добавьте хотя бы одну строчную букву")
if not has_special_char(password):
    print("- Добавьте хотя бы один специальный символ (!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~)")
