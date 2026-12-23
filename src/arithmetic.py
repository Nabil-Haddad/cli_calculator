def add_two_integers(number_a : int, number_b : int):
    return number_a + number_b

def sub_two_integers(number_a : int, number_b : int):
    return number_a + number_b

def mul_two_integers(number_a : int, number_b : int):
    return number_a * number_b

def dev_two_integers(number_a : int, number_b : int):
    try:
        number_a / number_b
    except ZeroDivisionError:
        print("You cannot divide by zero!")



if __name__ == "__main__":
    print(add_two_integers(2,3))

