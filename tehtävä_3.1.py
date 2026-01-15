kuhan_mitta = input("Ilmoita pyydystämäsi kuhan mitta sentteinä: ")

if int(kuhan_mitta) < 37:
    difference_in_size = 37-int(kuhan_mitta)
    print("Kuha on liian pieni pyydettäväksi ja se on vapautettava. Kuhan alamitta on 37cm. " +
          "Pyytämäsi kuha on " + str(difference_in_size) + "cm liian pieni.")
else:
    print("Hieno homma!")