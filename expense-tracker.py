import argparse


def main():

    parser = argparse.ArgumentParser(prog = "expense-tracker", description = "Expense tracker for personal finance")
    subparsers = parser.add_subparsers(dest = "command")


    # Add command

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--description", type = str, required = True)
    add_parser.add_argument("--amount", type = float, required = True)

    del_parser = subparsers.add_parser("delete")
    del_parser.add_argument("--id", type = int, required = True)

    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("--id", type = int, required= True)

    #Line 23 and 24: those are optional so the function required = False is redundant
    update_parser.add_argument("--description", type = str) 
    update_parser.add_argument("--amount", type = float)

    list_parser =  subparsers.add_parser("list")

    sum_parser = subparsers.add_parser("summary")
    sum_parser.add_argument("--month", type = int) # Optional also

    args = parser.parse_args()

    if args.command == "add":
        print(f"I will add an expense: {args.description} | The amount will be: ${args.amount}")
    if args.command == "delete":
        print(f"I will delete the expense: {args.id}")
    if args.command == "update":
        print(f"I will change the expense: {args.id} | the element is: {args.description} | It had a cost of: {args.amount}")
    if args.command == "list":
        print(f"Sure. All the expenses will be listed")
    if args.command == "summary":
        print(f"Summary of expenses: {args.month}") 

if __name__ == "__main__":
    main()