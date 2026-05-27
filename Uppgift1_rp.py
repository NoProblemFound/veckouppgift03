### 1 ###
from email import message

limit = 15
index = 5
while index <= limit:
    print("Index=", index)
    index = index + 2

### 2 ###
for i in range(10):
    if i == 5:
        print ("")
    else:
        print ("i=", i)
    i = i + 1

### 3 ####
counter = 0
for i in range (6):
    counter +=i
    print (counter)

### 4 ###
x = 0
y = 1
while y <10:
    if y % 2 == 0:
        x -= y
    else:
        x += y*y
    y += 1


### 5 ###
message = "its_time_to_get_coding"
print(message[3:7])
print(message[4:8])

### 6 ###
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x == y+1: #flyttar linje ett steg åt höger
            s += "#"
        else:
            s += "."
    print(s)