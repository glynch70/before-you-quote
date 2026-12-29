"""Compare a proposed fee with a target rate. No files or network required."""
import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, ROUND_FLOOR, getcontext


def amount(value):
    try:
        number = Decimal(value)
    except InvalidOperation:
        raise argparse.ArgumentTypeError("Use decimal numbers such as 1.5")
    if not number.is_finite() or number < 0 or number > 10**12:
        raise argparse.ArgumentTypeError("Enter a finite, non-negative figure up to 10^12")
    if number.as_tuple().exponent < -6:
        raise argparse.ArgumentTypeError("Use at most six decimal places")
    return number


def compare(rate, costs, fee, hours):
    total = sum(hours)
    if rate <= 0 or total <= 0:
        raise ValueError("Rate and total hours must both be positive")
    target = rate * total + costs
    net = fee - costs
    return {
        "Total hours": total,
        "Target fee": target,
        "Effective rate per hour": net / total,
        "Shortfall": max(target - fee, Decimal(0)),
        "Uncovered expenses": max(-net, Decimal(0)),
        "Affordable hours (rounded down)": max(net, Decimal(0)) / rate,
    }


def main():
    getcontext().prec = 60
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("rate", "costs", "fee"):
        parser.add_argument("--" + key, required=True, type=amount)
    parser.add_argument("--hours", required=True, type=amount, nargs="+",
                        help="One decimal hour figure per task")
    try:
        values = compare(**vars(parser.parse_args()))
    except ValueError as error:
        parser.error(str(error))
    for key, value in values.items():
        if key == "Total hours":
            print(key, format(value, "f"), sep=": ")
            continue
        rounding = ROUND_FLOOR if key.startswith("Affordable") else ROUND_HALF_UP
        print(key, value.quantize(Decimal("0.01"), rounding=rounding), sep=": ")


if __name__ == "__main__":
    main()
