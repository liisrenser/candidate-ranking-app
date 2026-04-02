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

def resolve_ties(candidates):
    """
    Detects candidates with equal vote counts (ties) and allows the user
    to manually define their order via CLI input.

    Args:
        candidates (list[dict]): List of candidates with votes > 0, sorted by votes.

    Returns:
        list[dict]: Updated candidate list with resolved tie ordering.
    """

    i = 0

    while i < len(candidates):
        j = i + 1

        while j < len(candidates):
            if candidates[j]["votes"] == candidates[i]["votes"]:
                j = j + 1
            else:
                break

        if j - i > 1:
            group = []

            k = i
            while k < j:
                group.append(candidates[k])
                k = k + 1

            print("\nTie detected:")

            idx = 1
            for c in group:
                print(str(idx) + ") " + c["name"] + " (" + str(c["votes"]) + ")")
                idx = idx + 1

            user_input = input("Enter order (e.g. 2 1 3): ")
            parts = user_input.strip().split()

            valid = True

            if len(parts) != len(group):
                valid = False

            nums = []

            if valid:
                for p in parts:
                    try:
                        num = int(p)
                        nums.append(num)
                    except:
                        valid = False

            if valid:
                expected = []
                x = 1
                while x <= len(group):
                    expected.append(x)
                    x = x + 1

                sorted_nums = sorted(nums)

                if sorted_nums != expected:
                    valid = False

            if valid:
                new_group = []

                for n in nums:
                    new_group.append(group[n - 1])

                m = 0
                while m < len(new_group):
                    candidates[i + m] = new_group[m]
                    m = m + 1
            else:
                print("Invalid input, keeping original order.")

        i = j

    return candidates


def main():
    """
    Main entry point of the application.

    Executes:
    - Phase 1: sorting candidates
    - Phase 2: resolving ties
    """

    lines = read_file()
    if lines is None:
        return

    non_zero, zero = sort_candidates(lines)

    print("== Phase 1 ==")

    for c in non_zero:
        print(f'{c["name"]} ({c["votes"]})')

    print("---")

    for c in zero:
        print(f'{c["name"]} (0)')

    non_zero = resolve_ties(non_zero)

    print("\n== Phase 2 ==")

    for c in non_zero:
        print(f'{c["name"]} ({c["votes"]})')

    print("---")

    for c in zero:
        print(f'{c["name"]} (0)')


if __name__ == "__main__":
    main()