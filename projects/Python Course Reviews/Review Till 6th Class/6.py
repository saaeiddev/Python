def Game(pl1, pl2):
    if pl1 == "sang" and pl2 == "gheychi":
        return pl1
    elif pl1 == "sang" and pl2 == "kaqaz":
        return pl2
    elif pl1 == "kaqaz" and pl2 == "sang":
        return pl1
    elif pl1 == "kaqaz" and pl2 == "gheychi":
        return pl2
    elif pl1 == "gheychi" and pl2 == "kaqaz":
        return pl1
    elif pl1 == "gheychi" and pl2 == "sang":
        return pl2
    elif pl1 == pl2:
        print("Equal")
    else:
        print("Play Again")
        
