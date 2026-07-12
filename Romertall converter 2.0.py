while True:
    try:
        valg = int(input("\nSkriv hvilken vei du vil konvertere:\n\n"
        "1 = Romertall → vanlig tall\n2 = Vanlig tall → Romertall\n\n"))
        if valg == 1 or valg == 2:
            break
        elif valg < 1 or valg > 2:
            raise ValueError
        
    except ValueError:
        print("Hva faen er det der, prøv på nytt\n")

# I = 1
# V = 5
# X = 10
# L = 50
# C = 100
# D = 500
# M = 1000

romerdict = {   
    "I" : 1,
    "V" : 5,
    "X" : 10,
    "L" : 50,
    "C" : 100,
    "D" : 500,
    "M" : 1000
}                


# talldict = {
#     1 : "I",
#     5 : "V",
#     10 : "X",
#     50 : "L",
#     100 : "C",
#     500 : "D",
#     1000 : "M",

# }

# Romertall → Vanlig tall
if valg == 1:
    
    romertall = input("\nSkriv romertallet ditt her: ").upper()
    
    nummer = 0
    skip_runde = 0
    
    # Begynner en nedtelling for når den skal slutte å sjekke om tallet etter er
    # større. Dette skjer når den er ved slutten av tallet
    # slik at den ikke gir en "IndexError"
    stopp_første_sjekk = len(romertall) - 1
    for i in range(len(romertall)):
        try:    
            if skip_runde > 0: #Sjekker om den skal hoppe over en runde
                skip_runde -= 1
                stopp_første_sjekk -= 2 # Teller ned variabelen som om riktig
                                        # mengde runder har passert
                continue                
            elif stopp_første_sjekk > 0:
    
                # Hvis romertallet rett etter er større enn det nåværende:
                # Nåværende - tall rett etter
                if romerdict[romertall[i]] < romerdict[romertall[i+1]]:
                    nummer += (romerdict[romertall[i+1]] - romerdict[romertall[i]])
                    skip_runde = 1 # Gjør klar variabelen som hopper over en runde
                                   # pga to tall blir brukt på en runde, så en runde
                                   # over det tallet trengs ikke
                    continue
            
            # Sjekker om det nåværende romertallet vi undersøker er lik
            # de kjente romertallene, deretter legger den verdien til i en teller
            if romertall[i] == "I":
                nummer += romerdict[romertall[i]]
            if romertall[i] == "V":
                nummer += romerdict[romertall[i]]
            if romertall[i] == "X":
                nummer += romerdict[romertall[i]]
            if romertall[i] == "L":
                nummer += romerdict[romertall[i]]
            if romertall[i] == "C":
                nummer += romerdict[romertall[i]]
            if romertall[i] == "D":
                nummer += romerdict[romertall[i]]
            if romertall[i] == "M":
                nummer += romerdict[romertall[i]]
            stopp_første_sjekk -= 1
            
        except IndexError:
            pass
        except KeyError:
            pass

    print(F"\nRomertall {romertall} har verdien: {nummer}\n")


# Vanlig tall → Romertall
elif valg == 2:
        
        romertall = ""

        while True:
            try:
                vanlig_tall = int(input("\nSkriv ditt vanlige tall: "))

                orginaltall = vanlig_tall
            except ValueError:
                 print("Hva faen er det der, prøv på nytt")
            else:
                 break
        
        while True:
            try:
                # Finner det høyeste tallet den kan trekke i fra nummeret uten 
                # at det går under 0, så legger den til det tilsvarende romertallet 
                
                if vanlig_tall - 1000 >= 0:
                        vanlig_tall -= 1000
                        romertall += "M"

                elif vanlig_tall - 900 >= 0:
                        vanlig_tall -= 900
                        romertall += "CM"

                elif vanlig_tall - 500 >= 0:
                        vanlig_tall -= 500
                        romertall += "D"

                elif vanlig_tall - 400 >= 0:
                        vanlig_tall -= 400
                        romertall += "CD"

                elif vanlig_tall - 100 >= 0:
                        vanlig_tall -= 100
                        romertall += "C"

                elif vanlig_tall - 90 >= 0:
                        vanlig_tall -= 90
                        romertall += "XC"

                elif vanlig_tall - 50 >= 0:
                        vanlig_tall -= 50
                        romertall += "L"

                elif vanlig_tall - 40 >= 0:
                        vanlig_tall -= 40
                        romertall += "XL"

                elif vanlig_tall - 10 >= 0:
                        vanlig_tall -= 10
                        romertall += "X"
                    
                elif vanlig_tall - 9 >= 0:
                        vanlig_tall -= 9
                        romertall += "IX"

                elif vanlig_tall - 5 >= 0:
                        vanlig_tall -= 5
                        romertall += "V"

                elif vanlig_tall - 4 >= 0:
                        vanlig_tall -= 4
                        romertall += "IV"

                elif vanlig_tall - 1 >= 0:
                        vanlig_tall -= 1
                        romertall += "I"
                    
                else:
                    break
                        ## Kanskje bedre måte å gjøre det enn å bare legge inn 
                        ## alle tilfellene manuelt:

                        # if romertall.count("I") == 4:
                        #     index = romertall.index("I")
                        #     romertall = romertall.replace("I","")
                        #     romertall = romertall[:index] + "IV" + romertall[index:]

            except ValueError:
                print("\nHva faen er det der, prøv på nytt\n")
            


        print(f"\nVanlig tall: {orginaltall}  Romertall: {romertall}\n")




#TODO
