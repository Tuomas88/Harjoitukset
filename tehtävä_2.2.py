import math

def circ_area(x):
    return_area = math.pi * (float(x)**2)
    return return_area

hold_radius = float(input("Ilmoita ympyrän säde: "))
area = circ_area(hold_radius)

print("Ympyrän pinta-ala on " + str(round(area, 2)))