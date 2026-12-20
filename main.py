import os


def solve(data):
    total = 0
    # Repeated long values are common in the tests; remembering their
    # squares skips reconverting and re-squaring big integers.
    squares = {}
    for token in data.split():
        # Parity lives in the final digit; checking it first avoids
        # converting odd integers (some 1,000 digits long) at all.
        if token[-1:] not in b"02468":
            continue
        if len(token) > 18:
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square
        else:
            value = int(token)
            total += value * value
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in sorted(os.listdir(input_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = solve(data)
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
