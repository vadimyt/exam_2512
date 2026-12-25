# parser.add_argument("--values", type=int, nargs="+", required=True)
# parser.add_argument("--queries", type=int, nargs="+", required=True)
# parser.add_argument("--insert", action="store_true")


def print_list(values):
    if values:
        print(*values)
    else:
        print("EMPTY")
