# parser.add_argument("--values", type=int, nargs="+", required=True)
# parser.add_argument("--low", type=int, required=True)
# parser.add_argument("--high", type=int, required=True)
# parser.add_argument("--gaps", action="store_true")


def print_list(values):
    if values:
        print(*values)
    else:
        print("EMPTY")
