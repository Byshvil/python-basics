engine_temperatures = [90, 115, 85, 130, 75, 105]

for engine_temperatur in engine_temperatures:
    print(engine_temperatur)

    if engine_temperatur > 100:
        print(f"Критическая перегрузка: {engine_temperatur}! Запуск протокола охдажения")

    else:
        print(f"Двигатель в норме. Температура: {engine_temperatur}")