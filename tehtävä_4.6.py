import random

def run_likiarvo(x):

    number_of_iters = int(x)

    in_circle = 0

    for iters in range(number_of_iters):

        point_x = random.uniform(-1, 1)
        point_y = random.uniform(-1, 1)
        if point_x ** 2 + point_y ** 2 < 1:
            in_circle += 1

    answer_of_pi = round(((4 * in_circle) / number_of_iters), 2)
    return answer_of_pi


figure_to_use = int(input("Ilmoita pisteiden lukumäärä ja ilmoitan piin likiarvon. " +
                          "Ilmoita vähintään 50000: "))

answer = run_likiarvo(figure_to_use)

print("Piin likiarvo on " + str(answer))