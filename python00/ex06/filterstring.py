from sys import argv
from ft_filter import ft_filter


def main():
    try:
        args = argv[1:]
        assert len(args) == 2, "the arguments are bad"
        assert args[1].isdigit(), "the arguments are bad"
        liste = args[0].split(" ")
        assert all([c.isalnum() or c == "" for c in liste]), "the arguments are bad"
        print(ft_filter(lambda test: len(test) > int(args[1]), liste))
    except Exception as e:
        print(f"{type(e).__name__} : {e}")

if __name__ == "__main__":
    main()

