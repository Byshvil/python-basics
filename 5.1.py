import json
with open('ship_sensors.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
    print("Запас топлива на борту:", data['fuel_level'], "%")