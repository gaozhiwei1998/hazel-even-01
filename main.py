"""Even-square sum (Python 3.13, standard library only).

Reads the only file in the input directory (``/input/<id>.in``, or
``$MAKEFUN_INPUT_DIR`` when the local grader sets it), which holds one
line of space-separated integers (up to 500,000 of them, each up to
1,000 digits, either sign), and writes the sum of the squares of the
even integers to the matching file in the output directory.

Parity is read from each token's last digit byte, so odd integers --
including 1,000-digit ones -- are never converted at all. Even
integers go through Python's exact ``int`` (the sign disappears in
the square), so the sum is exact at any size. Splitting on arbitrary
whitespace also accepts a missing final line feed.
"""

import os


def solve(data):
    # tok[-1] is the last digit byte; membership in b"02468" is the
    # parity test, and odd tokens never reach int().
    return sum(int(tok) ** 2 for tok in data.split() if tok[-1] in b"02468")


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]  # the only file in the input directory
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    result = str(solve(data))
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "w") as fh:
        fh.write(result + "\n")


if __name__ == "__main__":
    main()
