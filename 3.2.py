import json
import csv


with open('3.1.1.settings.json', 'r', encoding='utf-8') as json_file:
    seting = json.load (json_file)

with open('users.csv', 'r', encoding='utf-8') as csv_file:
    with open('summary.txt', ('w'), encoding='utf-8') as txt_file:

        reader = csv.DictReader(csv_file)

        for row in reader:
            user_id = row['id']
            username = row['username']

            current_settings = seting.get(user_id)

            if current_settings and current_settings.get('is_active') == True:

                line = f"[АКТИВЕН] Пользователь: {username}\n"
                txt_file.write(line)

print("Работа звершина! Проверь файл summary.txt в своей папке.")