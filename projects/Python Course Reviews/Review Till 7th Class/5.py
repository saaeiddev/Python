def Game(p1, p2):
    if p1 == "s" and p2 == "g":
        print("p1 won")
    elif p1 == "s" and p2 == "k":
        print("p2 won")
    elif p1 == "g" and p2 == "s":
        print("p2 won")
    elif p1 == "g" and p2 == "k":
        print("p1 won")
    elif p1 == "k" and p2 == "g":
        print("p2 won")
    elif p1 == "k" and p2 == "s":
        print("p2 won")
    elif p1 == p2:
        print("Equal")
    else:
        print("Play Again")
        
Game("s", "g")
Game("k", "k")
Game("g", "k")