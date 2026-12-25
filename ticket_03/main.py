# parser.add_argument("--values", type=int, nargs="+", required=True)
# parser.add_argument("--size", type=int, required=True)
# parser.add_argument("--remove", action="store_true")


def print_list(values):
    if values:
        print(*values)
    else:
        print("EMPTY")
