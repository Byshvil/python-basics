import json
with open('stats.json', 'r', encoding='utf-8') as pan:
    my_data = json.load(pan)

print("Сегодня ты выжил свой максимум он равен:", my_data['max_reps'], "раз.")