def check_if_prime (x):

    if x <= 1:
        return False
    if x <= 3:
        return True
    if x % 2 == 0:
        return False

    i = 3
    while i * i <= x:
        if x % i == 0:
            return False
        i += 2
    return True


possible_prime = input("Ilmoita kokonaisluku niin kerron onko se alkuluku vai: ")

is_prime = check_if_prime(int(possible_prime))

if is_prime == True:
    print(possible_prime + " on alkuluku.")
else:
    print(possible_prime + " ei ole alkuluku.")