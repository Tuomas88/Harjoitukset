def tri_area(x,y):
    area = float(x) * float(y) * 0.5
    return area


hold_x = input("Ilmoita kanta:")
hold_y = input("Ilmoita pituus:")

hold_XandY = (hold_x, hold_y)

tri_area = float(tri_area(*hold_XandY))

print("Kolmion pinta-ala on " + str(tri_area))