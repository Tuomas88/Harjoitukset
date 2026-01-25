def check_inches (x):

    in_cms = x * 2.54
    return in_cms

def input_is_number(x):
    try:
        float_conv = float(x)
        return float_conv
    except ValueError:
        return x

state_of_inquiry = True
while state_of_inquiry == True:

    inches_to_check = input("Ilmoita tuumat: ")

    input_we_use = input_is_number(inches_to_check)

    if isinstance(input_we_use, float):

        use_inches = float(inches_to_check)

        if use_inches > 0.0:
            answer = float(check_inches(use_inches))
            print(inches_to_check + " tuumaa on " + str(answer) + " senttimetriä")

        elif use_inches < 0.0:
            state_of_inquiry = False

        elif use_inches == 0 or use_inches == 0.0:
            print(inches_to_check)

        else:
            state_of_inquiry = True
    else:
        state_of_inquiry = True