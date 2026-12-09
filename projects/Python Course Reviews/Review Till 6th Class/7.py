def Game(pl1, pl2):
    if pl1 == "sang" and pl2 == "gheychi":
        print("pl1 won")
    elif pl1 == "sang" and pl2 == "kaqaz":
        print("pl2 won")
    elif pl1 == "gheychi" and pl2 == "sang":
        print("pl2 won")
    elif pl1 == "gheychi" and pl2 == "kaqaz":
        print("pl1 won")
    elif pl1 == "kaqaz" and pl2 == "gheychi":
        print("pl2 won")
    elif pl1 == "kaqaz" and pl2 == "sang":
        print("pl1 won")
    elif pl1 == pl2:
        print(Equal)
    else:
        print("Play Again")
        
Game("sang", "gheychi")
Game("kaqaz", "sang")
