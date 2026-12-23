def add_two_integers(number_a : int, number_b : int):
    return number_a + number_b

def sub_two_integers(number_a : int, number_b : int):
    return number_a - number_b

def mul_two_integers(number_a : int, number_b : int):
    return number_a * number_b

def dev_two_integers(number_a : int, number_b : int):
    try:
        result = number_a / number_b
    except ZeroDivisionError:
        print("You cannot divide by zero!")
        return 
    return result



