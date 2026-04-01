import sys

def read_file():
    """
    Reads input file from command line argument.

    Returns:
        list[str]: List of lines from the input file.
        None: If no file argument is provided.
    """

    if len(sys.argv) < 2:
        print("Usage: python main.py <input_file>")
        return

    file_path = sys.argv[1]

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return lines


def sort_candidates(lines):
    """
    Parses and sorts candidates based on vote count.

    Args:
        lines (list[str]): Lines read from the input file.

    Returns:
        tuple: 
            - non_zero (list[dict]): Candidates with votes > 0, sorted descending
            - zero (list[dict]): Candidates with 0 votes
    """

    candidates = []

    for line in lines[1:]:
        parts = line.strip().split("\t")
        candidate = {
            "name": parts[0],
            "team": parts[1],
            "votes": int(parts[2])
        }
        candidates.append(candidate)

    candidates.sort(key=lambda x: x["votes"], reverse=True)

    non_zero = []
    zero = []

    for c in candidates:
        if c["votes"] > 0:
            non_zero.append(c)
        else:
            zero.append(c)
    
    non_zero.sort(key=lambda x: x["votes"], reverse=True)

    return non_zero, zero


def main():
    """
    Main entry point of the application.

    Executes Phase 1:
    - Reads input file
    - Sorts candidates
    - Prints results
    """

    lines = read_file()
    non_zero, zero = sort_candidates(lines)

    print("== Phase 1 ==")

    for c in non_zero:
        print(f'{c["name"]} ({c["votes"]})')

    print("---")

    for c in zero:
        print(f'{c["name"]} (0)')


if __name__ == "__main__":
    main()