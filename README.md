# Candidate Ranking Application

## Overview

This project implements a prototype application for ranking candidates based on voting results according to a multi-phase algorithm.

The application follows the specification provided by the Digital Identity Technologies Department and demonstrates how theoretical concepts (sorting, selection rules, and structured workflows) can be translated into a working CLI-based system.

The implementation is divided into four phases:
1. Selection of qualifying candidates
2. Tie resolution (manual input)
3. Seat allocation (team-based + vacancies)
4. Final result display

---

## How to Run

Run the application from the terminal:

```bash
python main.py <input_file>
```
Example:
```bash
python main.py ranking.txt
```

## Input Format

The input file must follow this structure:
```bash
team_count<TAB>open_position_count
candidate_name<TAB>team_name<TAB>vote_count
```
Example:
```bash
9	8
John Doe	Team A	10
Jane Smith	Team B	8
```
## Application Phases

### Phase 1: Candidate Selection
- Candidates with at least one vote are sorted in descending order
- Candidates with 0 votes are placed below the line
- Zero-vote candidates are sorted alphabetically
- Candidate team membership is displayed

---

### Phase 2: Tie Resolution
- Candidates with equal vote counts are grouped
- The user is prompted to define the order manually via CLI
- Input is validated to ensure correctness
- The ranking is updated based on user input

---

### Phase 3: Seat Allocation

This phase is implemented in two steps:

#### 1. Team Seats
- At most one representative per team is selected
- Candidates are processed in ranking order
- If a team already has a representative, the candidate is skipped
- The process continues until:
  - all team seats are filled, or
  - no suitable candidates remain

#### 2. Vacancies
- Any unfilled team seats are converted into vacancies
- Remaining seats are filled based on ranking order
- Already selected candidates are skipped

The application also visualizes:
- selected candidates
- skipped candidates
- number of filled team seats
- number of vacancies

---

### Phase 4: Result Display
The application outputs:
- Elected members
- Alternates (non-elected candidates)
- Full voting results

---

## Architecture and Design Decisions

### Language Choice

Python was chosen because:
- fast prototyping
- readability
- minimal setup required
- suitable for CLI-based tools

---

### Application Structure

The application is structured into small, focused functions:

- `read_file()` → input parsing  
- `sort_candidates()` → Phase 1 logic  
- `resolve_ties()` → Phase 2 interaction  
- `allocate_seats()` → Phase 3 logic  
- `print_candidates()` → output formatting  
- `main()` → orchestration  
---

### Data Model

Each candidate is represented as a dictionary:

```python
{
    "name": str,
    "team": str,
    "votes": int
}
```
This keeps the implementation simple and flexible.

---

## CI/CD Approach

For a larger version of this project, I would use a simple CI/CD pipeline.

It would:
- check code style and formatting
- run automated tests
- package the application as a CLI tool or Docker image

This would help ensure code quality and make the application easier to distribute.

---

## Branching Strategy

### Branching

- `main` → stable version  
- `feature/*` → individual phases  
  - `feature/phase1`  
  - `feature/phase2`  
  - `feature/phase3-4`  

Each feature is developed in a separate branch and merged via pull requests.

---

## Testing

Testing is performed manually via CLI:

- run with different input files  
- verify phase outputs  
- test tie scenarios  
- test edge cases (e.g. many ties, many teams)  

A larger test file is included to cover:

- multiple ties  
- multiple teams  
- zero-vote candidates  

---

## Work Breakdown Structure

The development of the application was divided into the following steps:

1. Project setup
   - create repository
   - set up basic CLI structure

2. Phase 1 implementation
   - read input file
   - parse candidates
   - sort candidates

3. Phase 2 implementation
   - detect ties
   - implement user input for tie resolution

4. Phase 3 implementation
   - implement team-based allocation
   - handle vacancies

5. Phase 4 implementation
   - display final results

6. Refactoring and improvements
   - add helper functions
   - improve output readability

7. Testing
   - test with different input files
   - validate edge cases
---

## Limitations

- CLI-only interface  
- no automated tests yet  
- no persistence  
- assumes valid input format  

---

## Future Improvements

- add automated tests  
- improve CLI UX (step-by-step execution)  
- build a web interface  
- handle invalid input more robustly  
- optimize data structures  
