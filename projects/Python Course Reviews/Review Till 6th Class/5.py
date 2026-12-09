pl1 = str(input("pl1 : Enter : sang or kaqaz or gheychi"))
pl2 = str(input("pl2 :Enter : sang or kaqaz or gheychi"))

if pl1 == "sang" and pl2 == "gheychi":
    print("pl1 won")
elif pl1 == "gheychi" and pl2 == "sang":
    print("pl2 won")
elif pl1 == "kaqaz" and pl2 == "sang":
    print("pl1 won")
elif pl1 == "sang" and pl2 == "kaqaz":
    print("pl2 won")
elif pl1 == "gheychi" and pl2 == "kaqaz":
    print("pl1 won")
elif pl1 == "kaqaz" and pl2 == "gheychi":
    print("pl2 won")
elif pl1 == "sang" and pl2 == "sang":
    print("Equal")
elif pl1 == "kaqaz" and pl2 == "kaqaz":
    print("Equal")
elif pl1 == "gheychi" and pl2 == "gheychi":
    print("Equal")
else:
    print("Play Again")