def rect_area(x,y):
    area = float(x) * float(y)
    return area
def rect_perim(x,y):
    perim = (float(x) + float(y)) * 2
    return perim

hold_x = input("Ilmoita kanta: ")
hold_y = input("Ilmoita pituus: ")

hold_XandY = (hold_x, hold_y)

use_area = float(rect_area(*hold_XandY))
use_perim = float(rect_perim(*hold_XandY))

print("Suorakulmion pinta-ala on " + str(use_area))
print("Suorakulmion piiri on " + str(use_perim))