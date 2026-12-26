from arithmetic import add_two_integers
import argparse



def main():
    parser = argparse.ArgumentParser(prog='cli_calculator', description="The sum of two numbers")
    parser.add_argument('first_number', type=int, help="The first number to sum")
    parser.add_argument('second_number', type=int, help="The first number to sum")

    args = parser.parse_args()

    result = add_two_integers(args.first_number , args.second_number)
    print(f"\t The result is {result}")


if __name__ == "__main__":
    main()
