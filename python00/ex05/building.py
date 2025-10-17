from sys import argv, stdin


def countPunctuationMarks(object):
    """countPunctuationMarks(object) --> return number of punctuation mark"""
    char = "\"!#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    count = 0
    for c in object:
        if c in char:
            count += 1
    return count


def main():
    """displays the sums of its upper-case characters, lower-case
    characters, punctuation characters, digits and spaces."""
    try:
        args = argv[1:]
        assert len(args) < 2, "more than one argument is provided"
        if not args:
            print("What is the text to count?")
            test = stdin.readline()
        else:
            test = args[0]
        print("The text contains {} characters:".format(len(test)))
        print(sum(1 for c in test if c.isupper()), "upper letters")
        print(sum(1 for c in test if c.islower()), "lower letters")
        print(countPunctuationMarks(test), "punctuation marks")
        print(sum(1 for c in test if c.isspace()), "spaces")
        print(sum(1 for c in test if c.isdigit()), "digits")
    except KeyboardInterrupt:
        return 1
    except Exception as e:
        print(f"{type(e).__name__} : {e}")
        return 1
    return 0


if __name__ == "__main__":
    main()
