

def check_drone(drone_data):

    try:

        if drone_data["battary"] < 15:
            drone_data["action"] = "return_to_base"
            
        
        else:
            drone_data["action"] = "continue_flight"

    except KeyError:
        drone_data["error"] = "sensor_offline"

    return drone_data

uav_1 = {"id": "Alpha-7", "speed": 40}

print(check_drone(uav_1))
анимаем раьотника чек дрон вдыем ему коробку куда он все будет складватиь и аписывать
    предупреждаем его что давльше будет слодно и чтоб он не збежал диктуем ему четкие правила действий

     если то то и тото записываем то на коробочке
     если то то то записываем другое 
     а если ошибка то пустьне пугваетиься а наклеит на колробку что сенсор офлайн не прислал данные отвалился
 дальше пожешь не читаь код
 словарь
 огласи в громофон это