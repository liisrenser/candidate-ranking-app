import sys


def read_file():
    """
    Reads input file and extracts header values and candidate lines.

    Returns:
        tuple:
            - team_count (int)
            - open_position_count (int)
            - lines (list[str])
        None: If no file argument is provided.
    """

    if len(sys.argv) < 2:
        print("Usage: python main.py <input_file>")
        return None

    file_path = sys.argv[1]

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    header = lines[0].strip().split("\t")

    team_count = int(header[0])
    open_position_count = int(header[1])

    return team_count, open_position_count, lines


def sort_candidates(lines):
    """
    Parses and sorts candidates based on vote count.

    Args:
        lines (list[str]): Lines read from the input file.

    Returns:
        tuple:
            - non_zero (list[dict]): Candidates with votes > 0, sorted descending
            - zero (list[dict]): Candidates with 0 votes, sorted alphabetically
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

    non_zero = []
    zero = []

    for c in candidates:
        if c["votes"] > 0:
            non_zero.append(c)
        else:
            zero.append(c)

    non_zero.sort(key=lambda x: x["votes"], reverse=True)
    zero.sort(key=lambda x: x["name"])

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

            print("\n== Phase 2: Tie detected ==")

            idx = 1
            for c in group:
                print(
                    str(idx)
                    + ") "
                    + c["name"]
                    + " - "
                    + c["team"]
                    + " ("
                    + str(c["votes"])
                    + ")"
                )
                idx = idx + 1

            while True:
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
                        except ValueError:
                            valid = False
                            break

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

                    break
                else:
                    print("Invalid input. Please use each number exactly once.")

        i = j

    return candidates


def allocate_seats(candidates, team_count, open_position_count):
    """
    Allocates seats in two stages:
    1. Team seats: at most one representative per team
    2. Vacancies: remaining seats filled by ranking

    Args:
        candidates (list[dict]): Sorted candidate list after tie resolution
        team_count (int): Number of team seats
        open_position_count (int): Number of initial vacancies

    Returns:
        tuple:
            - elected (list[dict])
            - alternates (list[dict])
            - steps (list[str])
    """

    elected = []
    alternates = []
    represented_teams = []
    steps = []

    steps.append("Team seat allocation started.")

    i = 0

    while i < len(candidates) and len(elected) < team_count:
        candidate = candidates[i]

        if candidate["team"] not in represented_teams:
            elected.append(candidate)
            represented_teams.append(candidate["team"])
            steps.append(
                "Selected for team seat: "
                + candidate["name"]
                + " - "
                + candidate["team"]
                + " ("
                + str(candidate["votes"])
                + ")"
            )
        else:
            steps.append(
                "Skipped in team seat allocation: "
                + candidate["name"]
                + " - "
                + candidate["team"]
                + " (team already represented)"
            )

        i = i + 1

    unfilled_team_seats = team_count - len(elected)
    total_vacancies = open_position_count + unfilled_team_seats

    steps.append("Filled team seats: " + str(len(elected)) + " / " + str(team_count))
    steps.append("Unfilled team seats moved to vacancies: " + str(unfilled_team_seats))
    steps.append("Total vacancies to fill: " + str(total_vacancies))

    j = 0

    while j < len(candidates) and total_vacancies > 0:
        candidate = candidates[j]

        if candidate not in elected:
            elected.append(candidate)
            total_vacancies = total_vacancies - 1
            steps.append(
                "Selected for vacancy seat: "
                + candidate["name"]
                + " - "
                + candidate["team"]
                + " ("
                + str(candidate["votes"])
                + ")"
            )

        j = j + 1

    k = 0
    while k < len(candidates):
        candidate = candidates[k]

        if candidate not in elected:
            alternates.append(candidate)

        k = k + 1

    return elected, alternates, steps


def print_candidates(title, candidates):
    """
    Prints a list of candidates with a title.

    Args:
        title (str): Section title
        candidates (list[dict]): Candidate list
    """

    if title != "":
        print(title)

    for c in candidates:
        print(f'{c["name"]} - {c["team"]} ({c["votes"]})')


def main():
    """
    Main entry point of the application.

    Executes:
    - Phase 1: sorting candidates
    - Phase 2: resolving ties
    - Phase 3: seat allocation
    - Phase 4: displaying final results
    """

    result = read_file()
    if result is None:
        return

    team_count, open_position_count, lines = result

    non_zero, zero = sort_candidates(lines)

    print("== Phase 1 ==")
    print_candidates("Above line:", non_zero)

    print("---")
    print_candidates("Below line:", zero)

    non_zero = resolve_ties(non_zero)

    print("\n== Phase 2 ==")
    print_candidates("After tie resolution:", non_zero)

    print("---")
    print_candidates("Below line:", zero)

    elected, alternates, phase3_steps = allocate_seats(
        non_zero,
        team_count,
        open_position_count
    )

    print("\n== Phase 3 ==")
    for step in phase3_steps:
        print(step)

    print()
    print_candidates("Elected after allocation:", elected)

    print("\n== Phase 4: Final Result ==")

    print_candidates("Elected members:", elected)
    print()
    print_candidates("Alternates:", alternates)

    print("\nFull voting results:")
    print_candidates("", non_zero)

    print("---")
    print_candidates("", zero)


if __name__ == "__main__":
    main()
    