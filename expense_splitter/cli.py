import argparse

from . import calculator, storage
from .models import Expense


def parse_weights(raw):
    weights = {}
    if raw:
        for pair in raw.split(","):
            name, value = pair.split("=")
            weights[name] = float(value)
    return weights


def main(argv=None):
    parser = argparse.ArgumentParser(prog="expense-splitter")
    parser.add_argument("--file", default=storage.DEFAULT_FILE)
    sub = parser.add_subparsers(dest="cmd")

    add = sub.add_parser("add")
    add.add_argument("description")
    add.add_argument("amount", type=float)
    add.add_argument("payer")
    add.add_argument("participants")
    add.add_argument("--mode", default="equal")
    add.add_argument("--weights", default="")
    add.add_argument("--category", default="other")

    sub.add_parser("balance")
    exp = sub.add_parser("export")
    exp.add_argument("csv_path")

    args = parser.parse_args(argv)
    expenses = storage.load(args.file)

    if args.cmd == "add":
        e = Expense(
            description=args.description,
            amount=args.amount,
            payer=args.payer,
            participants=args.participants.split(","),
            mode=args.mode,
            weights=parse_weights(args.weights),
            category=args.category,
        )
        calculator.validate_split(e)
        expenses.append(e)
        storage.save(expenses, args.file)
        print("added:", e.description)
    elif args.cmd == "balance":
        for person, value in calculator.balances(expenses).items():
            if value > 0:
                print(f"{person} gets back {value:.2f}")
            elif value < 0:
                print(f"{person} owes {-value:.2f}")
            else:
                print(f"{person} is settled")
    elif args.cmd == "export":
        storage.export_csv(expenses, args.csv_path)
        print("exported", len(expenses), "expenses")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
