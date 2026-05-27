#1a
print("Uppgift2 - 1a")
answer = 0
for i in range(1, 11):
    answer += i
print("Summan av talen 1 till 10 är: " + str(answer))

#1b
print("Uppgift2 - 1b")
answer = 0
start = 1
stop = 101
for i in range(start, stop):
    answer += i
print(f"Summan av talen {start} till {stop-1} är: " + str(answer))

#1c
print("Uppgift2 - 1c")
answer = 0
i = 1
stop = 101
while i < stop:
    answer += i
    i +=1
print(f"Summan av talen 1 till {stop-1} är: " + str(answer))

#2
print("Uppgift2 - 2")
summa  = 0
mina_tal= [1, -2, 3, -2, 4, -3]
for i in range (len(mina_tal)):
    summa +=mina_tal[i]
print(f"Summan av talen i listan är {summa}")

#3a
print("Uppgift2 - 3a")
my_list=["Lord of the rings", "The Goonies", "Bad boys", "Forrest Gump"]
print(my_list)

#3b
print("Uppgift2 - 3b")
my_list.append("Fellowship of the ring")
print(my_list)

#3c
print("Uppgift2 - 3c")
my_list.insert(0,"The two towers")
print(my_list)

#3d
print("Uppgift2 - 3d")
print("Index:", my_list.index("Fellowship of the ring"))

#3e
print("Uppgift2 - 3e")
my_list.remove("Bad boys")
print("Index:", my_list.index("Fellowship of the ring"))

#3f
print("Uppgift2 - 3e")
print("Längd på listan ", len(my_list))

#3g
print("Uppgift2 - 3g")
my_list.reverse()
print(my_list)

#3h
print("Uppgift2 - 3h")
my_list.sort()
print(my_list)

