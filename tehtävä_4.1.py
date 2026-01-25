list_of_threes = []

counter = 0

while counter < 1001:

    if counter % 3 == 0 and counter != 0:
        list_of_threes.append(counter)
        counter += 1
    else:
        counter += 1

for listing in range(0,len(list_of_threes), 15):
    print(*list_of_threes[listing:listing+15])
print("1000 on jaollinen kolmella " + str(len(list_of_threes)) + " kertaa.")