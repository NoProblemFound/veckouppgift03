# A
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if ((((y>3 and (x ==2 or x ==7)) or # Sidor på A från rad4
                (y == 5 and (x >1 and x <8))) or # Rad 5
                ((y ==2 or y==3) and (x == 3 or x ==6))) or # Rad 2 och 3
                (y==1 and (x == 4 or x ==5))): # Första raden
            s += "#"
        else:
            s += "."
    print(s)

# B
print("\n")
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if (((y == 1 or y == 4 or y == 7) and (x >1 and x< 5)) or
                ((y==2 or y == 3 or y == 5 or y == 6) and (x == 2 or x ==5))):
            s += "#"
        else:
            s += "."
    print(s)

# C
print("\n")
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if ((y == 1 or y == 7) and (x >3 and x< 6) or
                ((y == 2 or y == 6) and x == 3 ) or ((y > 2 and y < 6) and (x == 2))):
            s += "#"
        else:
            s += "."
    print(s)

# D
print("\n")
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if ((y == 1 or y == 7) and (x >1 and x< 5) or
                ((y == 2 or y == 6) and (x == 2 or x ==5) ) or
                ((y > 2 and y < 7) and (x == 2 or x ==6))):
            s += "#"
        else:
            s += "."
    print(s)


# E
print("\n")
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if ((y == 1 or y == 4 or y == 7) and (x >1 and x < 7) or
                x ==  2):
            s += "#"
        else:
            s += "."
    print(s)

# F
print("\n")
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if ((y == 1 or y == 4 ) and (x >1 and x < 7) or
                x ==  2):
            s += "#"
        else:
            s += "."
    print(s)

# G
print("\n")
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if (((((y == 1 or y == 7) and (x > 3 and x < 7) or
            (y == 2 and x == 3)) or
                (y == 3 and x == 2)) or
                (y == 4 and (x == 2 or
                (x > 4 and x < 8)))) or
                (y == 5 and (x == 2 or x == 8)) or
                (y == 6 and (x == 3 or x == 7))):
            s += "#"
        else:
            s += "."
    print(s)

# H
print("\n")
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if (x == 2 or x == 7) or (y == 4 and (x > 2 and x < 7)):
            s += "#"
        else:
            s += "."
    print(s)

# I
print("\n")
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if ((y == 1 or y == 7) and (x > 1 and x < 9) or (x == 5 )):
            s += "#"
        else:
            s += "."
    print(s)

# J
print("\n")
for y in range(1, 8):
    s = ""
    for x in range(1, 9):
        if ((y == 1 and (x > 1 and x < 7)) or
                ((y > 1 and y < 5) and x == 6) or
                ((y == 5 or y == 6) and (x == 2 or x ==6)) or
                (y ==7 and (x > 2 and x < 5))):
            s += "#"
        else:
            s += "."
    print(s)

