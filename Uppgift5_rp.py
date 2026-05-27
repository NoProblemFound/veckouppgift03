import random

secret = random.randint(1, 100)
print(f"Det hemliga talet: {secret}")
print("Välkommen till gissa talet! Jag tänker på ett tal mellan 1 och 100. Kan du gissa vilket det är?")
counter = 0
min_gissning = 0
while True:
    counter +=1
    while True:
        x = input("Gissa: ")
        if x.isdigit():
            min_gissning = int(x)
            break
        else:
            print("Ogiltig siffra, försök igen!")
    if min_gissning - secret == 0:
        print(f"Det är rätt. Du gjordet det på {counter} gissningar")
        break

    if abs(min_gissning - secret) < 5:
        print("Nu börjar det brännas!")
    elif min_gissning > secret:
        print("Nej, det är för högt.")
    else:
        print("Nej, det är för lågt.")



