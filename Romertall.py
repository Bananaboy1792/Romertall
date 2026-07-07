romertall = input("\nSkriv romertallet ditt her:").upper()



# I = 1
# V = 5
# X = 10
# L = 50
# C = 100
# D = 500
# M = 1000

romerdict = {"I" : 1,
             "V" : 5,
             "X" : 10,
             "L" : 50,
             "C" : 100,
             "D" : 500,
             "M" : 1000}

nummer = 0

skip_runde = 0

stopp_første_sjekk = len(romertall) - 1

for i in range(len(romertall)):
    try:    
        if skip_runde > 0:
            skip_runde -= 1
            continue
        elif stopp_første_sjekk > 0:
            if romerdict[romertall[i]] < romerdict[romertall[i+1]]:
                nummer += (romerdict[romertall[i+1]] - romerdict[romertall[i]])
                skip_runde = 1
        elif romertall[i] == "I":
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