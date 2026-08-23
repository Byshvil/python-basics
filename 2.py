def chech_shield(play):
    if "shield" not in play:
        play["warning"] = "No shield equipped."

    else:
        
        try:    
            if play["hp"] < 20:
                play["state"] = "critical_injury"
            else:
                play["state"] = "ready"           
        except KeyError:
            play["state"] = "data_error"
        return play

broken_player = {"shield": True, "warning": "No shield equipped", "state": "critical_injury"}
print(chech_shield(broken_player))