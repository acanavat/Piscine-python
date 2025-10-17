from sys import argv


def main():
    """A program to convert strings into Morse code"""
    try:
        args = argv[1:]
        assert len(args) == 1, "the arguments are bad"
        NESTED_MORSE = {" ": "/ ",
                        "A": ".- ",
                        "B": "-... ",
                        "C": "-.-. ",
                        "D": "-.. ",
                        "E": ". ",
                        "F": "..-. ",
                        "G": "--. ",
                        "H": ".... ",
                        "I": ".. ",
                        "J": ".--- ",
                        "K": "-.- ",
                        "L": ".-.. ",
                        "M": "-- ",
                        "N": "-. ",
                        "O": "--- ",
                        "P": ".--. ",
                        "Q": "--.- ",
                        "R": ".-. ",
                        "S": "... ",
                        "T": "- ",
                        "U": "..- ",
                        "V": "...- ",
                        "W": ".-- ",
                        "X": "-..- ",
                        "Y": "-.-- ",
                        "Z": "--.. ",
                        "1": ".---- ",
                        "2": "..--- ",
                        "3": "...-- ",
                        "4": "....- ",
                        "5": "..... ",
                        "6": "-.... ",
                        "7": "--... ",
                        "8": "---.. ",
                        "9": "----. ",
                        "0": "----- ",
                        ".": ".-.-.- "}
        assert all(c in NESTED_MORSE for c in args[0].upper()), "bad argument"
        print(" ".join(NESTED_MORSE[c] for c in args[0].upper() if c in NESTED_MORSE))
    except Exception as e:
        print(f"{type(e).__name__} : {e}")

if __name__ == "__main__":
    main()