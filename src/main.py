from arithmetic import add_two_integers


if __name__ == "__main__":
    print("welcome to the calculator : ")
    while True:
        a = int("Enter your first Integer : ")
        if a.lower() == 'q':
            break
        b = int("Enter your Second Integer: ")
        if b.lower() == 'q':
                    break
        print(f'\t Result is {add_two_integers(int(a), int(b))}')