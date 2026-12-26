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
from arithmetic import add_two_integers
import argparse



def handle_sum(args):
    result = add_two_integers(args.first_number , args.second_number)
    print(f"\t The result is {result}")



def main():
    parser = argparse.ArgumentParser(prog='cli_calculator', description="The sum of two numbers")
    subparsers = parser.add_subparsers(title="commands", dest="command", required=True, help="Available subcommands")

    add_parser = subparsers.add_parser('sum' , help= "The sum function")
    add_parser.add_argument('first_number', type=int, help="The first number to sum")
    add_parser.add_argument('second_number', type=int, help="The Second number to sum")
    add_parser.set_defaults(func = handle_sum)

    args = parser.parse_args()
    args.func(args)  




if __name__ == "__main__":
    main()
