print("Välkommen till Kvittokompis! Avsluta genom att skriva: quit")

belopp = []
def a_valid_value(number):
    try:
        if float(number):
            return True
    except ValueError:
        return False

tal = input("Skriv in ett belopp: ")

while tal != "quit":
    if a_valid_value(tal):
        belopp.append(float(tal))
    else:
        print("Du har angivet ett ogiltigt belopp")
    tal = input("Skriv in ett belopp: ")


#Antal personer #
antal = 1
while True:
    antal = input("Hur många är ni?")
    if antal.isdigit() and int(antal) !=0:
        antal = int(antal)
        break
    else:
        print("Ogiltig siffra, försök igen!")
#Dricks
#dricks = 10 #10%
nytt_belopp = 0
while True:
    dricks = input("Hur många procent dricks vill ni lägga på (skriv 3 för att ge 3 % i dricks.)")
    if a_valid_value(dricks) and float(dricks) > 0:
        nytt_belopp = sum(belopp)*(1+float(dricks)/100)
        break
    elif dricks.strip() == "":
        nytt_belopp = sum(belopp)*1.10

        break
    else:
        print("Ogiltig siffra, försök igen!")

# Kontrollerar om listan innehåller något belopp
if len(belopp) > 0:
    if antal < 2: #1 person
        print(f"Det blir {nytt_belopp} kr totalt. Välkommen åter! ")
    else: #Fler än 1 person
        print(f"Det blir {nytt_belopp} kr totalt, alltså {nytt_belopp/antal} kr per person. Välkommen åter! ")
else:
    print("Du har inte köpt något.")


