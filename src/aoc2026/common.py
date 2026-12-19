def read_ints(path):
    with open(path, "r") as file:
        rows = file.read().splitlines()
        return [int(row.strip()) for row in rows]


def read_chars(path):
    with open(path, "r") as file:
        return file.read().strip()
