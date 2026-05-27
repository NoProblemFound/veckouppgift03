#To-DO list

val = 1
to_do =[]
done =[]

while val != 0:
    print("1. Se innehållet i din lista")
    print("2. Lägga till nya punkter i din lista ")
    print("3. Markera som är klar ")
    print("4. Lista alla saker som är klara.")
    print("5. Flytta tillbaka färdiga saker till ToDo-listan")
    print("0. För att avsluta programmet.\n")
    while True:
        try:
            user_input = int(input("Välj ett alternativ. Skriv in en siffa mellan 0 till 5: "))
            if (user_input >= 0 and user_input <= 5):
                val = user_input
                break
            else:
                print("Du måste skiva in ett nummer mellan 0 till 5")
        except ValueError:
            print("Ogiltig inmatning, försök igen!")

    if val == 1: #Skriver ut listan, i sak per rad.
        if len(to_do) == 0:
            print("Din lista är tom.\n")
        else:
            print("\nIndex \tKomma ihåg")
            for i in range (len(to_do)):
                print(str(i) + "\t\t" + to_do[i])
            print("")

    elif val == 2: #lägga till en ny sak i listan
        print("Skriv in en ny sak du måste komma ihåg att göra: ")
        ny_sak = input()
        to_do.append(ny_sak)
        print(f"Ok, lade till {ny_sak} i listan")

    elif val == 3:
        print("Vilken sak är du klar med och kan ta bort från listan? ")

        #Kontrollera om listan är tom.
        if len(to_do) == 0:
            print("Din lista är tom - det finns inget att ta bort.\n")
        else:
            print("\nIndex \tKomma ihåg")
            for i in range (len(to_do)):
                print(str(i) + "\t" + to_do[i])
            print("")

            #Kontrollera input har en gilltig indexering.
            try:
                user_input = int(input("Ange index i listan: "))
                if (user_input >= 0 and user_input < len(to_do)):
                    element = to_do.pop(user_input)  # Ta bort element från listan to_do
                    done.append(element) #och lägger till elementet i en annan lista
                    print(done)
                else:
                    print("Ogiltig index, försök igen.\n")
            except ValueError:
                print("Ogiltig inmatning, försök igen.\n")

    elif val == 4:
        if len(done) == 0:
            print("Du har inget i din färdig-listan.\n")
        else:
            print("\nIndex \tKlara")
            for i in range (len(done)):
                print(str(i) + "\t\t" + done[i])
            print("")

    elif val == 5:
        print("Vad vill du lägga tillbaka till ToDo listan? ")
        if len(done) == 0:
            print("Du har inget i listan.\n")
        else:
            print("\nIndex \tKlara")
            for i in range (len(done)):
                print(str(i) + "\t\t" + done[i])
            print("")
            try:
                user_input = int(input("Ange index i listan: "))
                if (user_input >= 0 and user_input < len(done)):
                    element = done.pop(user_input)
                    to_do.append(element)
                else:
                    print("Ogiltig index, försök igen.\n")
            except ValueError:
                print("Ogiltig inmatning, försök igen.\n")

